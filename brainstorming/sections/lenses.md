# Lenses — challenge the idea before designing it

Loaded by `brainstorming` at step 2 and for critique mode.

## Contents

[Forcing questions](#forcing-questions) · [Premise challenge](#premise-challenge) ·
[Perspective lenses](#perspective-lenses) · [Scope modes](#scope-modes) ·
[Pre-mortem](#pre-mortem) · [Critique output](#critique-output)

## Forcing questions

Push each answer until it is specific and evidenced. Pick by stage: pre-product asks 1–3;
has users asks 1–5; has revenue asks all. Internal tools and hobby projects swap "pay"
for "use weekly" and "user" for the named team.

1. **Demand reality.** Strongest evidence someone would be upset if this disappeared
   tomorrow? A waitlist or "sounds interesting" is not evidence.
2. **Status quo.** What do they do today, even badly, and what does that cost them?
3. **Specific user.** Name the person who needs it most: role, what gets them promoted
   or blamed, what breaks their day. "Users" is not an answer.
4. **Narrowest wedge.** Smallest version someone would pay for or use this week?
5. **Observation.** Has anyone watched a real user try it unaided? What surprised you?
6. **Future fit.** In three years, does this become more essential or less?

For a new feature in an existing product, replace 1–3 with: which users asked, how
often the workaround happens (logs, tickets), and what breaks if it never ships.

## Premise challenge

- Is this the right problem? Could a different framing make it much simpler?
- What happens if we do nothing?
- What already exists (in this repo, the platform, an off-the-shelf product) that solves
  most of it?
- How does it reach users? A new app, CLI, library or service needs a distribution path
  and release pipeline in the plan, or an explicit deferral.

Output:

```
PREMISES
1. <statement> — agree / disagree?
2. <statement> — agree / disagree?
```

## Perspective lenses

Walk each lens; skip one only with a one-line reason. Each lens yields findings, not
essays: the risk, its consequence, and what the pack must say about it.

| Lens | Questions that change the design |
| --- | --- |
| **User / product** | Primary job to be done; the critical journey end to end; first-run, empty, error and offline states; what the user sees when it fails |
| **Business / distribution** | Who pays and why; acquisition channel; pricing or cost model; switching cost from the status quo; what competitors do that the user already accepts |
| **Engineering** | Boring technology by default, spend at most a few innovation tokens; essential vs accidental complexity; reversibility (flags, staged rollout); blast radius of the worst failure; what is hard to change later (data model, public API, identifiers) |
| **Domain / data** | Core entities, identity and uniqueness, lifecycle states, volumes; where money, time zones or rounding enter; source of truth for each number |
| **UX / accessibility / i18n** | Device and input mix, languages and locale formats, accessibility baseline (WCAG 2.2 AA unless stated), latency the user will tolerate |
| **Security / privacy / compliance** | Authentication and roles, tenant isolation, personal data held and its retention, secrets, third-party input, payments, regulated domains (health, finance, children, region-specific privacy law) |
| **Operations / cost / reliability** | Hosting and its monthly cost at launch and at 10× scale; availability target; backups and restore; observability; who is paged; vendor lock-in and rate limits |
| **AI features** (when present) | What the model decides vs what code decides; evaluation set; cost per call; prompt-injection surface; fallback when the model is down or wrong |
| **Platform** | Web, iOS, Android, desktop, backend, CLI: which are v1; shared vs native code; store review and release cadence; offline and sync needs |
| **Team / delivery** | Who builds and maintains it; skills the stack demands; the first vertical slice that can be demoed |

## Scope modes

Recommend one, the operator decides.

- **Expand** — greenfield where the ambitious version is the point; list each addition
  with effort and let the operator accept them one by one.
- **Selective** — new capability on an existing product; hold the core, offer a few
  additions individually.
- **Hold** — the scope is right; make it bulletproof (edge cases, failure modes, tests).
- **Reduce** — the plan touches too much for its value; cut to the narrowest wedge and
  move the rest to "later".

## Pre-mortem

Assume it is six months later and the project failed. Write the three most likely causes,
each with the early signal that would show it and the mitigation the pack includes.
Close with one line:

- No users or revenue yet: `KILL/CONTINUE — By <date>, if <behaviour or money test> is
  not true, change direction.`
- Has traction: `SUCCESS — By <date>, <falsifiable result>.`

## Critique output

For an existing plan, report findings ordered by consequence:

```
<n>. [lens] <finding> — consequence: <what goes wrong> — change: <edit to the plan>
```

Then the revised `PREMISES`, the scope mode, and what you would cut. Agreeing with a
plan is allowed when it holds; say which lenses found nothing and why.
