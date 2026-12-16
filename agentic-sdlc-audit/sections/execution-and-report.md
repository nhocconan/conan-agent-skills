# Prioritized report and Phase 2 execution rules

## Contents

[Report structure](#report-structure) · [Prioritized shortlist table](#prioritized-shortlist-table) · [Phase 2 execution rules](#phase-2-execution-rules)

## Report structure

Keep the report concise and scannable for an engineering lead:

1. **Verdict and top bottleneck** (1–2 sentences naming the highest-leverage failure mode
   grounded in observed numbers).
2. **Findings by lens (1–5):** concrete paths, counts, root examples and explicit skips
   (especially what was skipped under Lens 3). Label every item as verified (inspected/ran)
   vs inferred.
3. **Prioritized shortlist (top 3–5 tasks)** ordered by leverage vs effort.
4. **Mode handoff:** in `audit-only`, stop after presenting the report; in `audit + propose
   plan`, ask which slice to authorize before editing anything.

## Prioritized shortlist table

Include these columns for each recommended task:

| Column | Required content |
| --- | --- |
| Task | Concrete slice scoped to one subsystem or constraint layer |
| Concrete evidence | Observed `file:line`, count, git commit or runtime gap proving the problem exists |
| Prevention tier | Tier 1 (API/type/default), Tier 2 (existing check/test/CI), Tier 3 (judgment prose) or Verification harness |
| Expected impact | Which recurring mistake, blind spot or verification bottleneck it removes |
| Effort | Relative size (e.g., S / M / L) and dependencies |
| Risks & scope | Maintenance cost, false-positive risk, compatibility impact and what stays out of scope |

## Phase 2 execution rules

Apply these rules only when implementing explicitly authorized slices:

1. **Specify evidence before editing.** Name the exact domain-appropriate artifact that will
   prove the slice worked ([VERIFICATION-EVIDENCE](../../effective-development/VERIFICATION-EVIDENCE.md)),
   then produce and present it.
2. **Eliminate anti-patterns completely within scope.** When adding or tightening a lint or
   static check, clean up violations in scope and enforce the rule in CI rather than leaving
   fresh suppressions for future agents to copy. Where legacy debt exceeds authorized scope,
   lock a strictly shrinking baseline (`bug-class-audits`).
3. **Never add prose when a mechanical check works.** Prefer an API/type change, existing
   linter or verification check over a new prose rule. Remove or shrink superseded prose in
   the same commit.
4. **Cold-start and prove failure sensitivity on new verification tooling.** Run any new
   project-local verification CLI, script or entry-point map from a clean state, and verify
   it catches a real known defect before trusting its green output.
5. **Ship in small, reviewable slices.** Weigh maintenance cost, false positives, runtime
   cost and compatibility on every constraint. Preserve mandatory project gates and security
   requirements; report exact commands run, results and what remains unproven.
