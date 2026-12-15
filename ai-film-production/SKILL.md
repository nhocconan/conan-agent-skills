---
name: ai-film-production
description: "Use when making, fixing or QC-ing an AI film episode: Flow/Veo takes, ElevenLabs voice, lip-sync lay-back, 0-credit fixes, assembly, full-cut QC, EN dub, thumbnail, YouTube pack. Triggers: \"làm phim AI\", \"lồng tiếng\", \"sửa khớp miệng\", \"QC bản cut\", \"đăng YouTube\"."
---

# AI film production

A playbook any capable lead (including a Sonnet-class lead) can run from start to publish.
Each rule is a yes/no check. Concrete commands, accounts, model names and series constants
live in the **project overlay** (the project's CLAUDE.md / playbook file). Model IDs live in
`agent-orchestration/sections/routing.md`.

**Priority:** story logic and continuity > lip sync > surface polish.
**Authority:** the project decision log (DECISIONS) outranks the script, handoffs and memory.
Owner decides only money, accounts, deletions and publishing; story or canon questions go to
the advisor panel ([roles](sections/00-roles-and-routing.md)) and the ruling is logged.

## First 15 minutes (every session, every resume)
1. Read the newest ~20 DECISIONS entries, the episode LEAD-STATE (≤80 lines), then the project overlay.
2. Reconcile canon: script vs DECISIONS ([01 q.5](sections/01-preproduction.md)). Predecessor handoffs are claims.
3. Inventory passed takes across all version folders before any new spend ([01 q.4](sections/01-preproduction.md)).
4. List running jobs (queues, judge windows, workers) and arm a watchdog ([00](sections/00-roles-and-routing.md)).
5. Send the owner a short status in the owner's language.

Read [story, action and release checks](sections/review-chain.md) at development, before rendering and at sign-off.

## Stage order (each file is the procedure)
Gate each take on arrival, assemble a rough cut and audit every seam before lip polish, then render the mix and run full-film QC on that exact export.

| # | Stage | Procedure |
|---|---|---|
| 0 | Roles, job contract, judges, advisors, reporting, watchdogs | [00-roles-and-routing](sections/00-roles-and-routing.md) |
| 1 | Script, state chain, canon, lines manifest, animatic, vendor guide file | [01-preproduction](sections/01-preproduction.md) |
| 2 | Stills: build, scene-logic gate, end-frame design; prompts per vendor dialect | [generation (o)](sections/generation.md) |
| 3 | Per-shot route: Flow → fix → redesign → paid lane → drop beat | [02-route-decision](sections/02-route-decision.md) |
| 4 | Short clips, snapshot chaining, one-variable retakes, case cards | [continuity (p)](sections/continuity.md) |
| 5 | Lip sync lay-back and mix | [03-layback-and-mix](sections/03-layback-and-mix.md) |
| 6 | 0-credit picture and audio fixes | [04-fix-recipes](sections/04-fix-recipes.md) |
| 7 | QC: per-take, seams, full-film passes, owner-note loop | [05-qc-and-review](sections/05-qc-and-review.md) |
| 8 | Assembly drafts as data | [06-assembly-and-drafts](sections/06-assembly-and-drafts.md) |
| 9 | Second-language version | [07-localization](sections/07-localization.md) |
| 10 | Thumbnail, publish pack, retrospective | [08-publish-and-marketing](sections/08-publish-and-marketing.md) |
Tools to adopt: [toolbox](sections/toolbox.md). Copy-paste job files: [templates/](templates/).

## Numeric bars (one place)
- **Still gate:** every scene-logic item PASS and score ≥ 8.5 from a judge who did not build it.
- **Take KEEPER:** verdict PASS ≥ 8/10 with a usable frame range, AND both seams pass against neighbours.
- **Lip sync:** voice onset minus mouth onset between 0 and +0.10 s (aim ≤ 0.02 s). Tail ≤ 0.20 s. A judge independently verifies missing measurements and internal pauses. No closed-mouth speech. No silent mouthing over 0.4 s.
- **Motion:** no freeze or static hold over 0.3 s. No jump cut unless designed.
- **Audio:** series loudness target from the overlay (two-pass), 0 voice overlaps, no silence over 0.5 s unless designed.
- **Draft to owner:** full-film sensory judge ≥ 9.0 with verdict "ship", AND advisor story review ≥ 9.0, AND 0 blocking items, AND every owner note marked resolved with a timecode.
- **Route change:** the same failure signature twice on one beat means change the route, not the wording ([02](sections/02-route-decision.md)).

## Hard laws
- Default generator first (named in the overlay). A paid lane only after documented repeated failure.
- One generation account session at a time. Pace and receipts follow the overlay.
- The builder never reviews its own work. A second, fresh judge checks every build.
- No freeze-frame fills, no blind re-rolls, no QC sampling, no shipping a known defect.
- Proverbs and quotes must be real and sourced. Never invent.
- On-screen text follows the overlay's language rule (e.g. bilingual or removed).
- Nothing publishes before a full-film QC pass and the owner's eye.
- Secrets never go into briefs, logs, commits or chat.

## Learning law
Every round closes with a short report: what was tried, credits, PASS before → after, and lessons.
Every finished episode gets a retrospective (owner feedback, techniques, ops, skill audit) that updates
this skill (generic) and the overlay (project facts) before the next episode starts ([08 §8.4](sections/08-publish-and-marketing.md)).
