---
name: agent-orchestration
description: >-
  Use when work splits into independent workstreams: delegation, parallel audits, agent
  handoffs, unattended runs, a status ping on a running job ("are you still working?",
  "có đang chạy không"), or "chia việc", "fan-out", "chạy song song", "giao worker",
  "delegate this", "run autonomously", "giao việc", "chạy xong báo". Coordinates agents
  with scoped ownership, model routing, resumable state and evidence-based integration;
  the active harness's lead owns final quality.
---

# Agent orchestration

One lead owns the outcome and final quality; workers hold scoped tasks and never
final acceptance. Routing is harness-conditional — the lead slot belongs to the
active parent session, with no cross-harness substitution. Read the
[canonical model policy](sections/routing.md) before staffing anything.

## Start with the task

1. Classify the requested result: answer, diagnosis, review, or verified change.
   Preserve its scope and existing authorization.
2. Define observable acceptance and partition along independent outcomes.
   Use a fleet when independent work can proceed without shared-file or resource
   conflicts. Small, sequential work stays with the lead; orchestration does not
   require spawning workers for every development edit.
3. Read the relevant project instructions and inspect the active tool schema.
   Respect actual model availability, permissions, budget, and the harness's
   configured concurrency and depth limits.
   Tier each node by work nature ([routing](sections/routing.md#work-nature--tier));
   use supported model and effort controls, brief the budget, and verify the worker model.
4. For a single wave, record a short ledger; for longer runs also keep a plan in
   the repo's declared ignored working directory. Record model, owned files,
   acceptance, status, evidence, and the lead's verdict.
5. Launch independent workers without waiting for earlier independent workers
   to finish; parallelize according to the harness's actual execution semantics.

Within delegated scope, run the commands (gates through a runner) instead of handing them to the operator;
ask only for missing scope, preference or authority. Stop for actions outside the delegated
scope, irreversible production data changes the order does not cover, or credentials you
lack ([operating contract](sections/operating-contract.md)).

Do useful lead work while workers run. The lead verifies worker results before acceptance.

## Read the relevant reference before its step

| Situation | Reference |
| --- | --- |
| Delegated-run scope and authority | [Operating contract](sections/operating-contract.md) |
| Partitioning dependencies and ownership | [DAG](sections/dag.md) |
| Choosing models and effort, availability fallback | [Routing](sections/routing.md) |
| Preparing a self-contained worker task | [Brief](sections/brief.md) |
| Investigation, build, patch, refactor, migrate, verify | [Worker modes](sections/worker-modes.md) |
| Evaluating claims and repairing defects | [Quality gate](sections/quality-gate.md) |
| Reviewing and verifying the combined result | [Integration](sections/integrate.md) |
| Job status | [Verification](sections/fleet-verification.md) |
| Resume, worker failure, progress updates | [Tracking](sections/tracking.md) |
| Token cost, paid third-party jobs | [Cost](sections/cost.md) |
| Harness limits, lanes, resume primitives | [Fan-out patterns](FANOUT-PATTERNS.md) |
| Brief, ledger and report examples | [Templates](TEMPLATES.md) |

## Multi-reviewer handoff

For versioned deliverables, give required reviewers the same immutable inputs and distinct responsibilities. Record the requested and observed model, effort, input revision, coverage, verdict and evidence path. A launched process is not a completed review. Report unavailable reviewers explicitly. Keep a single operator for any shared interactive session and reconcile pending jobs before retrying. Consolidate findings before another build. Reopen decisions touched by a change and rerun release checks against the exact final artifact.

## Keep delegation bounded

Each worker gets the outcome, context it cannot infer, owned paths, acceptance
checks, allowed side effects, and return shape. One writer per path, recorded in the
ownership manifest; reserved ids claimed in the ledger; commits through own paths only
([DAG](sections/dag.md)). Workers cannot expand authority or spawn further fleets. Use
supported harness controls; ownership is a coordination contract unless a path boundary
enforces it (`FANOUT-PATTERNS.md`, lane enforcement). Worker detail goes to results files;
the lead reads ≤ 5-line digests and keeps its own context under 120k
([tracking](sections/tracking.md)).

After two failures on one acceptance check, the lead diagnoses the task or takes
it back. Keep evidence that distinguishes verified, failed, and unavailable
checks. The lead reviews the combined diff, confirms material behavior from
runner evidence on the final tree, and reports the coherent result with remaining limitations.

Read supporting skills only when the task needs them (`autonomous-loops` for recurring
execution, domain audits for their risks); never load a whole suite or depend on a skill
absent from the environment.
