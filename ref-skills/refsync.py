#!/usr/bin/env python3
"""
refsync.py — manage skills derived from upstream suites, and enforce the load-out.

Three jobs:

  status    what drifted upstream since you last reviewed it, and how the active
            skill directory differs from loadout.txt
  upgrade   wrap → report drift and re-verify; fork → 3-way merge onto your version
  loadout   apply a named profile to Claude, Codex, or both

Why `loadout` exists: upstream installers (gstack's ./setup in particular) write their
whole skill suite into ~/.claude/skills on every upgrade, via link_claude_skill_dirs.
There is no setting that stops them. So the load-out is *enforced after* an upgrade,
not configured once. Run `upgrade` (which ends by re-applying it) rather than calling
an upstream installer directly.

Usage:
  python3 refsync.py status
  python3 refsync.py upgrade [name ...]              # pull this repo, install deps, re-apply
  python3 refsync.py ensure                          # fetch wrap markdown; install keep-upstreams
  python3 refsync.py loadout                         # Claude auto dry run
  python3 refsync.py loadout --apply                 # apply the auto-selected load-out
  python3 refsync.py loadout --target all --apply
  python3 refsync.py loadout --target both --profile core --apply
  python3 refsync.py loadout --target codex --profile codex-dev --apply
  python3 refsync.py loadout --migrate               # legacy symlink → real directory
"""

from __future__ import annotations

import argparse
import configparser
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen

HOME = Path.home()
REPO = Path(__file__).resolve().parent.parent
LOADOUT_DIR = REPO / "ref-skills" / "loadouts"
LEGACY_LOADOUT = REPO / "ref-skills" / "loadout.txt"

# Where a load-out name is resolved from, in order.
ROOTS = [
    REPO,
    # gstack's own skill dirs. Its v1.71 setup installs from here directly, so
    # this must win over the shim dirs its older setup left in ~/.shared-ai-skills.
    HOME / ".shared-ai-skills" / "gstack",
    HOME / ".shared-ai-skills",
    HOME / ".agents" / "skills",
    HOME / ".codex" / "skills",
]

TARGET_DIRS = {
    "claude": HOME / ".claude" / "skills",
    # Codex's documented user-skill location (it follows symlinks there).
    # ~/.codex/skills is reserved for bundled/plugin-managed content and is
    # intentionally only a resolution root.
    "codex": HOME / ".agents" / "skills",
    # Antigravity CLI's (agy) user-skill scope. Discovered via
    # ~/.gemini/config/skills.
    "agy": HOME / ".gemini" / "config" / "skills",
}

# "both" stays claude+codex for every existing invocation and runbook.
TARGET_GROUPS = {
    "both": ["claude", "codex"],
    "all": list(TARGET_DIRS),
}

# Skills another installer owns across several harnesses (impeccable ships its
# own .claude/.agents/.gemini trees). The load-out neither creates nor removes
# these — it steps around them so the two tools stop overwriting each other.
KEEP_FILE = LOADOUT_DIR / "keep.txt"
UPSTREAMS_FILE = Path(__file__).resolve().parent / "upstreams.ini"

AUTO_PROFILE = "auto"
BROWSER_COMMANDS = (
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
    "chrome",
    "msedge",
)
BROWSER_APP_PATHS = (
    Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
    Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
)

# ------------------------------------------------------------------ helpers

def sha256(text: str) -> str:
    return "sha256:" + hashlib.sha256(text.encode("utf-8", "replace")).hexdigest()


def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    raw, body = text[3:end], text[end + 4:]
    out, key = {}, None
    for line in raw.split("\n"):
        m = re.match(r"^([a-zA-Z][\w-]*):\s*(.*)$", line)
        if m:
            key = m.group(1)
            out[key] = m.group(2).strip()
        elif key and line.strip():
            out[key] += " " + line.strip()
    return out, body


def expand_home(path: str | Path) -> Path:
    """Expand ~ using $HOME so tests can isolate the filesystem."""
    return Path(os.path.expanduser(str(path)))


def vendor_root() -> Path:
    override = os.environ.get("CONAN_AGENT_VENDOR")
    if override:
        return Path(override)
    return REPO / ".vendor"


def parse_github_spec(spec: str) -> tuple[str, str, str, str] | None:
    m = re.match(r"github:([^/]+)/([^@]+)@([^:]+):(.+)", spec)
    if not m:
        return None
    return m.groups()


