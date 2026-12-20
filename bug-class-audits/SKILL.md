---
name: bug-class-audits
description: >-
  Use when the same bug keeps coming back or one case was patched repeatedly while the
  class stayed broken — "sửa tới sửa lui", "còn các trường hợp khác thì sao", "làm cho
  đúng cả class", "this happened again", "make sure it can never come back", a review
  flagging the same pattern. Prevents recurrence at the strongest layer within scope:
  APIs/types first, existing checks/CI next, new audit scripts only when needed, prose
  rules only for judgment. Diagnosis belongs to investigating-bugs.
---

# Bug-Class Audits

Fixing one instance is the minimum. After proving a bug's cause, ask: **is this a class?**
If the same shape can recur, an instance patch only schedules the next incident. Push
prevention as high up the hierarchy as the authorized scope supports.

## Decision hierarchy

Choose the highest layer that eliminates or detects the class cleanly:

1. **Architecture, APIs, types, shared components and safe defaults.** Make the mistake
   impossible or hard to express (scoped repository/RLS, shared formula/formatter helper,
   discriminated union, typed query builder). Prefer upgrading an existing abstraction
   over adding downstream checks.
2. **Mechanical detection.** Where the architecture cannot eliminate the shape, detect it
   automatically: extend an existing test suite, linter, compiler option, CI gate or
   existing audit script before creating another script. Add a new audit script only when
   existing tools cannot express the rule cheaply.
3. **Concise written instructions.** Reserve prose rules (in canonical `AGENTS.md`, never
   adapters) for genuine engineering or business judgment that cannot be enforced
   mechanically. Do **not** add a numbered prose rule for every mechanically enforceable
   class; if the repository maintains a numbered rule index, add at most a one-line
   pointer naming the check.
4. **Human review.** Use human review to surface previously unknown failure modes and to
   resolve tradeoffs requiring human authority — never as the recurring defence for a
   known checkable pattern.

## Scope and cost gate

Before introducing a new constraint, check:

- **Maintenance cost and false positives:** reject brittle regexes that break valid code
  or require frequent allowlist churn.
- **Performance and compatibility:** keep commit/CI checks in seconds; preserve public
  contracts and backwards compatibility.
- **Authorized scope:** never expand a small feature or bug-fix task into an unrelated
  architectural refactor. Fix confirmed sites in scope, record out-of-scope structural
  upgrades or distant sites for follow-up, and preserve mandatory project gates and
  security requirements.

## The loop

1. **Detect the class.** Start from sites `investigating-bugs` confirmed; search for
   siblings and verify the same violated invariant before grouping.
2. **Fix confirmed sites within authorized scope.** Report unrelated sites for follow-up.
   For independent modules use [agent-orchestration](../agent-orchestration/SKILL.md):
   the harness lead defines the invariant and owns the gate; workers apply per-site fixes
   ([routing](../agent-orchestration/sections/routing.md)).
3. **Apply the highest proportionate layer from the hierarchy.**
   - Tier 1: tighten the shared API, type, component, schema constraint or default.
   - Tier 2: extend an existing linter, contract/regression test, DOM probe (`design-qa`),
     or existing audit script; write a new script in `scripts/audit/` only when needed,
     using AST/type-aware checks when text matching is ambiguous. Wire into the repo's
     canonical gate (pre-push/CI; for agent-action classes, validate a fail-open telemetry
     hook over past transcripts first, then promote to a fail-closed `exit 2` blocking
     hook only after false positives are proven zero).
   - Tier 3: write a one-line judgment rule in canonical `AGENTS.md` only when genuine
     judgment remains (no prose duplication of a Tier 1/2 check).
4. **Prove detection sensitivity.** Test any new or updated check with a failing example
   and a legitimate counter-case before landing it.

## Audit-script conventions (when Tier 2 needs a script)

- **Allowlist with justification, never silently.** Require a same-line marker with a
  cited reason (`// audit-ok-<rule>: <short reason>`); reject `"TODO"`.
- **Baselines only move DOWN.** Pre-existing debt may carry a baseline count/list;
  removing debt lowers it, raising it to admit new violations is forbidden. Clean
  baselined debt on lines you touch.
- **Actionable output:** print `file:line`, offending snippet, rule/check name and a
  one-line fix direction. No incident stories in rules or comments.

## Output

Report: confirmed sites fixed, deferred out-of-scope sites, chosen prevention tier and
tradeoff rationale, exact artifacts changed (API/type, existing check, audit script, gate
wiring, or judgment rule), and verification output showing failure sensitivity + green run.
