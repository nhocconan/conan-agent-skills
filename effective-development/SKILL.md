---
name: effective-development
description: >-
  Use when adding a test or choosing which checks to run: affected-test selection,
  regression coverage, gate-result reuse, expensive test loops, slow verification,
  setup-time audits, a lean suite ("test suite too slow", "CI chậm", "xoá test thừa").
  Avoids redundant runs; keeps required gates.
---

# Effective development

The unit of verification is a changed behavior and its failure modes, not a test
count: the cheapest checks that detect them, required gates at their declared stage.

## Choose the proof

1. **Read the actual gate policy** (rules, scripts, hooks, CI); required checks are never
   deferred or replaced by selected tests.
2. **Specify domain evidence before editing.** Write one line per changed behavior in
   `.agents/`: input → expected effect → domain-matched check → what stays unproven.
   Domain proof (UI, analytics, APIs, stateful, distributed), cold-start/failure checks for
   project-local harnesses, and selective property/formal criteria live in
   [VERIFICATION-EVIDENCE.md](VERIFICATION-EVIDENCE.md). Prose without executable consumers
   needs no invented runtime test.
3. **Get focused feedback per coherent edit batch.** Run the smallest affected check
   first, then relevant lint/typechecks including dependent packages. Use an existing
   affected-check command without narrowing its selection by hand. Build a selector
   only when recurring work warrants one. Writers run the per-change tier (and every
   cheap static audit the touched paths select) before each commit; the full gate
   confirms, it is never the discovery tool. A request that itself says to run the full suite
   after every change is followed as written.
4. **Widen for indirect impact** using the rules below. Unknown coverage needs broader
   checks, not an optimistic empty set. Runtime journeys/smoke checks follow affected
   behavior and repository policy; they are not mandatory for every commit.
5. **Verify the integrated result.** After writers finish, run required final gates
   and observe the affected user path in the real runtime using the domain proof chosen
   in step 2 ([VERIFICATION-EVIDENCE.md](VERIFICATION-EVIDENCE.md)). Reuse valid optional
   evidence under the rules below.
6. **Stop on evidence.** Finish when acceptance and required gates pass and material
   concerns are resolved or disclosed. Broaden for new failures, missing coverage or
   exhaustive scope, not repeated empty reviews. Report commands, exits/counts and
   omitted checks with reasons; test count alone does not prove the changed contract.

## Widen the affected set

- Include deletions, renames and untracked files; use the integration merge base for
  branch changes. Related/changed runners (vitest related/--changed, jest
  --findRelatedTests, pytest-testmon, Bazel rdeps) find static consumers, not every dependency.
- Search consumers of removed, renamed or re-typed exports (`git diff -U0 | grep '^-export'`
  → grep the name repo-wide); include caller tests and dependent-package typechecks.
- Map route/layout/shared-component paths to relevant journeys in the task ledger or
  an existing map. Repair missing entries in existing maps; unknown paths, dynamic
  consumers, stale maps or unexpectedly empty selection require broader checks.
- Encode contracts/schemas, migrations, auth/session/tenancy, env/config, build/CI,
  prompts, disk fixtures and catalogs → named contract/DB/isolation/eval/audit suites.
  Keep widening rules in an existing selector, not individual memory. When building
  one, test target existence and a representative missed dependency/counterexample.
- Never delete, skip or loosen a test to turn a red gate green; a slop test leaves under
  [LEAN-SUITE](LEAN-SUITE.md) with its failure mode named. Legitimate expectation
  changes need a changed contract; deliberate selection narrowing needs evidence and
  explicit rationale. Files read by code cannot silently become “docs-only.”