def fetch_github_file(
    owner: str, repo: str, ref: str, path: str, *, cache: bool = True,
) -> str | None:
    """Read a file from the local vendor cache, a test mirror, or GitHub."""
    if cache:
        vendor = vendor_root() / repo / path
        if vendor.is_file():
            return vendor.read_text(encoding="utf-8", errors="replace")
    mirror = os.environ.get("CONAN_AGENT_RAW_MIRROR")
    if mirror:
        local = Path(mirror) / path
        if local.is_file():
            return local.read_text(encoding="utf-8", errors="replace")
        return None
    url = f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/{path}"
    with urlopen(url, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def read_source(spec: str, *, cache: bool = True) -> str | None:
    """spec: local:<path> | github:<owner>/<repo>@<ref>:<path> | https:<url>"""
    try:
        if spec.startswith("local:"):
            p = expand_home(spec[6:].strip())
            return p.read_text(encoding="utf-8", errors="replace") if p.exists() else None
        if spec.startswith("github:"):
            parsed = parse_github_spec(spec)
            if not parsed:
                return None
            owner, repo, ref, path = parsed
            return fetch_github_file(owner, repo, ref, path, cache=cache)
        if spec.startswith(("http://", "https://")):
            with urlopen(spec, timeout=30) as r:
                return r.read().decode("utf-8", "replace")
    except Exception as e:
        print(f"    ! fetch failed: {e}")
    return None


def ref_skills() -> list[tuple[Path, dict, str]]:
    out = []
    for ref in sorted(REPO.glob("*/REF.md")):
        fm, body = parse_frontmatter(ref.read_text(encoding="utf-8", errors="replace"))
        out.append((ref.parent, fm, body))
    return out


def depended_sections(body: str) -> list[str]:
    """Headings listed under '## Upstream sections this depends on'."""
    m = re.search(r"##\s*Upstream sections this depends on\s*\n(.*?)(?=\n##\s|\Z)", body, re.S)
    if not m:
        return []
    return re.findall(r'^\s*[-*]\s*"?([^"\n]+?)"?\s*(?:—|-{2}|$)', m.group(1), re.M)


def vendored_sources() -> list[tuple[str, str, str]]:
    """Return (label, pinned_version, owner/repo) for */upstream/*/SOURCE.txt files."""
    out: list[tuple[str, str, str]] = []
    for src_file in sorted(REPO.glob("*/upstream/*/SOURCE.txt")):
        lines = src_file.read_text(encoding="utf-8", errors="replace").splitlines()
        if not lines:
            continue
        ver_m = re.search(r"(\d+\.\d+\.\d+(?:[-+][\w.-]+)?)", lines[0])
        repo_m = re.search(
            r"^source:\s*https://github\.com/([^/\s]+/[^/\s]+)",
            "\n".join(lines),
            re.M,
        )
        if ver_m and repo_m:
            label = f"{src_file.parents[2].name}/{src_file.parent.name}"
            out.append((label, ver_m.group(1), repo_m.group(1).removesuffix(".git")))
    return out


def latest_github_release(repo: str) -> str | None:
    headers = {"User-Agent": "conan-agent-skills-refsync", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        req = Request(f"https://api.github.com/repos/{repo}/releases/latest", headers=headers)
        with urlopen(req, timeout=20) as r:
            tag = json.loads(r.read().decode("utf-8", errors="replace")).get("tag_name", "")
        return tag.lstrip("v") or None
    except Exception:
        return None


def latest_npm_version(package: str) -> str | None:
    try:
        req = Request(
            f"https://registry.npmjs.org/{package}/latest",
            headers={"User-Agent": "conan-agent-skills-refsync"},
        )
        with urlopen(req, timeout=20) as r:
            return json.loads(r.read().decode("utf-8", errors="replace")).get("version") or None
    except Exception:
        return None


def installed_keep_version(name: str) -> str | None:
    for path in TARGET_DIRS.values():
        skill = path / name / "SKILL.md"
        if skill.is_file():
            fm, _ = parse_frontmatter(skill.read_text(encoding="utf-8", errors="replace"))
            if fm.get("version"):
                return fm["version"].strip().strip('"\'')
    return None


# ------------------------------------------------------------------ status

def cmd_status(args) -> int:
    skills = ref_skills()
    if not skills:
        print("no ref skills yet (no */REF.md in the repo)")
    drift_only = getattr(args, "drift_only", False)
    check_extras = getattr(args, "all_upstreams", False) or drift_only
    requested_profile = args.profile or default_profile(args.target)
    if drift_only:
        active_refs = {d.name for d, _, _ in skills}
        profiles: dict[str, str] = {}
    else:
        profiles = selected_profiles(args.target, requested_profile)
        active_refs = {
            name
            for profile in profiles.values()
            for name in read_loadout(profile)
        }
    drift = 0
    for d, fm, body in skills:
        if d.name not in active_refs:
            print(
                f"  {d.name:26} skipped; not active in "
                f"{', '.join(sorted(set(profiles.values())))}"
            )
            continue
        mode = fm.get("mode", "?")
        src = fm.get("tracking_source", fm.get("source", ""))
        cur = read_source(src, cache=False)
        if cur is None:
            print(f"  {d.name:26} {mode:5}  UNREACHABLE  {src}")
            drift += 1
            continue
        secondary = stale_secondary(fm, cache=False, tracking=True)
        if secondary:
            drift += 1
            state = "UNREACHABLE" if secondary[1] is None else "CHANGED"
            print(f"  {d.name:26} {mode:5}  secondary {state}  {secondary[0]}")
        if sha256(cur) == fm.get("fingerprint", ""):
            if not secondary:
                print(f"  {d.name:26} {mode:5}  up to date")
            continue
        drift += 1
        print(f"  {d.name:26} {mode:5}  UPSTREAM CHANGED since {fm.get('reviewed','?')}")
        missing = [s for s in depended_sections(body) if s.lower() not in cur.lower()]
        for s in missing:
            print(f"      ! depended-on section vanished upstream: {s!r}")

    if check_extras:
        for label, pinned_ver, repo in vendored_sources():
            latest = latest_github_release(repo)
            if latest is None:
                print(f"  {label:26} vend   UNREACHABLE  github:{repo}")
                drift += 1
            elif latest != pinned_ver:
                print(f"  {label:26} vend   UPSTREAM CHANGED {pinned_ver} -> {latest} (github:{repo})")
                drift += 1
            else:
                print(f"  {label:26} vend   up to date ({pinned_ver})")

        for spec in read_upstreams().values():
            if spec.kind != "npx":
                continue
            latest = latest_npm_version(spec.name)
            installed = installed_keep_version(spec.name)
            if latest is None:
                print(f"  {spec.name:26} npx    UNREACHABLE  npm:{spec.name}")
                drift += 1
            elif installed is None:
                print(f"  {spec.name:26} npx    latest {latest} (not installed on this host)")
            elif installed != latest:
                print(f"  {spec.name:26} npx    UPSTREAM CHANGED {installed} -> {latest}")
                drift += 1
            else:
                print(f"  {spec.name:26} npx    up to date ({installed})")

    if drift_only:
        return 1 if drift else 0

    print()
    loadout_rc = cmd_loadout(argparse.Namespace(
        apply=False, migrate=False, quiet=False,
        target=args.target, profile=requested_profile,
    ))
    return 1 if drift or loadout_rc else 0


# ------------------------------------------------------------------ upgrade

def three_way(ours: Path, base: Path, theirs_text: str) -> tuple[bool, str]:
    """git merge-file --diff3. Returns (clean, merged_text)."""
    with tempfile.TemporaryDirectory() as td:
        t = Path(td)
        o, b, th = t / "ours", t / "base", t / "theirs"
        o.write_text(ours.read_text(encoding="utf-8", errors="replace"))
        b.write_text(base.read_text(encoding="utf-8", errors="replace"))
        th.write_text(theirs_text)
        # -L labels the conflict markers. Without them git prints the temp paths,
        # which tells whoever resolves the conflict nothing.
        r = subprocess.run(
            ["git", "merge-file", "--diff3", "-p",
             "-L", "YOURS (local edits)",
             "-L", "BASE (upstream when you forked)",
             "-L", "THEIRS (new upstream)",
             str(o), str(b), str(th)],
            capture_output=True, text=True)
        # exit 0 = clean; >0 = that many conflicts; <0 = error
        return r.returncode == 0, r.stdout


def bump_ref(ref: Path, fingerprint: str, version: str | None) -> None:
    text = ref.read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"^fingerprint:.*$", f"fingerprint: {fingerprint}", text, count=1, flags=re.M)
    text = re.sub(r"^reviewed:.*$", f"reviewed: {date.today().isoformat()}",
                  text, count=1, flags=re.M)
    if version:
        text = re.sub(r"^version:.*$", f"version: {version}", text, count=1, flags=re.M)
    ref.write_text(text)


def stale_secondary(fm: dict, *, cache: bool = True, tracking: bool = False) -> tuple[str, str | None] | None:
    """A wrap's `secondary_source`, when its text no longer matches `secondary_fingerprint`.

    web-qa routes to two upstream skills (qa-only and qa). Fingerprinting only the
    primary let qa shrink from 960 to 817 lines on 2026-10-02 without a warning.
    Returns (source, current_text_or_None) when stale or unreachable, else None.
    """
    src = (fm.get("secondary_tracking_source") if tracking else None) or fm.get("secondary_source", "")
    if not src:
        return None
    cur = read_source(src, cache=cache)
    if cur is not None and sha256(cur) == fm.get("secondary_fingerprint", ""):
        return None
    return src, cur


def bump_secondary(ref: Path, fingerprint: str) -> None:
    text = ref.read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"^secondary_fingerprint:.*$", f"secondary_fingerprint: {fingerprint}",
                  text, count=1, flags=re.M)
    ref.write_text(text)


