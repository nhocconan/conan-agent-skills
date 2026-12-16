# Domain-matched verification evidence

## Contents

[Specify evidence before editing](#specify-evidence-before-editing) · [Domain evidence matrix](#domain-evidence-matrix) · [Project-local verification tooling](#project-local-verification-tooling) · [Selective property-based and formal verification](#selective-property-based-and-formal-verification)

## Specify evidence before editing

Before changing code, state the exact observable evidence that will prove the change works
(and what stays unproven). Choosing proof after the edit invites confirmation bias and
substitutes green unit tests for real behavior checks.

Keep verification proportionate: match the proof's cost to the defect's blast radius and
silence. Never impose heavy E2E runs, custom harnesses or formal checks on routine edits
where narrow checks already catch the failure mode.

## Domain evidence matrix

| Domain | Convincing proof | Not sufficient alone |
| --- | --- | --- |
| UI / frontend | Real browser flow on the rendered app, interaction check, state persistence check, screenshots or aria snapshot (`frontend-design`, `design-qa`, `web-qa`) | Typecheck, unit test, HTTP 200, or a screenshot that ignores persistence |
| Analytics / metrics | Deterministic fixtures + reconciliation against an independently established expected result or source query (`metric-integrity`) | Re-reading SQL/code or asserting values computed by the subject |
| APIs / contracts | Contract/schema tests + actual request/response evidence covering status, payload, error shapes and auth/scope boundaries | Mocked handler tests or typechecks alone |
| Stateful workflows | Invariant checks across retries, duplicate delivery, reordering, idempotency keys and partial failures; property-based tests when transitions branch widely | A single happy-path unit test |
| Distributed services | Observable runtime behavior (logs, metrics, traces, queue/consumer state) plus defined post-release health signals and rollback criteria | Local mocks or static checks |
| Routine CRUD / pure logic | Narrow unit/integration test naming the wrong result it catches + repo lint/typecheck | Full browser suite or formal specification |

## Project-local verification tooling

When a high-churn subsystem is hard for an unfamiliar agent to launch, reach or observe
repeatedly, consider creating a small reusable project-local verification CLI or harness
paired with a concise feature/entry-point map.

- **Scope boundary:** keep project-specific drivers, credentials lookup, route maps and
  fixtures inside that repository — never in global skills.
- **Justify creation:** build a reusable tool only when recurring verification pain pays
  for its upkeep, never for a one-off fix.
- **Cold-start proof (mandatory):** run the new tool from a clean state/fresh session to
  confirm it actually reaches and exercises the changed behavior rather than an adjacent
  path or cached output.
- **Known-failure sensitivity (mandatory):** demonstrate that the tool detects a real
  defect (seeded bug, broken invariant or failing fixture) with a non-zero exit or clear
  FAIL signal, then restore and confirm PASS. A harness that only ever reports PASS
  proves nothing.

## Selective property-based and formal verification

Apply property-based testing and formal methods only when state complexity and silent
failure risk outweigh setup and maintenance cost.

- **Good candidates:** state machines, sync/reconciliation loops, billing/ledger math,
  auth/tenancy transitions, retry/idempotency/ordering protocols, parsers/compilers and
  intricate core algorithms where edge cases slip past example-based tests.
- **Skip:** simple CRUD endpoints, thin glue code, formatting helpers and ordinary UI
  surfaces where types, linters, narrow unit tests and browser checks are cheaper.
- **Layered progression (pick the lightest layer that proves the invariant):**
  1. **Property-based testing** (`fast-check`, `Hypothesis`, `proptest`) over generated
     inputs or action sequences to enforce invariants (conservation, idempotency,
     round-trip, monotonicity, permission isolation).
  2. **Executable models and statecharts** (`TLA+`, `Alloy`, `P`, or a user-perspective
     visual statechart reviewed alongside runtime traces) for async, concurrent or
     multi-actor workflows.
  3. **Targeted formal proof / bounded model checking** (`Kani`, `Verus`, `CBMC`, `Dafny`,
     `Lean`) reserved for high-consequence core algorithms or safety-critical kernels.
