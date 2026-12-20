---
mode: wrap
upstream: gstack
source: github:garrytan/gstack@ec10f54671f1d97c79c4933e3393202dd7867395:ship/SKILL.md
tracking_source: github:garrytan/gstack@main:ship/SKILL.md
version: 1.0.2
fingerprint: sha256:5d0841ac8754392482d928b8937977de238ef1fe79f653ab98a6ba93c3248527
reviewed: 2026-12-20
---

# Provenance

Wraps gstack's `ship` (135 lines at the pinned source; bodies carved into `sections/`).
Upstream markdown is fetched into `.vendor/gstack/` by `refsync.py ensure` (gitignored,
files only, never a gstack install); the skill reads it by path, so its bulk loads only
when the skill actually fires.

## Why this exists

Upstream's flow requires a feature branch and opens a PR, and its commit step adds a `Co-Authored-By: Claude` trailer; house rules follow the repository's branch policy and the operator's commit identity. Its description now routes, so the wrap earns itself through overrides 1-4, not triggering.

## Overrides that MUST survive an upgrade

1. follow the repository's branch and review policy; never delete branches as cleanup
2. operator commit identity, no assistant attribution (upstream Step 15 delegates the trailer to Step 16's release helper)
3. hooks must pass, never --no-verify
4. capture each gate's exit status before filtering its output
5. upstream ship orchestration/helpers are not run: no TESTING.md / CLAUDE.md `## Testing` writes, no
   coverage-driven test generation, no header-comment value cards (effective-development
   LEAN-SUITE, global Tests/Comments lines)

## Upstream sections this depends on

- "Section index"
- "sections/changelog.md"
- "sections/pr-body.md"

Override 3 (hooks) has no upstream counterpart to contradict; it stays as a house rule.

If `refsync.py status` reports one of these has vanished, the wrapper's routing
instructions are stale and must be re-pointed before the skill is trusted again.

## Accepted source review — 2026-11-07

Pinned source and markdown cache use the commit in `source`; this is a frozen
compatibility baseline; `tracking_source` separately checks the moving branch.
Reviewed entrypoint/section changes against the previous cache; local runtime,
evidence, authority and repository gates take precedence over upstream helpers.

## Accepted source review — 2026-12-07

Repinned to `6c9ffa55` after diffing against `44170d67` (+47/-874 lines; upstream
carved step bodies into `sections/`). `Section index`, `sections/changelog.md` and
`sections/pr-body.md` remain intact; all five local house rules unchanged.

## Accepted source review — 2026-12-20

Repinned to `ec10f546` after diffing against `6c9ffa55` (+6/-4 lines; `pr-body.md` +1/-1).
All three depended-on sections intact; upstream tightened outside-review coverage honesty.
Added cross-project local rules for fail-fast clean-tree release chains, rolling deploys,
and local CI reproduction.