def cmd_upgrade(args) -> int:
    targets = set(args.names or [])
    requested_profile = args.profile or default_profile(args.target)
    print("--- pulling this repo ---")
    pull_self()
    profiles = selected_profiles(args.target, requested_profile, will_ensure=True)
    print("\n--- ensuring upstreams ---")
    problems = ensure_upstreams(set(profiles.values()))
    active_refs = {
        name
        for profile in profiles.values()
        for name in read_loadout(profile)
    }
    for d, fm, body in ref_skills():
        if targets and d.name not in targets:
            continue
        if not targets and d.name not in active_refs:
            print(
                f"{d.name}: skipped; not active in "
                f"{', '.join(sorted(set(profiles.values())))}"
            )
            continue
        src = fm.get("source", "")
        cur = read_source(src)
        if cur is None:
            print(f"{d.name}: UNREACHABLE source {src}")
            problems += 1
            continue
        secondary = stale_secondary(fm) if fm.get("mode", "wrap") == "wrap" else None
        if secondary:
            sec_src, sec_cur = secondary
            if sec_cur is None:
                print(f"{d.name}: UNREACHABLE secondary source {sec_src}")
                problems += 1
            else:
                snap = d / ".upstream-preview-secondary.md"
                snap.write_text(sec_cur)
                print(f"\n{d.name}: secondary upstream changed ({sec_src})")
                print(f"  new secondary written to {snap.relative_to(REPO)} for review")
                if args.accept:
                    bump_secondary(d / "REF.md", sha256(sec_cur))
                    snap.unlink(missing_ok=True)
                    print("  accepted: secondary fingerprint updated")
                else:
                    print(f"  re-read it, then: python3 refsync.py upgrade {d.name} --accept")
        if sha256(cur) == fm.get("fingerprint", ""):
            if not secondary:
                if fm.get("tracking_source"):
                    print(f"{d.name}: installed pin unchanged; tracking branch not advanced. "
                          "Use status and the pinned-wrap review procedure before repinning.")
                else:
                    print(f"{d.name}: already current")
            continue

        mode = fm.get("mode", "wrap")
        print(f"\n{d.name}: upstream changed ({mode})")

        if mode == "wrap":
            # Never auto-edit a wrapper — its whole value is the local rules.
            missing = [s for s in depended_sections(body) if s.lower() not in cur.lower()]
            for s in missing:
                print(f"  ! depended-on section gone: {s!r} — the wrapper may now be wrong")
                problems += 1
            snap = d / ".upstream-preview.md"
            snap.write_text(cur)
            print(f"  new upstream written to {snap.relative_to(REPO)} for review")
            print(f"  re-read it, confirm the wrapper's claims still hold, then:")
            print(f"    python3 refsync.py upgrade {d.name} --accept")
            if args.accept:
                bump_ref(d / "REF.md", sha256(cur), None)
                snap.unlink(missing_ok=True)
                print("  accepted: fingerprint updated")
        else:  # fork
            base = d / ".upstream" / "SKILL.md"
            ours = d / "SKILL.md"
            if not base.exists():
                print(f"  ! no merge base at {base.relative_to(REPO)} — cannot merge")
                problems += 1
                continue
            clean, merged = three_way(ours, base, cur)
            if clean:
                ours.write_text(merged)
                base.write_text(cur)
                bump_ref(d / "REF.md", sha256(cur), None)
                print("  merged cleanly; SKILL.md and merge base updated")
            else:
                out = d / "SKILL.md.merge"
                out.write_text(merged)
                print(f"  CONFLICT — resolve {out.relative_to(REPO)}, copy over SKILL.md,")
                print(f"  refresh .upstream/SKILL.md, then re-run with --accept")
                problems += 1

    print("\n--- validating ---")
    v = subprocess.run([sys.executable, str(REPO / "skill-miner" / "validate_skills.py")],
                       capture_output=True, text=True)
    print(v.stdout.strip() or v.stderr.strip())
    problems += v.returncode

    # Context-budget ratchet: an upgrade is exactly when a skill quietly grows.
    # Shrinks lower the ceiling here; growth past one fails the run.
    print("\n--- context budget ---")
    b = subprocess.run([sys.executable, str(REPO / "skill-miner" / "context_budget.py")],
                       capture_output=True, text=True)
    print(b.stdout.strip() or b.stderr.strip())
    problems += b.returncode

    print("\n--- re-applying load-out ---")
    loadout_rc = cmd_loadout(argparse.Namespace(
        apply=True, migrate=False, quiet=False,
        target=args.target, profile=requested_profile,
    ))
    return 1 if problems or loadout_rc else 0


