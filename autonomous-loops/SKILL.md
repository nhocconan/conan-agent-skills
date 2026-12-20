---
name: autonomous-loops
description: >-
  Use when designing a recurring or self-iterating job — "every night", nightly
  reconciliation, docs-drift, CI-failure and post-deploy checks, "keep this PR green",
  "iterate until the tests pass", "treo lịch", "chạy mỗi đêm", "loop", "cron",
  "schedule", "routine", "automation", "babysit", "ralph", "keep going until", "đừng để
  tao phải gõ nữa" — or which job to automate first. Builds trigger, frozen prompt, hard
  gate, stop condition, brakes, escalation; Claude Code's `/loop` and `/schedule` only
  run one.
---

# Autonomous loops

A recurring loop needs four parts to run reliably:

| Part | What it is | Missing it looks like |
| --- | --- | --- |
| **Trigger** | your hand, a session event, a repo event, a clock | "I'll remember to run it" |
| **Prompt file** | the task, frozen in the repo, diffable, reviewed like code | a prompt that drifts a little each time |
| **Gate** | a command whose exit code decides pass/fail; the loop's green is *not* success | "the run finished" |
| **Stop condition** | max iterations, wall-clock, token budget, no-progress detector | unbounded spend and repeated work |

**Green ≠ done.** A scheduled run's "success" means the run completed; only the gate
says the task succeeded. Every loop reports the gate's verdict, never the run's status.

## The ladder — five rungs, each with a stricter gate

| Rung | Trigger | Write access | What earns the next rung |
| --- | --- | --- | --- |
| 1 · Skill | a human invokes it; `/goal` keeps one session going until an evaluator model confirms the end state | as the session allows | representative runs reviewed; gate catches forced failure |
| 2 · Hook | a supported blocking session event; verify the active harness's events and rejection semantics ([harness mechanics](sections/harness-mechanics.md)). Notification-only hooks cannot enforce a gate | none of its own | the hook has never blocked something it should have allowed |
| 3 · Headless CI | repo event (push, PR) or CI cron; local artifacts only | **none; posting comments needs write authority** | the gate caught a forced failure, a reviewer read the outputs, and they are cheap to check |
| 4 · Scheduled | a clock outside the repo (cloud scheduled tasks, Desktop scheduled tasks, automations, Claude Code `/loop`, agy `schedule` / `/schedule`, cron on the box) | still read-only | brakes proven under a forced failure |
| 5 · Agentic workflow | lives in the repo as code; agent runs read-only, a separate narrowly-scoped job holds the token | **proposes PRs by default; bounded authorized writes** | — |

**Escalation law:** hand → read-only CI → scheduled with brakes → write. Write access is
the *last* rung. Default to proposals for review; merging or deploying requires explicit
authority for this recurring job and its required gates. Existing authority persists;
this ladder does not require reapproval of authorized work.

## Which job first — the common first candidates

Nightly issue triage · docs-vs-code drift · CI-failure summary · daily/weekly status
report · post-deploy checks. What they share: **read-only or nearly, an output a human
can verify in two minutes, and it can run at night.** Pick the candidate whose gate is
already the strongest thing in the repo (a reconciliation script, an RLS assertion, a
verify command) — the loop inherits its trustworthiness from the gate, not from the prompt.

Start new jobs with a read-only pilot and isolated failure checks; a fixed run count
does not prove readiness. Automate deterministic checks in code before agent turns.

## Brakes — the minimum set, no exceptions for "it's read-only"

- **Iteration cap** — a hard number, in the loop's own config, not in the prompt.
- **No-progress detection** — fingerprint each round's output; repeated identical failures in an improvement loop
  trigger diagnosis. Unchanged external state is normal in monitoring; continue to its
  authorized terminal condition or budget.
- **Budget** — tokens or wall-clock, whichever the harness can enforce; the loop reads
  it and stops early rather than being killed mid-write.
- **Overlap lock** — acquire an atomic lock for the shared tree or external resource
  before a write. A check-then-create PID file races. Independent read-only runs may
  overlap; write retries need an input/revision key and reconciliation of partial effects.
- **Machine limits** — a loop competes with the humans' dev server for the same RAM and
  the same DB; schedule it when they are off (see the project map).
- **A kill switch** the operator can hit without reading the code: a file, a flag, a
  cron line to comment out. Claude Code's scheduler has an env switch and agy cancels
  active schedules via `manage_task` (see [harness mechanics](sections/harness-mechanics.md)).

## The completion promise — for "keep going until" loops

In Claude Code (and agy) use `/goal <one measurable end state + the check that proves
it + a turn/time clause>`; an evaluator model, not the worker, decides. Where no `/goal`
exists, a self-emitted completion phrase is a fallback: emit it only when the statement
is completely true; never to escape a loop you are stuck in — say you are stuck, name
the blocker, and let the iteration cap end it. A false promise is worse than a timeout:
it reports success that did not happen.

## Section index — Read each section when its situation applies

| When | Read this section |
|------|-------------------|
| you are wiring the loop into a harness: discovering its current scheduling, hook and headless interfaces, setting limits, overlap lock and kill switch | `sections/harness-mechanics.md` |
| you are writing the loop's spec file (trigger / prompt / gate / stop / brakes / owner) | `sections/loop-spec.md` |

## Related

`agent-orchestration` — the loop may itself fan out; the fleet rules still apply.
`senior-operator/projects/<slug>.md` (or the repository's canonical `AGENTS.md` when no private map exists) — the repo's real gates and its machine limits.
`shipping-changes` — what a loop's PR must still pass; nothing lands without the operator.
