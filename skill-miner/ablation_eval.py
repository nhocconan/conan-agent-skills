#!/usr/bin/env python3
"""Evidence-based skill evolution audit and controlled ablation scorer.

Two stdlib-only subcommands (strictly read-only on repository files):

  audit-repo  Inspect a skills repository for evidence-based evolution candidates:
              expensive eager/always-on skills (simplify), overlapping descriptions
              (consolidate), and skills missing from trigger-set.synthetic.json.

  score       Validate and score a controlled paired ablation experiment JSON
              (baseline vs treatment) across correctness, regressions, context
              usage, elapsed time and human interventions. Mechanically enforces:
                - separation of discovery, trigger and task-performance layers;
                - no retirement of rules from a single task or single run;
                - no improvement claims without paired measurements;
                - no automatic shared-skill edits from one project's history.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SKILL_DIR))

import context_budget as cb  # noqa: E402
import validate_skills as vs  # noqa: E402

VALID_ACTIONS = {"add", "consolidate", "simplify", "retire", "promote-local"}
VALID_SCOPES = {"shared-skill", "project-local"}
STOPWORDS = {
    "use", "when", "the", "and", "for", "with", "that", "this", "from", "into",
    "not", "are", "all", "any", "one", "your", "more", "than", "only", "also",
    "before", "after", "over", "each", "every", "never", "must", "does", "what",
    "how", "its", "their", "them", "they", "you", "can", "will", "should", "may",
    "code", "file", "files", "user", "users", "work", "task", "tasks", "run",
}

MIN_RETIRE_TASKS = 2
MIN_RETIRE_RUNS = 3
MIN_SHARED_PROJECTS = 2


def _description_tokens(desc: str) -> set[str]:
    words = re.findall(r"[a-z0-9][a-z0-9-]{2,}", desc.lower())
    return {w for w in words if w not in STOPWORDS}


def audit_repo(
    root: Path,
    eager_threshold: int = 7500,
    always_on_threshold: int = 490,
    overlap_threshold: float = 0.28,
) -> dict:
    """Return read-only static evolution candidates for a skills repository."""
    root = root.resolve()
    skill_dirs = sorted(
        p for p in root.iterdir()
        if p.is_dir() and not p.name.startswith(".") and (p / "SKILL.md").is_file()
    )

    skills_meta = []
    tokens_by_skill: dict[str, set[str]] = {}
    for d in skill_dirs:
        measured = cb.measure(d)
        if measured is None:
            continue
        text = (d / "SKILL.md").read_text(encoding="utf-8", errors="replace")
        fields, _, _ = vs.parse_frontmatter(text)
        raw_desc = fields.get("description", "")
        desc = " ".join(raw_desc.split()) if isinstance(raw_desc, str) else ""
        tokens_by_skill[d.name] = _description_tokens(desc)
        skills_meta.append({"name": d.name, **measured})

    simplify_candidates = [
        {
            "skill": s["name"],
            "action": "simplify",
            "eager_bytes": s["eager"],
            "always_on_bytes": s["always_on"],
            "on_demand_bytes": s["on_demand"],
            "reasons": [
                *(
                    [f"eager {s['eager']} B > {eager_threshold} B"]
                    if s["eager"] > eager_threshold else []
                ),
                *(
                    [f"always_on {s['always_on']} B > {always_on_threshold} B"]
                    if s["always_on"] > always_on_threshold else []
                ),
            ],
        }
        for s in skills_meta
        if s["eager"] > eager_threshold or s["always_on"] > always_on_threshold
    ]
    simplify_candidates.sort(key=lambda r: (-r["eager_bytes"], r["skill"]))

    consolidate_candidates = []
    names = sorted(tokens_by_skill)
    for i, left in enumerate(names):
        a = tokens_by_skill[left]
        if not a:
            continue
        for right in names[i + 1:]:
            b = tokens_by_skill[right]
            if not b:
                continue
            shared = sorted(a & b)
            union = a | b
            jaccard = len(shared) / len(union) if union else 0.0
            if jaccard >= overlap_threshold and len(shared) >= 4:
                consolidate_candidates.append({
                    "skills": [left, right],
                    "action": "consolidate",
                    "jaccard": round(jaccard, 3),
                    "shared_terms": shared[:10],
                })
    consolidate_candidates.sort(key=lambda r: (-r["jaccard"], r["skills"]))

    trigger_set = root / "skill-miner" / "trigger-set.synthetic.json"
    covered_in_triggers: set[str] = set()
    if trigger_set.is_file():
        data = json.loads(trigger_set.read_text(encoding="utf-8"))
        for case in data.get("cases", []):
            for exp in case.get("expect", []):
                covered_in_triggers.add(exp)
    missing_trigger_coverage = sorted(
        s["name"] for s in skills_meta if s["name"] not in covered_in_triggers
    ) if trigger_set.is_file() else []

    totals = {
        "skills": len(skills_meta),
        "always_on_bytes": sum(s["always_on"] for s in skills_meta),
        "eager_bytes": sum(s["eager"] for s in skills_meta),
        "on_demand_bytes": sum(s["on_demand"] for s in skills_meta),
    }
    return {
        "root": str(root),
        "totals": totals,
        "simplify_candidates": simplify_candidates,
        "consolidate_candidates": consolidate_candidates,
        "missing_trigger_coverage": missing_trigger_coverage,
    }


def _require_arm(arm: object, label: str) -> dict:
    if not isinstance(arm, dict):
        raise ValueError(f"{label} arm must be an object")
    passed = arm.get("passed")
    regressions = arm.get("regressions")
    elapsed = arm.get("elapsed_seconds")
    interventions = arm.get("human_interventions")
    context = arm.get("context_tokens", arm.get("context_bytes"))
    if not isinstance(passed, bool):
        raise ValueError(f"{label}.passed must be a boolean")
    if isinstance(regressions, bool) or not isinstance(regressions, int) or regressions < 0:
        raise ValueError(f"{label}.regressions must be a non-negative integer")
    if isinstance(elapsed, bool) or not isinstance(elapsed, (int, float)) or elapsed < 0:
        raise ValueError(f"{label}.elapsed_seconds must be a non-negative number")
    if isinstance(interventions, bool) or not isinstance(interventions, int) or interventions < 0:
        raise ValueError(f"{label}.human_interventions must be a non-negative integer")
    if isinstance(context, bool) or not isinstance(context, (int, float)) or context < 0:
        raise ValueError(f"{label} must record non-negative context_tokens or context_bytes")
    return {
        "passed": passed,
        "regressions": regressions,
        "context": float(context),
        "context_unit": "tokens" if "context_tokens" in arm else "bytes",
        "elapsed_seconds": float(elapsed),
        "human_interventions": interventions,
    }


def score_ablation(experiment: dict) -> dict:
    """Validate and score a controlled paired ablation experiment."""
    if not isinstance(experiment, dict):
        raise ValueError("experiment payload must be a JSON object")

    action = experiment.get("action")
    if action not in VALID_ACTIONS:
        raise ValueError(f"action must be one of {sorted(VALID_ACTIONS)}")
    scope = experiment.get("scope")
    if scope not in VALID_SCOPES:
        raise ValueError(f"scope must be one of {sorted(VALID_SCOPES)}")

    target = str(experiment.get("target") or "").strip()
    if not target:
        raise ValueError("target skill or rule identifier is required")

    layers = experiment.get("layers") or {}
    if not isinstance(layers, dict):
        raise ValueError("layers must be an object")
    discovery_ok = bool(layers.get("discovery_verified"))
    trigger_ok = bool(layers.get("trigger_verified"))

    projects = experiment.get("independent_projects") or []
    if not isinstance(projects, list) or not all(isinstance(p, str) and p.strip() for p in projects):
        raise ValueError("independent_projects must be a list of non-empty project identifiers")
    unique_projects = sorted({p.strip() for p in projects})
    explicit_auth = bool(experiment.get("explicit_authorization"))
    history_derived = bool(experiment.get("history_derived", True))

    raw_runs = experiment.get("runs")
    if not isinstance(raw_runs, list) or not raw_runs:
        return {
            "target": target,
            "action": action,
            "scope": scope,
            "verdict": "unmeasured_task_layer",
            "reasons": ["no paired task runs recorded; cannot claim task-level improvement"],
            "layers": {
                "discovery_verified": discovery_ok,
                "trigger_verified": trigger_ok,
                "task_performance_verified": False,
            },
            "metrics": None,
        }

    parsed_runs = []
    units = set()
    for idx, row in enumerate(raw_runs):
        if not isinstance(row, dict):
            raise ValueError(f"runs[{idx}] must be an object")
        task_id = str(row.get("task_id") or "").strip()
        if not task_id:
            raise ValueError(f"runs[{idx}].task_id is required")
        base = _require_arm(row.get("baseline"), f"runs[{idx}].baseline")
        treat = _require_arm(row.get("treatment"), f"runs[{idx}].treatment")
        if base["context_unit"] != treat["context_unit"]:
            raise ValueError(f"runs[{idx}] mixes context_tokens and context_bytes across arms")
        units.add(base["context_unit"])
        parsed_runs.append({"task_id": task_id, "baseline": base, "treatment": treat})

    if len(units) > 1:
        raise ValueError("all runs must use the same context unit (context_tokens or context_bytes)")
    context_unit = next(iter(units))

    n = len(parsed_runs)
    distinct_tasks = len({r["task_id"] for r in parsed_runs})
    base_pass = sum(r["baseline"]["passed"] for r in parsed_runs)
    treat_pass = sum(r["treatment"]["passed"] for r in parsed_runs)
    base_reg = sum(r["baseline"]["regressions"] for r in parsed_runs)
    treat_reg = sum(r["treatment"]["regressions"] for r in parsed_runs)
    base_ctx = sum(r["baseline"]["context"] for r in parsed_runs) / n
    treat_ctx = sum(r["treatment"]["context"] for r in parsed_runs) / n
    base_sec = sum(r["baseline"]["elapsed_seconds"] for r in parsed_runs) / n
    treat_sec = sum(r["treatment"]["elapsed_seconds"] for r in parsed_runs) / n
    base_int = sum(r["baseline"]["human_interventions"] for r in parsed_runs)
    treat_int = sum(r["treatment"]["human_interventions"] for r in parsed_runs)

    metrics = {
        "distinct_tasks": distinct_tasks,
        "paired_runs": n,
        "context_unit": context_unit,
        "correctness": {
            "baseline_passed": base_pass,
            "treatment_passed": treat_pass,
            "delta_rate": round((treat_pass - base_pass) / n, 4),
        },
        "regressions": {
            "baseline_total": base_reg,
            "treatment_total": treat_reg,
            "delta": treat_reg - base_reg,
        },
        "context_mean": {
            "baseline": round(base_ctx, 2),
            "treatment": round(treat_ctx, 2),
            "delta": round(treat_ctx - base_ctx, 2),
        },
        "elapsed_seconds_mean": {
            "baseline": round(base_sec, 3),
            "treatment": round(treat_sec, 3),
            "delta": round(treat_sec - base_sec, 3),
        },
        "human_interventions": {
            "baseline_total": base_int,
            "treatment_total": treat_int,
            "delta": treat_int - base_int,
        },
    }

    reasons: list[str] = []
    verdict = "recommend"

    if scope == "shared-skill" and history_derived and not explicit_auth and len(unique_projects) < MIN_SHARED_PROJECTS:
        verdict = "keep_project_local"
        reasons.append(
            f"history-derived shared-skill change has only {len(unique_projects)} independent project(s) "
            f"(need >= {MIN_SHARED_PROJECTS} or explicit_authorization)"
        )

    if treat_reg > base_reg or treat_pass < base_pass:
        verdict = "reject_regression"
        if treat_pass < base_pass:
            reasons.append(f"correctness dropped ({base_pass}/{n} -> {treat_pass}/{n})")
        if treat_reg > base_reg:
            reasons.append(f"regressions increased ({base_reg} -> {treat_reg})")

    if action == "retire" and (distinct_tasks < MIN_RETIRE_TASKS or n < MIN_RETIRE_RUNS):
        if verdict == "recommend":
            verdict = "insufficient_evidence"
        reasons.append(
            f"cannot retire a rule from {distinct_tasks} task(s) / {n} run(s) "
            f"(need >= {MIN_RETIRE_TASKS} distinct tasks and >= {MIN_RETIRE_RUNS} paired runs)"
        )

    improved_any = (
        treat_pass > base_pass
        or treat_reg < base_reg
        or treat_ctx < base_ctx
        or treat_sec < base_sec
        or treat_int < base_int
    )
    if verdict == "recommend" and not improved_any:
        verdict = "insufficient_evidence"
        reasons.append("no measured improvement on correctness, regressions, context, time or interventions")

    if verdict == "recommend":
        reasons.append("paired ablation shows non-regressing measured improvement within guardrails")

    return {
        "target": target,
        "action": action,
        "scope": scope,
        "verdict": verdict,
        "reasons": reasons,
        "independent_projects": unique_projects,
        "layers": {
            "discovery_verified": discovery_ok,
            "trigger_verified": trigger_ok,
            "task_performance_verified": True,
        },
        "metrics": metrics,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_audit = sub.add_parser("audit-repo", help="read-only evolution scan over a skills repository")
    p_audit.add_argument("--root", default=str(SKILL_DIR.parent))
    p_audit.add_argument("--eager-threshold", type=int, default=7500)
    p_audit.add_argument("--always-on-threshold", type=int, default=490)
    p_audit.add_argument("--overlap-threshold", type=float, default=0.28)

    p_score = sub.add_parser("score", help="score a paired ablation JSON and enforce guardrails")
    p_score.add_argument("experiment", type=Path)

    args = ap.parse_args(argv)
    if args.cmd == "audit-repo":
        report = audit_repo(
            Path(args.root),
            eager_threshold=args.eager_threshold,
            always_on_threshold=args.always_on_threshold,
            overlap_threshold=args.overlap_threshold,
        )
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0

    try:
        payload = json.loads(args.experiment.read_text(encoding="utf-8"))
        result = score_ablation(payload)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["verdict"] == "recommend" else 2


if __name__ == "__main__":
    raise SystemExit(main())
