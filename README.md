# conan-agent-skills

My personal, reusable agent skills for Claude Code, Codex and Antigravity CLI (agy). This repo is
the single source of truth; each agent gets a curated set of symlinks into it.
"Installed" and "active" are deliberately separate, because upstream suites install far
more than should be competing for the model's attention.

| Agent | User-scope skill directory | Load-out profile |
|---|---|---|
| Claude Code | `~/.claude/skills` | `claude-dev` (workstation) / `core` (headless) |
| Codex | `~/.agents/skills` — its documented user scope; it follows symlinks | `codex-dev` |
| Antigravity CLI (agy) | `~/.gemini/config/skills` | `agy-dev` |

On another server, verify discovery from the actual project directory in a fresh session.
Check for shadowing or duplicate names in project and parent directories. Follow the
[Claude Code](https://code.claude.com/docs/en/skills),
[Codex](https://developers.openai.com/codex/skills) and
[Antigravity](https://antigravity.google/docs/skills) discovery rules. A remote
Antigravity conversation needs a repository or uploaded skill even if the local
CLI sees the personal symlink.

Skills use Markdown entrypoints; optional scripts and harness-specific references have
platform requirements. Check the active tools before executing a referenced recipe.

Model policy: **the lead slot belongs to the active harness, and the harness lead owns
final quality; workers implement scoped work and never grant final acceptance.** Leads are
not substituted across harnesses. Per-harness tables, model IDs, pricing, retirement dates
and harness mechanics, with their verification dates, live in
[model routing](agent-orchestration/sections/routing.md).
See [the audit](SKILL-AUDIT.md) for findings and validation limits, including the
2026-12-20 pass across all 39 skills and the 2026-12-22 model-release update.

Workstation profiles for Codex and agy include all 39 repository skills plus the
optional React skill. `verify` works in each harness; automatic pre-commit invocation
depends on the harness. Profile definitions do not prove live discovery or equal
task performance. Claude session backup remains a Claude-data workflow regardless
of which agent executes it.

Bootstrap installs the shared quality bar for each selected harness, including
`~/.gemini/AGENTS.md` for agy. `--with-mcp` configures Context7 for all three.
Real routing checks for Claude, Codex and agy use
[the trigger evaluator](skill-miner/TRIGGER-EVAL.md); structural validity and
successful loading do not establish equal task performance.

Project rules use one source: `AGENTS.md`, with native Claude/Gemini import adapters.
See [the shared-rule convention](coding-env-bootstrap/PROJECT-RULES.md) for safe
migration and drift checks; never save shared rules independently per platform.

Skill listings are budgeted. Claude Code gives them 1% of the context window and drops
the descriptions of the least-used skills first; Codex caps them at `skills.max_context_tokens`
(2% of the window, at most 10,000 tokens) and shortens descriptions before dropping skills.
An over-full listing does not fail loudly — it goes quiet. Descriptions therefore open with
their trigger clause, and 11 niche or by-name skills are set to `name-only` in
[`coding-env-bootstrap/templates/claude-settings.core.json`](coding-env-bootstrap/templates/claude-settings.core.json).

**[MANUAL.md](MANUAL.md) — start here** (tiếng Việt): what's here, what fires when,
how to upgrade, how to roll back.

## Setup on a new machine

```bash
git clone https://github.com/nhocconan/conan-agent-skills.git ~/.conan-agent-skills
python3 ~/.conan-agent-skills/coding-env-bootstrap/harness.py \
  apply --target all --profile auto --with-mcp
```

That one command links the skills, fetches the few gstack markdown files the wrappers
read (into `.vendor/gstack/`, not a gstack install), and on a workstation installs
impeccable for UI work. For a headless host, pass `--profile core` to select the 12 general-development skills for all targets.
Mobile/store, course, quant, demo, and UI specialists remain available in the
repository and workstation profiles; enable them only for relevant projects.

Full runbook (toolchain, agent CLIs, plugins, MCP, secrets):
[`coding-env-bootstrap/BOOTSTRAP.md`](coding-env-bootstrap/BOOTSTRAP.md).

## Upgrading everything

```bash
python3 ~/.conan-agent-skills/ref-skills/refsync.py upgrade
```

`upgrade` now does the whole sequence: fast-forward this repo (skips if the tree is
dirty), fetch wrap sources from GitHub into `.vendor/`, update impeccable when the
selected profile needs it, re-check wrapper fingerprints, validate, then re-apply the
load-out. Default target is `all` (Claude + Codex + agy); default profile is `auto`.

Do **not** run gstack's `./setup` or `/gstack-upgrade` — that writes its entire suite into
`~/.claude/skills`. This repo only needs the markdown the wrappers point at. See
[`ref-skills`](ref-skills/SKILL.md).

On Claude, `auto` requires a browser for the workstation profile. Codex and agy select their
workstation profiles whenever required entries resolve. Third-party skills that live only on this machine (no installer,
not in this repo) are skipped on a fresh clone instead of aborting the apply.

## The design stack — who owns what

One entry point, then layered owners, so they do not compete. Any change a user will see
starts in conan `frontend-design`; it calls the others.

| Layer | Owner | Fires when |
|---|---|---|
| Entry point & loop | [`frontend-design`](frontend-design/SKILL.md) (conan) | any visible UI change, chrome and "small" tweaks included: ground in DESIGN.md and tokens → plan → build → shots 1440/390 light+dark → second-reader critique → iterate → before/after report |
| Counted critique | [`design-qa`](design-qa/SKILL.md) | step 5 of the loop, and any "looks wrong" report — 12-criterion rubric, product-UI tells, `layout-probe.js` |
| Deep commands | **impeccable** (upstream, `keep.txt`) | called by name from the loop: `critique`, `polish`, `layout`, `typeset`, `clarify`, `adapt`, `harden`, `distill`; `shape` for a new surface; `document` for DESIGN.md; `detect <url>` for rendered tells. Its edit hook is a source scan, not a composition review |
| Taste gate | [`frontend-design/sections/taste-gate.md`](frontend-design/sections/taste-gate.md) (vendored taste-skill 2.5.1, MIT) | on demand: new design or redesign, UI/design review, or when asked; T1-T9 scored at loop step 5, a failed row blocks acceptance |
| Marketing aesthetic | `frontend-design` (official Anthropic plugin, `frontend-design:frontend-design`) | aesthetic direction for marketing pages only |
| Correctness gates | [`a11y-audit`](a11y-audit/SKILL.md), [`web-perf-audit`](web-perf-audit/SKILL.md) | WCAG 2.2 AA; LCP/INP/CLS. Neither is negotiable by taste |
| Feature floor | [`admin-crud-standards`](admin-crud-standards/SKILL.md) | any admin/list/CRUD screen — pagination, filters, confirms |

impeccable installs its own per-harness trees (`.claude/`, `.agents/`, `.agent/`, and a
dozen more) and is therefore listed in [`ref-skills/loadouts/keep.txt`](ref-skills/loadouts/keep.txt),
which the load-out neither creates nor removes. `refsync.py upgrade` / `ensure` is what
runs it — do not run that installer by hand.

Its `install` names the harnesses explicitly (`--providers=claude,codex,cursor,antigravity`).
Auto-detection finds the first three and silently skips agy, whose skills live under
`~/.gemini/config/skills` — impeccable calls that harness `antigravity` and writes it only
when asked by name. `ensure` now fails when a `keep` skill is still missing from a target
after the installer exits 0, so that gap cannot pass as green again.

The `~/.shared-ai-skills/frontend-design` copy was retired on 2026-09-05: a 2026-01
Codex-era port that shadowed the current official plugin under the same `name:`. See the
note at the end of [`ref-skills/loadout.txt`](ref-skills/loadout.txt).

## Evidence-driven engineering & skill evolution

Core engineering skills share one constraint hierarchy: eliminate recurring mistakes in
architecture/APIs/types/safe defaults first, mechanically detect remaining shapes in
existing tests/linters/CI before adding new scripts, reserve concise prose rules for
genuine judgment, and use human review for unknown risks and authority (`bug-class-audits`,
`coding-env-bootstrap/PROJECT-RULES.md`).

- **Domain-matched self-verification:** specify convincing proof before editing
  (`effective-development/VERIFICATION-EVIDENCE.md`: UI flows, analytics reconciliation,
  API contracts, stateful invariants/idempotency, distributed telemetry; cold-start +
  known-failure checks for reusable harnesses; selective property/formal methods only where
  complexity and risk justify cost).
- **On-demand SDLC audit:** ask `"audit our SDLC"` or `"cải tổ quy trình cho agent"` to
  run [`agentic-sdlc-audit`](agentic-sdlc-audit/SKILL.md) (defaults to read-only
  `audit-only`; supports `audit + propose plan` and explicitly authorized implementation;
  does not fire on routine feature work).
- **Evolution & controlled ablation:** separate discovery (`validate_skills.py`,
  `context_budget.py`), trigger accuracy (`trigger_eval.py`) and task performance
  (`skill-miner/ablation_eval.py`). See
  [`skill-miner/EVOLUTION-AND-ABLATION.md`](skill-miner/EVOLUTION-AND-ABLATION.md).

```bash
python3 skill-miner/validate_skills.py                 # structural + YAML + refs + slop
python3 skill-miner/context_budget.py --no-ratchet     # always_on / eager / on_demand caps
python3 skill-miner/ablation_eval.py audit-repo --root .  # static simplify/overlap/coverage scan
python3 skill-miner/ablation_eval.py score .agents/ablation-run.json  # score paired ablation
```

## Adding or changing a skill

1. Create or update `<skill-name>/SKILL.md` (frontmatter: `name` matching the directory,
   `description` opening with `"Use when"`, ≤ 520 chars), putting conditional detail in
   on-demand references (`sections/` or sibling `.md` with `## Contents` when > 100 lines).
2. Register new skills in `ref-skills/loadouts/` (and [`ref-skills/loadout.txt`](ref-skills/loadout.txt)
   for Claude workstation), plus `skill-miner/context-budget.json` and
   `skill-miner/trigger-set.synthetic.json`, then apply the load-out when ready:
   `refsync.py loadout --target <claude|codex|agy|all> --profile <name> --apply`.
3. **Validate** — run `validate_skills.py`, `context_budget.py --no-ratchet`, relevant
   `unittest` suites, and `trigger_eval.py` across affected harnesses whenever a frontmatter
   `description` changes. Errors here make a skill silently untriggerable.
4. Update the index below and [`MANUAL.md`](MANUAL.md), commit, and push when authorized.

Deriving from someone else's skill instead? Read [`ref-skills`](ref-skills/SKILL.md) —
wrap by default, fork only when you mean to diverge.

## Skill index

| # | Skill | What it does |
|---|---|---|
| 1 | [store-screenshots](store-screenshots/SKILL.md) | Branded store screenshots and App Preview videos from real captures. Current slot guidance, copy and rendering templates; silent preview by default, optional voiceover. Verify current submission requirements. |
| 2 | [admin-crud-standards](admin-crud-standards/SKILL.md) | Non-negotiable baseline for every admin/list/CRUD/upload page: pagination + search + filters everywhere, type-ahead & tree pickers, destructive-action confirms, preview-before-commit upload flows, menu reachability — and accessible sortable tables. |
| 3 | [a11y-audit](a11y-audit/SKILL.md) | WCAG 2.2 AA UI-correctness auditor (distinct from aesthetics): automated axe/Lighthouse pass + manual keyboard/screen-reader pass covering focus, ARIA, contrast (both themes), labeled inputs, 24px touch targets, reduced-motion, semantic HTML and the new 2.2 criteria. Report findings; when fixes are requested, repair and re-check. |
| 4 | [secure-code-audit](secure-code-audit/SKILL.md) | Portable, vendor-neutral app-sec pass: secret scan (gitleaks/trufflehog) → dependency/CVE audit (npm/pip/osv/trivy) → SAST (semgrep/bandit/gosec) → manual OWASP Top 10 review (access control, injection, crypto, SSRF, file-upload, multi-tenant) → LLM/AI feature review (prompt injection, tool-call authz, RAG tenancy, output handling, denial-of-wallet). Severity-ranked findings; fixes when requested. Inspect scanner network behavior. |
| 5 | [web-perf-audit](web-perf-audit/SKILL.md) | Runtime Core Web Vitals & full-stack delivery audit (LCP / INP / CLS) — real-RTT Chromium + Lighthouse + `Server-Timing` + bundle analysis, vendor-neutral compression (`br`/`zstd` off Node), zero-stale-deploy caching (with optional CDN/Cloudflare notes), Early Hints/font trimming, dynamic `<Link>` prefetch storms, parallel SQL/SSR waterfalls, and CI budgets. Complements `vercel-react-best-practices`. |
| 6 | [anti-slop-review](anti-slop-review/SKILL.md) | Fact-check & de-slop content (courses, docs, UI copy): consequential/current claims checked against suitable evidence, delete AI-filler patterns, language/proofreading pass, anonymization before publishing. |
| 7 | [docs-sync](docs-sync/SKILL.md) | Update PRDs, user guides, decision logs and business rules against the shipped product. Match the project’s existing format, verify served docs and check diagrams in its renderer. |
| 8 | [appstore-review-guard](appstore-review-guard/SKILL.md) | Review current store policies, entitlement/restore states, privacy disclosures, anonymous usable metadata links, screenshot assets, and release-only behavior. Keeps a rejection ledger; does not guarantee acceptance. |
| 9 | [metric-integrity](metric-integrity/SKILL.md) | Correctness audit for every displayed number (KPIs, dashboards, reports): no fabricated multipliers or fake denominators (render `—` + mode discriminator), one source of truth per formula (FE/BE/recon never drift), global filters reach every query block, business-timezone date bucketing, locale-aware formatting, operator-style verification against the source DB. |
| 10 | [backtest-integrity](backtest-integrity/SKILL.md) | Honesty checklist for quant/trading research: "great result = suspect a bug first", correct annualization, point-in-time features (slice equity, never pre-filter data), empirical survivorship testing, costs/capacity, walk-forward OOS + champion/challenger + decay monitoring, auditable provenance (config hash + data fingerprint), promotion gate before live money. |
| 11 | [demo-data-craft](demo-data-craft/SKILL.md) | Convincing, safe demo/seed data in three tiers: masked clone of a real tenant (uniform tokens so joins survive, dynamic table discovery, secrets faked, sensitive-data review), synthetic story-shaped seeds (internally consistent, one idempotent command), capture-time seeding for screenshots — plus env-gated demo forcing (inert by default) and a self-bootstrapping runbook. |
| 12 | [bug-class-audits](bug-class-audits/SKILL.md) | Fix the class at the highest proportionate layer within scope: architecture/APIs/types first, existing checks/tests/CI next, new audit scripts only when needed (cited allowlists, baselines that only move down), and concise prose rules only for genuine judgment calls. |
| 13 | [interactive-course-builder](interactive-course-builder/SKILL.md) | House standard for interactive HTML courses (single self-contained file, LMS-embedded or standalone): tested `template.html` + full `reference.md` spec — semantic-token design system with per-course themes, **light-default + persisted dark toggle**, responsive 375px→desktop, component kit (lesson cards, SVG diagrams `dgm-*`, images, callouts, comparisons, takeaways ⭐, scenario quizzes ⭐), L1→L5 leveled pedagogy, WCAG 2.2 AA (aria-current, live regions, focus management), framework-free engine with resume/progress/keyboard nav + optional LMS `postMessage` contract. |
| 14 | [senior-operator](senior-operator/SKILL.md) | Cross-project craft handoff: operating manual, per-repo execution maps, and a distill recipe. The canonical `AGENTS.md` wins; `CLAUDE.md` and `GEMINI.md` remain import-only adapters. |
| 15 | [agent-session-backup](agent-session-backup/SKILL.md) | Back up Claude Code transcripts on supported hosts and Cowork history on macOS. Filter by each session’s working directory, preview a restore, and merge into existing history. Cowork account mapping can move sessions into the active space. |
| 16 | [mobile-app-playbook](mobile-app-playbook/SKILL.md) | End-to-end playbook for building & shipping top-chart Android+iOS apps/games, written as a strong-model→weaker-model handoff: numeric quality bar (§0) + model-tier orchestration (§OP), KMP/CMP architecture seams & platform traps, game-feel/UX checklists, retention meta-system ladder, store-policy-proof monetization (Families ads, consent stack, money-correctness matrix), fake-green-proof verification discipline with cold-repo `verify.sh` bootstrap, submission rollout ladder + staged-release dwell rules, ASO (listing, review-prompt policy, localization), LiveOps cadence, and a generalized failure catalog. Fact-checked against Apple/Google primary docs. |
| 17 | [agent-orchestration](agent-orchestration/SKILL.md) | The harness lead [verifies progress across hosts](agent-orchestration/sections/fleet-verification.md), splits independent workstreams, staffs workers from the per-harness routing table, reviews evidence, integrates, and owns final quality. Includes scoped briefs, lane-to-config enforcement, resumable tracking, bounded escalation, and proportional verification. |
| 18 | [resilient-data-harvest](resilient-data-harvest/SKILL.md) | Data collection that survives reality — per-item checkpointing with a manifest (a dropped connection costs one unit, not the run), human-paced serialized requests with backoff instead of block/CAPTCHA escalation, driving the operator's real logged-in session, schema/volume drift detection against the previous run, a staging quality gate before ingest, and the rule that the harvester updates itself the moment reality changes. Plus migration invariants: preserve identity/timestamps, suppress notifications, dry-run first. |
| 19 | [coding-env-bootstrap](coding-env-bootstrap/SKILL.md) | Reproduce this coding-agent environment on a new/remote machine: `BOOTSTRAP.md` is an agent-executable runbook (toolchain → agent CLIs → skills repo → portable settings → plugins → MCP → secrets protocol → live verification) tiered `[CORE]`/`[DEV]`/`[MAC]` so a production box gets the useful half, not the workstation clone; `AUDIT.md` records the source-machine scan and the changes to make (secrets out of `settings.json`, allowlist instead of blanket dangerous mode, unversioned skill tree, malformed frontmatter). |
| 20 | [skill-miner](skill-miner/SKILL.md) | Mine authorized Claude, Codex and agy histories with source references, exact replay tracking, archive coverage and private digests, and drive evidence-based skill evolution (add, consolidate, simplify, retire, promote to project-local enforcement) with `ablation_eval.py` guardrails separating discovery, triggers and task performance. |
| 21 | [ref-skills](ref-skills/SKILL.md) | Derive skills from upstream suites and keep them current. Two modes — **wrap** (own ~50 lines that fix upstream's triggering + carry house rules, point at the 1,000–2,000-line original by path; the only workable mode for gstack, which is binary-backed) and **fork** (vendor `.upstream/` as a merge base, `git merge-file --diff3` on upgrade). `refsync.py` does drift detection by fingerprint, merges, validates, and **re-applies the load-out** — necessary because gstack's installer rewrites `~/.claude/skills` with its whole suite on every upgrade and no flag prevents it. |
| 22 | [shipping-changes](shipping-changes/SKILL.md) | Wrap over gstack `ship`. Carries the house rules upstream gets wrong: repository branch/review controls, operator commit identity with no assistant attribution, hooks must pass rather than be skipped, and never pipe a gate through `tail`/`head` (the exit code becomes the pipe's). |
| 23 | [investigating-bugs](investigating-bugs/SKILL.md) | Local diagnosis/proof workflow: preserve reproduction, test causes in isolated probes, verify the presupposition, prove fail-before/pass-after and escalate recurring classes. Includes flake, order-dependence, race, metric-regression and shared-helper probes; retired upstream provenance is archived. |
| 24 | [browsing-web](browsing-web/SKILL.md) | Wrap over gstack `browse` (compiled binary — wrap is the only possible mode). Uses the selected, available browser with evidence and session discipline. Don't stop to re-confirm an already-open logged-in session; bulk collection hands off to `resilient-data-harvest`. |
| 25 | [web-qa](web-qa/SKILL.md) | Wrap over gstack `qa` + `qa-only` — one job with a mode switch, not two skills. **Report-only is the default**; fixing happens only when asked, and then under the `shipping-changes` house rules. Every finding carries an artifact and is reproduced before it is written down; the scope and tier actually covered are stated, not implied. Routes visual defects to `design-qa`, wrong numbers to `metric-integrity`. Uses the project-approved or user-selected available browser. |
| 26 | [design-qa](design-qa/SKILL.md) | Counted critique of rendered screens: 12-criterion rubric, product-UI tells, `layout-probe.js` (bar control/icon/gap consistency, odd-one-out, ragged rows, prose walls, ungrouped panels). Step 5 of `frontend-design`'s loop; report-only unless fixes are requested. |
| 27 | [autonomous-loops](autonomous-loops/SKILL.md) | Design bounded recurring agent jobs with a trigger, reviewed prompt, hard gate, stop condition, and staged write access. |
| 28 | [dev-env-lifecycle](dev-env-lifecycle/SKILL.md) | Own the lifecycle of everything a run starts. Inventory before starting; one documented `up`/`down`/`status` artifact each; `down` reclaims **all** of it (workers, schedulers, tunnels, sidecars), verified against the port and process tables rather than an exit code; scratch output is ephemeral by default; confirm-with-sizes before deleting anything you did not create, and delete the files, not just the index row. Inverts on a `prod` host: inventory and report only. |
| 29 | [remote-host-access](remote-host-access/SKILL.md) | Diagnose DNS, routes, firewalls, listening sockets, activation, and auth from evidence. Refusal may be a listener or firewall REJECT. Authorized repairs preserve management access and narrow exposure. |
| 30 | [tenant-scope-integrity](tenant-scope-integrity/SKILL.md) | Scope as an argument, not a filter. Five invariants: every write carries an explicit scope; "none selected" is a defined state and never means *all* on a write; scoped writes are constrained at the layer nearest the database; **every uniqueness/upsert/idempotency key is scope-prefixed** (where the cross-tenant overwrite actually happens); the selection is visible and persisted. Ranked failure sites — imports, connectors, jobs and retries, bulk deletes, admin tooling, caches. Covers the write path `metric-integrity` and `secure-code-audit` both miss. |
| 31 | [reference-parity](reference-parity/SKILL.md) | Rebuilding to match an existing artifact: extract the reference's own inventory first — every tab, sub-tab, content type, **state** (empty/partial/error/denied), input and number — turn it into a parity checklist with status + evidence + decision columns, and report progress as a fraction, not as effort. Order of work is the reviewer's order: coverage → content → hierarchy → polish. Deliberate differences are recorded as decisions; the reference is the oracle, and where it looks wrong that is a finding for its owner. |
| 32 | [effective-development](effective-development/SKILL.md) | Verification sized to the change: read the repo's gate policy first; specify domain-matched evidence before editing (UI, analytics, APIs, stateful, distributed; cold-start + known-failure proof for reusable harnesses; selective property/formal methods); affected checks per batch with mechanical widening; fail-before/pass-after; valid evidence reuse; required gates stay full. |
| 33 | [frontend-design](frontend-design/SKILL.md) | Mandatory loop for any visible UI change: ground in DESIGN.md and tokens, plan, build, screenshot 1440/390 in both themes, critique by a second reader against `design-qa`'s rubric, iterate, report before/after. Landing-page path (strategy + counted motion budget, summarized from elayadesign/ai-design-skills, MIT), app-page path, routing to impeccable commands. |
| 34 | [verify](verify/SKILL.md) | Pre-commit check: runs the repo's own gates with exit codes, checks residue, replays an operator-named flow, confirms domain-matched proof exists, and blocks commit on failure. |
| 35 | [web-platform-baseline](web-platform-baseline/SKILL.md) | Cross-project web platform rules for the code behind a UI (input and forms, focus and touch, motion and loading, theme, build-time performance), distilled from Chrome's Modern Web Guidance and Vercel's Web Interface Guidelines; retrofit and refresh sections. Rendered checks stay with `design-qa`, WCAG with `a11y-audit`, measured speed with `web-perf-audit`. |
| 36 | [brainstorming](brainstorming/SKILL.md) | Premise challenge and spec-pack author for new projects/features: forcing questions, product/business/engineering/UX/security/ops lenses, cited prior-art research with counter-evidence, 2–3 compared approaches, and dev-ready brief/PRD/architecture/ADRs/roadmap. |
| 37 | [product-demo-video](product-demo-video/SKILL.md) | Beat-locked product walkthrough and launch videos (FFmpeg or Remotion): voiceover-first beat maps, camera/highlight grammar, midpoint-frame QC before final MP4 render. |
| 38 | [ai-film-production](ai-film-production/SKILL.md) | Multi-stage AI film episode playbook (stages 0–10): Flow/Veo takes, scene-logic still gates, ElevenLabs voice & lip-sync lay-back, 0-credit fixes, gapless full-cut QC, localization, thumbnail and YouTube pack. |
| 39 | [agentic-sdlc-audit](agentic-sdlc-audit/SKILL.md) | On-demand repository SDLC audit (`audit-only` default, `audit + plan`, or explicitly authorized improvements): viral anti-patterns, runtime self-verification gaps, selective property/formal targets, agent rule ablation, and a bounded feedback/meta-loop. Never triggers on routine feature work. |