# ------------------------------------------------------------------ loadout

def default_profile(target: str) -> str:
    # Always auto: each expanded target picks its own workstation profile, or
    # `core` when that profile's required runtime is missing. Passing `core`
    # (or any other name) remains explicit and strict.
    return AUTO_PROFILE


def loadout_path(profile: str) -> Path:
    candidate = LOADOUT_DIR / f"{profile}.txt"
    if candidate.exists():
        return candidate
    # Keep old checkouts and invocations working while loadout.txt remains the
    # workstation Claude load-out.
    if profile == "claude-dev":
        return LEGACY_LOADOUT
    return candidate


def read_loadout(profile: str) -> list[str]:
    path = loadout_path(profile)
    if not path.exists():
        return []
    names = []
    for line in path.read_text().split("\n"):
        line = line.split("#")[0].strip()
        if line:
            names.append(line)
    return names


def resolve(name: str) -> Path | None:
    for root in ROOTS:
        p = root / name
        if (p / "SKILL.md").exists():
            return p
    return None


def requested_targets(target: str) -> list[str]:
    return list(TARGET_GROUPS.get(target, [target]))


def kept_names() -> set[str]:
    if not KEEP_FILE.exists():
        return set()
    names = set()
    for line in KEEP_FILE.read_text().split("\n"):
        line = line.split("#")[0].strip()
        if line:
            names.add(line)
    return names


# ------------------------------------------------------------------ upstreams


@dataclass
class Upstream:
    name: str
    kind: str
    repo: str = ""
    ref: str = "main"
    files: tuple[str, ...] = ()
    install: str = ""
    update: str = ""
    provides: frozenset[str] = field(default_factory=frozenset)
    keep: bool = False


def _csv(value: str) -> frozenset[str]:
    return frozenset(part.strip() for part in value.split(",") if part.strip())


def read_upstreams() -> dict[str, Upstream]:
    if not UPSTREAMS_FILE.exists():
        return {}
    parser = configparser.ConfigParser(interpolation=None)
    parser.read(UPSTREAMS_FILE)
    out: dict[str, Upstream] = {}
    for name in parser.sections():
        s = parser[name]
        files = tuple(
            part.strip()
            for part in s.get("files", "").replace("\n", ",").split(",")
            if part.strip()
        )
        out[name] = Upstream(
            name=name,
            kind=s.get("kind", "").strip(),
            repo=s.get("repo", "").strip(),
            ref=s.get("ref", "main").strip() or "main",
            files=files,
            install=s.get("install", "").strip(),
            update=s.get("update", "").strip(),
            provides=_csv(s.get("provides", "")),
            keep=s.getboolean("keep", fallback=False),
        )
    return out


def provided_by_upstreams() -> set[str]:
    names: set[str] = set()
    for spec in read_upstreams().values():
        names |= spec.provides
    return names


def repo_skill_names() -> set[str]:
    return {path.parent.name for path in REPO.glob("*/SKILL.md")}


def is_optional_name(name: str) -> bool:
    """True when a load-out entry is neither in this repo nor an upstream provide.

    Those are machine-local third parties. A fresh clone must not fall back to
    `core` (or refuse the apply) just because they are absent.
    """
    if name in repo_skill_names() or name in provided_by_upstreams() or name in kept_names():
        return False
    return True


def partition_unresolved(names: list[str]) -> tuple[list[str], list[str]]:
    optional, blocking = [], []
    for name in names:
        (optional if is_optional_name(name) else blocking).append(name)
    return optional, blocking


def ensure_disabled() -> bool:
    return os.environ.get("CONAN_AGENT_ENSURE", "").strip().lower() in {
        "0", "false", "no", "off",
    }


