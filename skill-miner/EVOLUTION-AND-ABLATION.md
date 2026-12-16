# Skill evolution and controlled ablation

## Contents

[Three evaluation layers](#three-evaluation-layers) · [Evidence-based lifecycle actions](#evidence-based-lifecycle-actions) · [Evolution guardrails](#evolution-guardrails) · [Controlled ablation protocol](#controlled-ablation-protocol) · [Authoring and publishing rules](#authoring-and-publishing-rules) · [Using ablation_eval.py](#using-ablation_evalpy)

## Three evaluation layers

Never conflate these three layers when evaluating a skill or rule change:

| Layer | Question it answers | Primary tool | What it does NOT prove |
| --- | --- | --- | --- |
| 1. Discovery | Is the skill valid, installed in the active load-out, visible in the catalog and within context budget? | `validate_skills.py`, `context_budget.py`, harness catalog check | That the model picks it or executes it well |
| 2. Trigger accuracy | Does the skill load on realistic positive prompts and stay silent on near-miss negatives? | `trigger_eval.py` (recall ≥ 85%, clean negatives) | That the skill improves actual coding outcomes |
| 3. Task performance | Does the skill or rule improve real outcomes on representative tasks without regressions or net cost blow-up? | Controlled paired ablation (`ablation_eval.py`) | Generalization beyond the tested tasks/harnesses |

## Evidence-based lifecycle actions

Mining and periodic reviews should evaluate five actions, not only adding new skills:

1. **Add missing knowledge (`add`):** fill a demonstrated procedural gap. Prefer adding a
   section to an existing skill over creating a new skill. Shared skills still require
   independent-project evidence (≥ 2 projects).
2. **Consolidate duplicates (`consolidate`):** merge overlapping checklists or competing
   descriptions into one canonical owner and leave a thin cross-reference elsewhere so
   skills stop competing for trigger attention.
3. **Simplify expensive instructions (`simplify`):** trim restatements of defaults, push
   conditional detail out of eager `SKILL.md` into on-demand references, and verify byte
   reductions with `context_budget.py --report`.
4. **Retire obsolete rules (`retire`):** delete dead-path, superseded or zero-effect rules
   and skills once multi-task evidence confirms removal causes no regressions.
5. **Promote to project-local enforcement (`promote-local`):** when recurring guidance
   belongs to one repository's stack or conventions, move it up the hierarchy into that
   repo's APIs/types, linter, test suite or CI (`bug-class-audits`), and remove the
   redundant prose rule.

## Evolution guardrails

- **Never delete a useful rule from a single experiment.** Retirement requires paired
  evidence across at least 2 distinct representative tasks and ≥ 3 paired runs with zero
  regression increase and no correctness drop.
- **Never claim improvement without measurements.** Report exact before/after metrics
  (or state explicitly what remains unmeasured). Never fabricate benchmark numbers or
  equate prompt bytes with billed tokens.
- **Never auto-modify shared skills from one project's history.** Local recurrence belongs
  in that project's canonical `AGENTS.md` or local CI; modifying shared skills requires
  either evidence across ≥ 2 independent projects or explicit operator authorization.

## Controlled ablation protocol

Use a controlled paired design before retiring a high-cost rule or claiming a skill rewrite
improves task performance:

1. **Freeze the test harness:** same repository commit, model, harness, fixture and task
   prompts across both arms.
2. **Vary one factor:** `baseline` (current rule/skill active) vs `treatment` (rule
   removed, simplified, consolidated or upgraded).
3. **Choose representative tasks:** at least 2–3 distinct tasks covering the rule's core
   failure mode, an edge/regression case and a near-miss task where the rule should stay
   out of the way. Run multiple repetitions when stochasticity matters.
4. **Score five metrics per paired run:**
   - `passed` — correctness verified against an independent domain oracle (bool).
   - `regressions` — count of newly broken invariants or tests (int).
   - `context_tokens` (or `context_bytes`) — measured context loaded (never guessed).
   - `elapsed_seconds` — wall-clock execution time.
   - `human_interventions` — operator corrections or follow-up prompts required.
5. **Decide from evidence:** score the paired JSON with `ablation_eval.py` and keep the
   raw run record in the repo's ignored working directory (`.agents/`).

## Authoring and publishing rules

- **Descriptions route tasks:** state the capability and discriminating triggers (including
  Vietnamese phrases where useful); front-load routing-critical words because harness caps
  truncate the tail; one trigger phrase per distinct branch; keep feature inventories in the
  body.
- **Keep only decision-changing guidance:** use tested scripts for deterministic work, prose
  for judgment, and supporting references for conditional detail. Evaluate any new procedure
  on a representative failure and a legitimate counterexample, and evaluate description
  changes with `trigger_eval.py` (never infer task quality from a clean validator).
- **Public hygiene:** keep incident references in ignored private evidence (`PROPOSALS.md`
  for accepted and rejected proposals); public skills use synthetic examples. Date changing
  vendor claims against official sources and replace stale guidance instead of stacking it.
- **Registration:** add a row to `README.md`, add the skill to the intended load-out profile
  (`ref-skills/loadouts/`), update `context-budget.json`, and install global symlinks only
  when explicitly requested (creating a skill does not authorize global installation).

## Using ablation_eval.py

Read-only static evolution scan over a skills repository (finds large eager files, tight
descriptions, overlapping trigger phrases and missing trigger-eval coverage; modifies
nothing):

```bash
python3 skill-miner/ablation_eval.py audit-repo --root .
```

Score a recorded paired ablation experiment and enforce the evolution guardrails:

```bash
python3 skill-miner/ablation_eval.py score .agents/ablation-run.json
```

Exit code `0` means `recommend`; exit code `2` means blocked by a guardrail
(`reject_regression`, `insufficient_evidence`, `keep_project_local`, or
`unmeasured_task_layer`).
