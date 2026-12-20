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
final acceptance. Routing is harness-conditional — read the
[canonical model policy](sections/routing.md) before staffing anything.

## Start with the task

1. Classify the requested result (answer, diagnosis, review, or verified change) and
   preserve its scope and authorization.
2. Define observable acceptance and partition along independent outcomes without
   shared-file or resource conflicts. Keep small or sequential work with the lead.
3. Read project instructions and inspect the active tool schema (availability,
   permissions, budget, concurrency/depth limits). Tier each node by work nature
   ([routing](sections/routing.md#work-nature--tier)), brief its budget, and verify
   the observed worker model.
4. Keep a short ledger (and a plan in the repo's ignored working directory for longer
   runs): model, owned files, acceptance, status, evidence, and lead verdict.
5. Launch independent workers concurrently using the harness's execution semantics.

Within delegated scope, run the commands (gates through a runner) instead of handing them
to the operator; stop only for missing scope, credentials, or uncovered irreversible
production writes ([operating contract](sections/operating-contract.md)). Do useful lead
work while workers run, and verify worker results before acceptance.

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

## Keep delegation bounded

Each worker gets outcome, context, owned paths, acceptance checks, allowed side effects,
and return shape — one writer per path, commits through owned paths only ([DAG](sections/dag.md)).
Workers cannot expand authority or spawn nested fleets; ownership is a coordination contract
unless enforced by a lane boundary (`FANOUT-PATTERNS.md`). Keep worker detail in results
files so the lead reads ≤ 5-line digests and stays under 120k context ([tracking](sections/tracking.md)).

For multi-reviewer handoffs on versioned deliverables, follow the immutable-input protocol
in [quality gate](sections/quality-gate.md#multi-reviewer-handoff). After two failures on
one acceptance check, the lead diagnoses or takes the task back. Review the combined diff,
verify material behavior on the final tree, and report verified, failed, and unavailable
checks honestly. Load supporting skills (`autonomous-loops`, domain audits) only when needed.