def _run_logged(command: list[str], *, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    print(f"  $ {' '.join(command)}")
    result = subprocess.run(command, cwd=cwd, text=True, capture_output=True)
    if result.stdout.strip():
        print(result.stdout.rstrip())
    if result.stderr.strip():
        print(result.stderr.rstrip(), file=sys.stderr)
    return result


def pull_self() -> None:
    git_dir = REPO / ".git"
    if not git_dir.exists():
        print("repo: not a git checkout; skipped pull")
        return
    status = subprocess.run(
        ["git", "-C", str(REPO), "status", "--porcelain"],
        capture_output=True, text=True,
    )
    if status.returncode:
        print(f"repo: git status failed; skipped pull ({status.stderr.strip()})")
        return
    if status.stdout.strip():
        print("repo: dirty working tree; skipped pull (commit or stash, then re-run)")
        return
    result = _run_logged(["git", "-C", str(REPO), "pull", "--ff-only"])
    if result.returncode:
        print("repo: pull --ff-only refused; left the checkout alone")
        return
    print("repo: up to date" if "Already up to date" in (result.stdout + result.stderr)
          else "repo: pulled")


_SECTION_REF_RE = re.compile(r"(?<![\w/.-])sections/([\w.-]+\.md)")


def referenced_sections(rel: str, text: str) -> list[str]:
    """`sections/<x>.md` files a fetched upstream file tells the agent to read.

    gstack carves each skill's on-demand bodies into `<skill>/sections/*.md` and
    adds new ones between releases (ship grew from 2 to 11). A wrap that says
    "read the section the index names" is wrong the moment one of those files is
    missing from `.vendor/`, so they are fetched by reference, not by hand-list.
    """
    skill_dir = rel.split("/", 1)[0]
    return sorted({f"{skill_dir}/sections/{name}" for name in _SECTION_REF_RE.findall(text)})


def ensure_github_files(spec: Upstream) -> int:
    """Copy listed files from GitHub (or a test mirror) into .vendor/<name>/.

    Listed files are required: an unreachable one fails the run. Section files
    they reference are fetched best-effort: upstream occasionally references a
    section it has not committed (qa-only/sections/browser-setup.md, 2026-10-02),
    and that is reported, not fatal.
    """
    if not spec.repo or not spec.files:
        print(f"{spec.name}: github-files needs repo= and files=")
        return 1
    if "/" not in spec.repo:
        print(f"{spec.name}: repo must be owner/name, got {spec.repo!r}")
        return 1
    owner, repo = spec.repo.split("/", 1)
    dest = vendor_root() / spec.name
    wrote = skipped = 0
    queue = list(spec.files)
    required = set(spec.files)
    seen: set[str] = set()
    while queue:
        rel = queue.pop(0)
        if rel in seen:
            continue
        seen.add(rel)
        try:
            text = fetch_github_file(owner, repo, spec.ref, rel, cache=False)
        except Exception as exc:  # HTTP 404 on a referenced section, network error
            text = None
            if rel in required:
                print(f"  ! {rel}: unreachable ({exc})")
                return 1
        if text is None:
            if rel in required:
                print(f"  ! {rel}: unreachable")
                return 1
            print(f"  ? {rel}: referenced upstream but not published; skipped")
            continue
        if rel.endswith("SKILL.md"):
            queue.extend(s for s in referenced_sections(rel, text) if s not in seen)
        target = dest / rel
        if target.is_file() and target.read_text(encoding="utf-8", errors="replace") == text:
            skipped += 1
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        wrote += 1
        print(f"  + {rel}")
    print(f"{spec.name}: {wrote} fetched · {skipped} already current → {dest}")
    return 0


def _keep_missing_targets(name: str) -> list[str]:
    missing = []
    for target, path in TARGET_DIRS.items():
        if not (path / name / "SKILL.md").exists():
            missing.append(target)
    return missing


def ensure_npx(spec: Upstream) -> int:
    if not shutil.which("npx"):
        print(f"{spec.name}: npx is required ({spec.install or spec.update})")
        return 1
    missing = _keep_missing_targets(spec.name) if spec.keep else []
    cmdline = spec.install if missing or not spec.update else spec.update
    if not cmdline:
        print(f"{spec.name}: no install/update command")
        return 1
    if missing:
        print(f"{spec.name}: missing on {', '.join(missing)}")
    # Run from $HOME so a project-scoped installer cannot drop .claude/.codex
    # trees into this repo.
    verb = "install" if missing else "update"
    result = _run_logged(shlex.split(cmdline), cwd=expand_home("~"))
    if result.returncode:
        print(f"{spec.name}: {verb} failed")
        return 1
    # Exit 0 is not proof the skill landed: the installer picks its own harness
    # list, so a target it does not know stays empty while the command succeeds.
    unreached = _keep_missing_targets(spec.name) if spec.keep else []
    if unreached:
        print(f"{spec.name}: {verb} reported success but the skill is still "
              f"missing on {', '.join(unreached)} — name that harness in the "
              f"`install` providers in upstreams.ini")
        return 1
    print(f"{spec.name}: {'installed' if missing else 'updated'}")
    return 0


def upstreams_needed(profiles: set[str]) -> list[Upstream]:
    """Suites required by the selected profiles' load-outs, wraps, or keep list."""
    catalog = read_upstreams()
    if not catalog:
        return []
    wanted: set[str] = set()
    loadout_names: set[str] = set()
    for profile in profiles:
        if profile == "core":
            continue
        loadout_names.update(read_loadout(profile))
    if not loadout_names and not any(p != "core" for p in profiles):
        return []

    for d, fm, _body in ref_skills():
        if d.name in loadout_names:
            upstream = fm.get("upstream", "").strip()
            if upstream:
                wanted.add(upstream)
    for spec in catalog.values():
        if spec.provides & loadout_names:
            wanted.add(spec.name)
        # Design-engine keep-upstreams need a real display; skip them headless.
        if (
            spec.keep
            and spec.name in kept_names()
            and real_browser_available()
            and any(p != "core" for p in profiles)
        ):
            wanted.add(spec.name)
    return [catalog[name] for name in catalog if name in wanted]


def ensure_upstreams(profiles: set[str]) -> int:
    if ensure_disabled():
        print("ensure: skipped (CONAN_AGENT_ENSURE=0)")
        return 0
    needed = upstreams_needed(profiles)
    if not needed:
        print("ensure: no upstreams required")
        return 0
    rc = 0
    for spec in needed:
        print(f"\n--- ensuring {spec.name} ({spec.kind}) ---")
        if spec.kind == "github-files":
            rc |= ensure_github_files(spec)
        elif spec.kind == "npx":
            rc |= ensure_npx(spec)
        else:
            print(f"{spec.name}: unknown kind {spec.kind!r}")
            rc |= 1
    return rc


def cmd_ensure(args) -> int:
    requested = args.profile or default_profile(args.target)
    profiles = selected_profiles(args.target, requested, will_ensure=True)
    return ensure_upstreams(set(profiles.values()))


MANAGED_BROWSER_GLOBS = (
    # Playwright (its own cache, and the layout npm installs beside a project)
    ".cache/ms-playwright/chromium-*/chrome-linux/chrome",
    ".cache/ms-playwright/chromium-*/chrome-linux64/chrome",
    ".cache/ms-playwright/chromium_headless_shell-*/chrome-linux/headless_shell",
    "Library/Caches/ms-playwright/chromium-*/chrome-mac/Chromium.app/Contents/MacOS/Chromium",
    # Puppeteer
    ".cache/puppeteer/chrome/*/chrome-linux64/chrome",
    ".cache/puppeteer/chrome/*/chrome-mac*/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
)


def managed_browser_path() -> Path | None:
    """The first driver-managed browser binary on this host, or None.

    Checked before PATH because these never land on PATH: Playwright and
    Puppeteer keep their browsers in a per-user cache and launch them by
    absolute path. `PLAYWRIGHT_BROWSERS_PATH` relocates that cache, so it is
    honoured too.
    """
    roots = [HOME]
    relocated = os.environ.get("PLAYWRIGHT_BROWSERS_PATH", "").strip()
    if relocated and relocated != "0":
        roots.insert(0, Path(relocated))
    for root in roots:
        for pattern in MANAGED_BROWSER_GLOBS:
            for candidate in sorted(root.glob(pattern), reverse=True):
                if candidate.is_file() and os.access(candidate, os.X_OK):
                    return candidate
    return None


def real_browser_available() -> bool:
    """Return whether this host has a usable interactive browser runtime.

    Auto selection is intentionally conservative: a browser executable on a
    headless Linux host is not enough for workstation browser/design skills.
    Set CONAN_AGENT_BROWSER=1 to opt in on a host with a supported remote
    browser session; CONAN_AGENT_BROWSER=0 or CONAN_AGENT_HEADLESS=1 forces
    the production-safe profile.
    """
    override = os.environ.get("CONAN_AGENT_BROWSER")
    if override is not None:
        return override.strip().lower() in {"1", "true", "yes", "on"}
    if os.environ.get("CONAN_AGENT_HEADLESS", "").strip().lower() in {
        "1", "true", "yes", "on",
    }:
        return False

    # A DRIVER-MANAGED browser counts, and counts WITHOUT a display server.
    # Playwright and Puppeteer install their own Chromium outside PATH and run
    # it headless; that is how visual QA is actually done on a Linux server in
    # 2026, and it is exactly what the design/browser skills drive. Requiring
    # $DISPLAY for it was the bug: a host driving headless Chromium against
    # production all day was classified "no real browser" and silently lost 37
    # workstation skills, `design-qa` among them (2026-09-09).
    if managed_browser_path() is not None:
        return True

    executable = any(shutil.which(command) for command in BROWSER_COMMANDS)
    app_bundle = any(path.is_file() for path in BROWSER_APP_PATHS)
    if not (executable or app_bundle):
        return False
    if sys.platform == "darwin":
        return True
    # A browser ON PATH still needs somewhere to draw: without a driver to run
    # it headless, a bare executable on a Linux box with no display is not a
    # browser session anyone can use.
    return bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))


