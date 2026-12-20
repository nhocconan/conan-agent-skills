---
mode: wrap
upstream: gstack
source: github:garrytan/gstack@ec10f54671f1d97c79c4933e3393202dd7867395:browse/SKILL.md
tracking_source: github:garrytan/gstack@main:browse/SKILL.md
version: 2.0.2
fingerprint: sha256:df651e941b4cdf8cb467dd45e236b24a424c60edd2b5370416234865a1112a18
reviewed: 2026-12-20
---

# Provenance

Wraps gstack's `browse`.
Upstream markdown is fetched into `.vendor/gstack/` by `refsync.py ensure` (gitignored,
files only, never a gstack install); the skill reads it by path, so its bulk loads only
when the skill actually fires.

## Why this exists

Binary-backed (compiled browse + daemon) so it can only ever be wrapped, never forked. Upstream's description omits the two standing rules that cause real failures here.

## Overrides that MUST survive an upgrade

1. never the Chrome MCP (Claude in Chrome); on a host without a desktop the Playwright CLI loop in `sections/headless-server.md` is the default, and `browse` covers it where installed
2. reuse an already-open logged-in session; track non-local write authority separately and ask only when missing
3. use supported dialog APIs; do not inject unnecessary blocking dialogs
4. bulk collection goes to resilient-data-harvest

## Locally owned, not upstream

`sections/headless-server.md` is this checkout's own content — upstream `browse`
covers driving a browser, not verifying a page from a desktop-less host. It must
survive any upgrade untouched. Its load-bearing facts, verified 2026-09-22 against
a `playwright run-server` on 1.62.1: the `connect()` rule is **major.minor must
match, patch may skew** (clients 1.62.0 and 1.62.1 accepted; 1.61.0 and 1.63.0
refused with `428 Precondition Required`), matching the documented "1.2.3 → is
compatible with 1.2.x"; and a headless launch on a host with no `DISPLAY`, no X
socket and a non-root user renders a full page with no `xvfb`. Re-check the version
rule at <https://playwright.dev/docs/api/class-browsertype> when Playwright moves.

## Upstream sections this depends on

- "BROWSER SETUP"
- "Rules for driving a real browser"
- "Browser fallback: gstack's own headless browser"
- "Translate the Aside scripts step by step"
- "Cookbook"
- "sections/command-list.md"

If `refsync.py status` reports one of these has vanished, the wrapper's routing
instructions are stale and must be re-pointed before the skill is trusted again.

## Accepted source review — 2026-11-07

Pinned source and markdown cache use the commit in `source`; this is a frozen
compatibility baseline; `tracking_source` separately checks the moving branch.
Reviewed entrypoint/section changes against the previous cache; local runtime,
evidence, authority and repository gates take precedence over upstream helpers.

## Accepted source review — 2026-12-07

Repinned to `6c9ffa55` after diffing against `44170d67` (+53/-147 lines). All six
depended-on sections remain intact; startup boilerplate trimmed upstream. Local
rules and headless Playwright fallback unchanged.

## Accepted source review — 2026-12-20

Repinned to `ec10f546` after diffing against `6c9ffa55` (+27/-33 lines; `command-list.md`
+2/-1). All six depended-on sections intact; upstream tightened `$B console --clear`,
`$B snapshot -i -D`, and viewport-resize translation. Local rules and headless fallback unchanged.