- Required full gates and scheduled full suites stay full. A regression missed by
  selection adds a map/widening rule with the fix. Log each selection miss; a rising
  miss count means a stale map. The reviewer confirms the widening matched the touched
  paths (a migration got the DB suite) before the gate. Flake policy: [E2E.md](E2E.md#flake).
  A failure in code the diff never touched is diagnosed, not retried: check base freshness
  (`git merge-base --is-ancestor <base> HEAD`), environment, shared dependencies and the flake
  record before rebasing or blaming the base.
  Do not invent CI jobs without policy authorization.

## Recurring failure → fix the system now

A failure class seen twice in one workflow, or any failure that forces a full gate
re-run, is a process defect, not bad luck. Stop and, in the same session:
1. Root-cause why it reached that stage instead of the edit or commit.
2. Pick the cheapest check at the earliest point: commit hook on staged content
   (judge the index, not other writers' unstaged files; block only findings the base
   lacks), the affected-check tier, or a writer-prompt requirement. Audit mechanics:
   [bug-class-audits](../bug-class-audits/SKILL.md).
3. Apply it, prove it catches the original case, and record it in the repository's
   rules or trap log. A threshold that mostly produces churn without catching defects
   becomes a warning or goes, with the evidence; thresholds live in one data file.

Batch the gate: tiers run to the end so one run lists every finding; fix all of them
before re-running, and re-run only the failed tiers plus the affected checks of the
fix diff when the tooling allows. Never re-run a green tier whole to see the next error.

## Make checks detect wrong behavior

For a bug fix, prove regression sensitivity per
[investigating-bugs](../investigating-bugs/SKILL.md) step 8 before counting the test as coverage.

Assert observable behavior against independently specified expectations. Call counts,
truthiness, copied constants or expected values computed by the subject can miss a
plausible wrong result (displayed numbers: [metric-integrity](../metric-integrity/SKILL.md)).
Yardstick: a test that would still pass if every function it calls returned nothing
tests nothing; rewrite or delete it. Preserve legitimate type, relational and absence
checks; use a permitted/effective control when it distinguishes a no-op or unconditional
rejection. A mock may isolate an external boundary, not replace the mechanism proved.

Test design (new or changed tests):
- Agree the seams first: name the public interface each test drives, and what it catches and
  misses, before writing any test. Tests drive public interfaces, never internals or private
  methods; if a refactor with the same behavior breaks a test, it was coupled to internals.
- Watch a new test fail for the right reason (the missing behavior, not a typo or setup error)
  before making it pass.

Costly external/AI APIs: deterministic fixtures for routine feedback, an authorized live
sample when live behavior matters (mocks cannot prove it); record actual usage.

## Keep the suite lean

Writing, reviewing or trimming tests (the slop list goes in every builder brief):
[LEAN-SUITE.md](LEAN-SUITE.md).
Browser suites (layers, auth reuse, seeding, selection, flake): [E2E.md](E2E.md).

## Reuse valid evidence

Record command/scope, revision plus working-diff fingerprint, relevant dependencies,
tests/selector, config/build/seed/environment, exit, duration and artifact path. Reuse
successful optional checks only while these inputs remain valid and policy permits.
A worker verdict alone is insufficient: inspect the evidence against the final tree.

Rerun failed checks and those a later edit invalidated (including green shards a repair
touches); unknown impact or mutable external state needs fresh probes. One final
integrated run, not a full run per worker.

## Audit setup before tests

A slow loop is usually wait and setup, not tests: split runs into wait / setup / running,
fix the biggest sink, and test that affected selection never goes green by selecting
nothing: [SETUP-TIME.md](SETUP-TIME.md).

## Shared host

Memory-lean testing (production build, one browser with many contexts, API-level parity,
component tests, conductor; host-load sensor and worker formula): [SHARED-HOST.md](SHARED-HOST.md).

## Keep verification bounded

An unfinished check is incomplete, never passed, and no budget justifies weakened
assertions or a skipped required gate.

Staff runs per [routing](../agent-orchestration/sections/routing.md#work-nature--tier).

Journey recipes and measuring verification changes: [LEAN-SUITE.md](LEAN-SUITE.md#recipes-and-measurement).

## Sources

Selection and pyramid references: [LEAN-SUITE.md](LEAN-SUITE.md#sources).

Adapted from mattpocock/skills (tdd, commit 4ae2317, MIT).