def unresolved_names(profile: str) -> list[str]:
    return sorted({name for name in read_loadout(profile) if resolve(name) is None})


def select_profile(
    target: str,
    requested: str,
    *,
    announce: bool = True,
    will_ensure: bool = False,
) -> str:
    """Resolve auto to a complete profile, keeping explicit profiles strict."""
    if requested != AUTO_PROFILE:
        return requested

    workstation = {"claude": "claude-dev", "codex": "codex-dev"}.get(target, f"{target}-dev")
    if target == "claude" and not real_browser_available():
        missing = unresolved_names(workstation)
        detail = f"; unavailable entries: {', '.join(missing)}" if missing else ""
        if announce:
            print(
                f"{target}/auto: no real browser detected; using core "
                f"(skipping {workstation} workstation/browser skills{detail})"
            )
        return "core"

    missing = unresolved_names(workstation)
    optional, blocking = partition_unresolved(missing)
    if will_ensure:
        provided = provided_by_upstreams()
        blocking = [name for name in blocking if name not in provided]
    if not blocking:
        if announce:
            skipped = f"; will skip optional: {', '.join(optional)}" if optional else ""
            print(f"{target}/auto: using {workstation}{skipped}")
        return workstation

    if announce:
        missing_text = ", ".join(blocking)
        print(
            f"{target}/auto: {workstation} is unavailable ({len(blocking)} "
            f"unresolved: {missing_text}); using core"
        )
    return "core"


def selected_profiles(
    target: str,
    requested: str,
    *,
    will_ensure: bool = False,
) -> dict[str, str]:
    return {
        name: select_profile(name, requested, will_ensure=will_ensure)
        for name in requested_targets(target)
    }


def repo_owned_link(path: Path) -> bool:
    if not path.is_symlink():
        return False
    try:
        path.resolve().relative_to(REPO)
        return True
    except (OSError, ValueError):
        return False


def installer_owned(path: Path) -> bool:
    """A real dir written by an upstream installer: every entry is a symlink
    pointing into one of ROOTS. gstack's ./setup produces exactly this."""
    if path.is_symlink() or not path.is_dir():
        return False
    entries = list(path.iterdir())
    if not entries:
        return False
    for e in entries:
        if not e.is_symlink():
            return False
        try:
            tgt = e.resolve(strict=True)
        except OSError:
            return False
        if not any(_under(tgt, r) for r in ROOTS):
            return False
    return True


def _under(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root.resolve())
        return True
    except (OSError, ValueError):
        return False


def same_skill(a: Path, b: Path) -> bool:
    """Two install layouts of one skill: their SKILL.md is the same file."""
    try:
        return (a / "SKILL.md").resolve(strict=True) == (b / "SKILL.md").resolve(strict=True)
    except OSError:
        return False


def _drop(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)


