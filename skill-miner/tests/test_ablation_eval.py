"""Regression tests for skill-miner/ablation_eval.py evolution guardrails."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL_DIR))

import ablation_eval as ae  # noqa: E402


def _run(task_id: str, *, b_pass=True, t_pass=True, b_reg=0, t_reg=0,
         b_ctx=4000, t_ctx=3000, b_sec=20.0, t_sec=18.0, b_int=1, t_int=0) -> dict:
    return {
        "task_id": task_id,
        "baseline": {
            "passed": b_pass,
            "regressions": b_reg,
            "context_tokens": b_ctx,
            "elapsed_seconds": b_sec,
            "human_interventions": b_int,
        },
        "treatment": {
            "passed": t_pass,
            "regressions": t_reg,
            "context_tokens": t_ctx,
            "elapsed_seconds": t_sec,
            "human_interventions": t_int,
        },
    }


class AblationGuardrailTests(unittest.TestCase):
    def test_refuses_retire_from_single_experiment(self) -> None:
        exp = {
            "target": "sample-rule",
            "action": "retire",
            "scope": "project-local",
            "independent_projects": ["proj-a"],
            "layers": {"discovery_verified": True, "trigger_verified": True},
            "runs": [_run("t1")],
        }
        res = ae.score_ablation(exp)
        self.assertEqual(res["verdict"], "insufficient_evidence")
        self.assertIn("cannot retire", " ".join(res["reasons"]))

    def test_accepts_retire_with_multi_task_non_regressing_savings(self) -> None:
        exp = {
            "target": "obsolete-rule",
            "action": "retire",
            "scope": "project-local",
            "independent_projects": ["proj-a"],
            "layers": {"discovery_verified": True, "trigger_verified": True},
            "runs": [_run("t1"), _run("t1"), _run("t2")],
        }
        res = ae.score_ablation(exp)
        self.assertEqual(res["verdict"], "recommend")
        self.assertEqual(res["metrics"]["context_mean"]["delta"], -1000.0)
        self.assertEqual(res["metrics"]["human_interventions"]["delta"], -3)

    def test_blocks_shared_skill_history_change_from_single_project(self) -> None:
        exp = {
            "target": "bug-class-audits",
            "action": "simplify",
            "scope": "shared-skill",
            "history_derived": True,
            "independent_projects": ["only-one-repo"],
            "layers": {"discovery_verified": True, "trigger_verified": True},
            "runs": [_run("t1"), _run("t2")],
        }
        res = ae.score_ablation(exp)
        self.assertEqual(res["verdict"], "keep_project_local")
        self.assertIn("independent project", " ".join(res["reasons"]))

    def test_allows_shared_skill_change_with_two_projects_or_explicit_auth(self) -> None:
        exp = {
            "target": "bug-class-audits",
            "action": "simplify",
            "scope": "shared-skill",
            "history_derived": True,
            "independent_projects": ["proj-a", "proj-b"],
            "layers": {"discovery_verified": True, "trigger_verified": True},
            "runs": [_run("t1"), _run("t2")],
        }
        self.assertEqual(ae.score_ablation(exp)["verdict"], "recommend")

        exp_auth = {**exp, "independent_projects": ["proj-a"], "explicit_authorization": True}
        self.assertEqual(ae.score_ablation(exp_auth)["verdict"], "recommend")

    def test_rejects_regression_even_when_context_and_time_improve(self) -> None:
        exp = {
            "target": "strict-check",
            "action": "retire",
            "scope": "project-local",
            "independent_projects": ["proj-a"],
            "runs": [
                _run("t1", b_pass=True, t_pass=False, b_reg=0, t_reg=1, b_ctx=8000, t_ctx=1000),
                _run("t2"),
                _run("t3"),
            ],
        }
        res = ae.score_ablation(exp)
        self.assertEqual(res["verdict"], "reject_regression")
        self.assertEqual(res["metrics"]["regressions"]["delta"], 1)

    def test_distinguishes_discovery_and_trigger_from_unmeasured_task_layer(self) -> None:
        exp = {
            "target": "agentic-sdlc-audit",
            "action": "add",
            "scope": "shared-skill",
            "explicit_authorization": True,
            "layers": {"discovery_verified": True, "trigger_verified": True},
            "runs": [],
        }
        res = ae.score_ablation(exp)
        self.assertEqual(res["verdict"], "unmeasured_task_layer")
        self.assertTrue(res["layers"]["discovery_verified"])
        self.assertTrue(res["layers"]["trigger_verified"])
        self.assertFalse(res["layers"]["task_performance_verified"])

    def test_rejects_mixed_context_units_and_flat_non_improvement(self) -> None:
        mixed = {
            "target": "x",
            "action": "simplify",
            "scope": "project-local",
            "runs": [{
                "task_id": "t1",
                "baseline": {"passed": True, "regressions": 0, "context_tokens": 100, "elapsed_seconds": 1, "human_interventions": 0},
                "treatment": {"passed": True, "regressions": 0, "context_bytes": 100, "elapsed_seconds": 1, "human_interventions": 0},
            }],
        }
        with self.assertRaises(ValueError):
            ae.score_ablation(mixed)

        flat = {
            "target": "x",
            "action": "simplify",
            "scope": "project-local",
            "runs": [_run("t1", b_ctx=2000, t_ctx=2000, b_sec=10.0, t_sec=10.0, b_int=0, t_int=0)],
        }
        self.assertEqual(ae.score_ablation(flat)["verdict"], "insufficient_evidence")

    def test_audit_repo_detects_expensive_overlap_and_missing_trigger(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, body_pad, desc in (
                ("alpha-skill", "x" * 8000, "Use when auditing billing ledgers retries idempotency workflows and checkout queues."),
                ("beta-skill", "short", "Use when auditing billing ledgers retries idempotency workflows and payment queues."),
            ):
                d = root / name
                d.mkdir()
                (d / "SKILL.md").write_text(
                    f"---\nname: {name}\ndescription: {desc}\n---\n\n# {name}\n\n{body_pad}\n",
                    encoding="utf-8",
                )
            (root / "skill-miner").mkdir()
            (root / "skill-miner" / "trigger-set.synthetic.json").write_text(
                json.dumps({"cases": [{"id": "s1", "prompt": "p", "expect": ["alpha-skill"]}]}),
                encoding="utf-8",
            )
            rep = ae.audit_repo(root, eager_threshold=5000, overlap_threshold=0.25)
            self.assertEqual([c["skill"] for c in rep["simplify_candidates"]], ["alpha-skill"])
            self.assertEqual(rep["consolidate_candidates"][0]["skills"], ["alpha-skill", "beta-skill"])
            self.assertEqual(rep["missing_trigger_coverage"], ["beta-skill"])


if __name__ == "__main__":
    unittest.main()
