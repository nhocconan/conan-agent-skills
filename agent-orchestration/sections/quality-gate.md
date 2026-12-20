## The lead's quality gate

### Evidence before acceptance

The lead owns the final decision after reading the combined diff and relevant
artifacts. Capture exit status and a verdict; keep full logs per [brief](brief.md).
Screenshots prove visible state and HTTP statuses
reachability, not a complete journey. Match evidence to the claim.

Before selecting, running or reusing verification, read
[effective-development](../../effective-development/SKILL.md). Have a runner ([routing](routing.md#work-nature--tier)) run required gates and
affected behavior checks on the final integrated tree; the lead reads the verdict and
artifacts. Per-worker passes alone do not establish integration correctness.

For corpus audits, require separate counts for enumerated, parsed and actually
content-reviewed artifacts. A generated queue or truncated tool output is not a
completed semantic review. Resume unread portions before claiming exhaustive coverage.
A diff review accounts for every `(path, status)` in `git diff --name-status <merge-base>` plus
untracked files as `reviewed` or `skipped: <reason>`, reporting reviewed/total; an unexplained
omission blocks a "reviewed the diff" claim.

Gate a frozen revision (release branch), never a moving main. Rerun failed checks and any
green shard a repair touched; reuse other optional evidence only under
the `effective-development` "Reuse valid evidence" section.

### Independent review

Use a fresh reviewer for complex or consequential changes and for any generated deliverable
the operator will see (render, video, audio, export, report), read or watched in full, not
sampled. Give it the criteria
and raw artifacts, without the builder's verdict. Select lenses by actual risk:
security for permissions/tenancy/input boundaries, data safety for migrations,
performance for hot paths, and design/accessibility for UI behavior.

Findings require a specific scenario, relevant path/lines, and evidence of failure
or a clearly explained violated invariant. Distinguish confirmed defects,
unverified concerns, and unavailable checks. Confidence scores may prioritize
investigation; they are not calibrated probabilities and never authorize a fix.
Do not discard a potentially severe concern solely because its score is low.

Before reporting, reopen each cited `file:line`: it must show the claimed input, missing
control and consequence. Drop a finding that fails with its reason listed, never silently; a
severe concern with a proof gap stays as unverified.

Deduplicate by failure mechanism and affected path. Agreement among models is
supporting evidence, not independent proof when they share assumptions.

Review tier follows risk (routing.md): once per release over the combined diff; re-review a
repair that changes a material invariant or invalidates review evidence, whatever its
priority label.

### Multi-reviewer handoff

For versioned deliverables, give required reviewers the same immutable inputs and distinct
responsibilities. Record the requested and observed model, effort, input revision, coverage,
verdict and evidence path. A launched process is not a completed review. Report unavailable
reviewers explicitly. Keep a single operator for any shared interactive session and reconcile
pending jobs before retrying. Consolidate findings before another build. Reopen decisions
touched by a change and rerun release checks against the exact final artifact.

### Bounded review and repair

Route fixes to the original builder when useful; the lead may fix them directly
when that is simpler or the worker has failed. Reviewers remain read-only.
After two failed attempts on one check, the lead diagnoses the failure and changes
the approach. Limit review cycles to three before re-planning; do not silently
accept outstanding material defects.

Resolve technical disputes from evidence; ask only for missing user preference/authority.

### Stop condition

Finish when acceptance passes and material concerns are resolved or disclosed. Expand
only for new evidence, missing coverage or exhaustive scope; no ritual empty waves,
reviewer counts or tests based on diff size alone.

Before reporting completion, the lead checks scope alignment, integration behavior,
evidence, remaining risks, and that the actual lead model is known. If the harness's
actual parent lead cannot review, or an explicitly required review is unavailable
([routing](routing.md)), mark final review pending rather than claiming approval.