def apply_loadout(target: str, profile: str, apply: bool, quiet: bool) -> int:
    active = TARGET_DIRS[target]
    profile = select_profile(target, profile, announce=not quiet)
    wanted = read_loadout(profile)
    label = f"{target}/{profile}"
    if not wanted:
        print(f"{label}: load-out is empty or missing: {loadout_path(profile)}")
        return 1

    if active.is_symlink():
        print(f"! {active} is still a symlink to {active.resolve()}")
        print("  run this command again with --migrate")
        return 1

    keep = kept_names()
    have = {p.name for p in active.iterdir()} if active.exists() else set()
    have -= keep
    want = set(wanted) - keep
    missing = sorted(want - have)
    collisions = []
    relink = []
    for name in sorted(want & have):
        path = active / name
        expected = resolve(name)
        try:
            actual = path.resolve(strict=True)
        except OSError:
            actual = None
        if expected is None or actual == expected.resolve():
            continue
        if actual is None and path.is_symlink():
            # A dangling link (the checkout moved, or an old clone was deleted)
            # protects nothing; repoint it instead of refusing the whole apply.
            relink.append(name)
            continue
        if installer_owned(path) and same_skill(path, expected):
            relink.append(name)
            continue
        collisions.append((name, actual, expected.resolve()))

    for name, actual, expected in collisions:
        print(f"  ! '{name}' collision: {actual or 'broken link'} (expected {expected})")
    if collisions:
        print(f"{label}: refusing to overwrite {len(collisions)} existing skill collision(s)")
        return 1

    # Claude's directory is deliberately an exact curated load-out. Codex's
    # ~/.agents/skills may also contain suites managed by other installers, so
    # only remove links into this repo when changing Codex profiles.
    if target == "claude":
        extra = sorted(have - want)
    else:
        extra = sorted(
            name for name in have - want if repo_owned_link(active / name)
        )

    unresolved = [n for n in missing if resolve(n) is None]
    optional, blocking = partition_unresolved(unresolved)
    for n in optional:
        print(f"  skip '{n}' (optional third-party; not in repo, no upstream installer)")
    for n in blocking:
        print(f"  ! '{n}' in {profile} resolves to no skill in any root")
    if blocking:
        print(f"{label}: refusing a partial apply ({len(blocking)} unresolved)")
        return 1
    skip = set(optional)
    missing = [n for n in missing if n not in skip]
    want = {n for n in want if n not in skip}

    if not quiet:
        print(
            f"{label}: {len(want)} wanted · {len(missing)} to add · "
            f"{len(relink)} to relink · {len(extra)} to remove"
        )
        for n in missing:
            print(f"    + {n}")
        for n in relink:
            print(f"    ~ {n} (dangling or installer-layout entry → canonical link)")
        for n in extra:
            print(f"    - {n}")

    if not apply:
        if missing or relink or extra:
            print("  (dry run — re-run with --apply)")
        return 0

    active.mkdir(parents=True, exist_ok=True)
    for n in missing + relink:
        src = resolve(n)
        dst = active / n
        if dst.exists() or dst.is_symlink():
            _drop(dst)
        dst.symlink_to(src)
        print(f"    linked {n} -> {src}")

    for n in extra:
        p = active / n
        if p.is_symlink():
            p.unlink()
            print(f"    unlinked {n}")
        elif target == "claude":
            # Never delete real content that lives only here.
            park = HOME / ".shared-ai-skills" / n
            if installer_owned(p):
                shutil.rmtree(p)
                print(f"    removed {n} (installer layout; content lives upstream)")
            elif park.exists():
                shutil.rmtree(p)
                print(f"    removed {n} (real dir; copy retained at {park})")
            else:
                print(f"    ! {n} is a real directory with no upstream copy — left in place")
    return 0


# ------------------------------------------------------------------ dead hooks

def prune_dead_hooks(settings_path: Path | None = None, *, dry_run: bool = False) -> list[str]:
    """Drop `hooks` entries in ~/.claude/settings.json whose command script no longer exists.

    Why: gstack's installer writes an absolute Stop hook
    (`~/.claude/skills/gstack/hosts/claude/hooks/timeline-stop-hook`) into the
    global settings. This load-out keeps gstack OUT of `~/.claude/skills` (wrap
    mode), so that path is dead by design and every Stop event prints
    "No such file or directory". Removing the entry is safe: the hook is
    gstack-only timeline telemetry and fail-open. Returns the removed commands.
    """
    import json
    path = settings_path or (HOME / ".claude" / "settings.json")
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    hooks = data.get("hooks")
    if not isinstance(hooks, dict):
        return []
    removed: list[str] = []
    for event, groups in list(hooks.items()):
        kept_groups = []
        for group in groups if isinstance(groups, list) else []:
            entries = group.get("hooks", []) if isinstance(group, dict) else []
            alive = []
            for h in entries:
                cmd = h.get("command", "") if isinstance(h, dict) else ""
                exe = cmd.split()[0] if cmd else ""
                if h.get("type") == "command" and exe.startswith("/") and not Path(exe).exists():
                    removed.append(cmd)
                else:
                    alive.append(h)
            if alive:
                group["hooks"] = alive
                kept_groups.append(group)
        if kept_groups:
            hooks[event] = kept_groups
        else:
            del hooks[event]
    if removed and not dry_run:
        if not hooks:
            data.pop("hooks", None)
        backup = path.with_name(path.name + ".bak-dead-hooks")
        backup.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return removed


def cmd_loadout(args) -> int:
    profile = args.profile or default_profile(args.target)
    if args.migrate:
        return migrate(args.target, profile)

    rc = max(
        apply_loadout(target, profile, args.apply, args.quiet)
        for target in requested_targets(args.target)
    )
    dead = prune_dead_hooks(dry_run=not args.apply)
    if dead and not args.quiet:
        verb = "removed" if args.apply else "would remove"
        print(f"{verb} {len(dead)} dead hook(s) from ~/.claude/settings.json: " + ", ".join(dead))
    return rc


# ------------------------------------------------------------------ rescue

SHARED = HOME / ".shared-ai-skills"
SKIP_DIRS = {"node_modules", ".git", "dist", "build", "__pycache__", ".venv"}


def orphans() -> list[Path]:
    """Skills that exist ONLY in ~/.shared-ai-skills — not gstack's, not symlinks.

    That tree has no git remote, so anything here exists on one machine only.
    """
    if not SHARED.is_dir():
        return []
    gstack_own = {p.name for p in (SHARED / "gstack").iterdir() if p.is_dir()} \
        if (SHARED / "gstack").is_dir() else set()
    out = []
    for p in sorted(SHARED.iterdir()):
        if p.name.startswith(".") or p.name == "gstack" or p.is_symlink() or not p.is_dir():
            continue
        if p.name in gstack_own or p.name.startswith("_gstack"):
            continue
        out.append(p)
    return out


def dir_size_kb(d: Path) -> tuple[int, int]:
    """(kilobytes, file count) excluding SKIP_DIRS."""
    total = files = 0
    for f in d.rglob("*"):
        if any(part in SKIP_DIRS for part in f.parts):
            continue
        if f.is_file() and not f.is_symlink():
            try:
                total += f.stat().st_size
                files += 1
            except OSError:
                pass
    return total // 1024, files


def cmd_rescue(args) -> int:
    found = orphans()
    if not found:
        print("no orphan skills — nothing lives only in ~/.shared-ai-skills")
        return 0

    rows = [(p, *dir_size_kb(p)) for p in found]
    rows.sort(key=lambda r: -r[1])
    big = [r for r in rows if r[1] > args.max_kb]

    print(f"{len(rows)} skills exist only in {SHARED} (no git remote there):\n")
    for p, kb, n in rows:
        mark = "  [SKIP: over --max-kb]" if kb > args.max_kb else ""
        print(f"  {p.name:30} {kb:>8,} KB  {n:>5} files{mark}")
    if big:
        print(f"\n  {len(big)} skipped as bulk assets — reinstall them from source instead"
              f" of backing them up.")

    if not args.out:
        print("\n(report only — pass --out <dir> to write a tarball)")
        return 0

    import tarfile
    dest = Path(args.out).expanduser()
    dest.mkdir(parents=True, exist_ok=True)
    tar_path = dest / f"orphan-skills-{date.today().isoformat()}.tar.gz"

    def keep(ti: tarfile.TarInfo):
        return None if any(part in SKIP_DIRS for part in Path(ti.name).parts) else ti

    with tarfile.open(tar_path, "w:gz") as tar:
        for p, kb, _ in rows:
            if kb > args.max_kb:
                continue
            tar.add(p, arcname=p.name, filter=keep)
    print(f"\nwrote {tar_path} ({tar_path.stat().st_size // 1024:,} KB)")
    print("Keep this off the machine — that is the entire point.")
    return 0


def migrate(target: str, profile: str) -> int:
    """Convert legacy skill-dir symlinks, then apply the selected load-out."""
    for name in requested_targets(target):
        active = TARGET_DIRS[name]
        if not active.is_symlink():
            active.mkdir(parents=True, exist_ok=True)
            continue
        old_target = active.resolve()
        backup = active.parent / f"{active.name}.symlink-backup-{date.today().isoformat()}"
        if backup.exists() or backup.is_symlink():
            print(f"! backup already exists; refusing to overwrite: {backup}")
            return 1
        print(f"{active} -> {old_target}")
        active.rename(backup)
        active.mkdir()
        print(f"  old symlink preserved as {backup}")

    return max(
        apply_loadout(name, profile, True, False)
        for name in requested_targets(target)
    )


# ------------------------------------------------------------------ main

def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    st = sub.add_parser("status")
    st.add_argument("--target", choices=["claude", "codex", "agy", "both", "all"], default="claude")
    st.add_argument("--profile", help="load-out profile or auto (defaults to auto on one target)")
    st.add_argument("--all-upstreams", action="store_true",
                    help="also check vendored SOURCE.txt releases and npx upstream npm versions")
    st.add_argument("--drift-only", action="store_true",
                    help="check every REF.md, vendored SOURCE.txt, and npx upstream; skip local load-out diff (for CI)")

    up = sub.add_parser("upgrade")
    up.add_argument("names", nargs="*")
    up.add_argument("--accept", action="store_true",
                    help="record the new upstream fingerprint after reviewing it")
    up.add_argument("--target", choices=["claude", "codex", "agy", "both", "all"], default="all")
    up.add_argument("--profile", help="load-out profile or auto (defaults to auto)")

    en = sub.add_parser("ensure", help="fetch wrap sources and keep-upstreams the load-out depends on")
    en.add_argument("--target", choices=["claude", "codex", "agy", "both", "all"], default="all")
    en.add_argument("--profile", help="load-out profile or auto (defaults to auto)")

    lo = sub.add_parser("loadout")
    lo.add_argument("--apply", action="store_true")
    lo.add_argument("--migrate", action="store_true")
    lo.add_argument("--quiet", action="store_true")
    lo.add_argument("--target", choices=["claude", "codex", "agy", "both", "all"], default="claude")
    lo.add_argument(
        "--profile",
        help="load-out profile under ref-skills/loadouts; defaults to auto on one target and core for both",
    )

    rc = sub.add_parser("rescue", help="find skills that exist only on this machine")
    rc.add_argument("--out", help="directory to write the backup tarball into")
    rc.add_argument("--max-kb", type=int, default=5000,
                    help="skip anything bigger; bulk assets belong in a reinstall, "
                         "not a backup (default 5000)")

    args = ap.parse_args()
    if args.cmd == "status":
        return cmd_status(args)
    if args.cmd == "upgrade":
        return cmd_upgrade(args)
    if args.cmd == "ensure":
        return cmd_ensure(args)
    if args.cmd == "rescue":
        return cmd_rescue(args)
    return cmd_loadout(args)


if __name__ == "__main__":
    sys.exit(main())
