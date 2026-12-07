---
name: brainstorming
description: >-
  Use when starting a new project or a non-trivial feature, or asked to brainstorm,
  stress-test, critique or research an idea or plan: "start dự án mới", "làm feature
  mới", "brainstorm", "phản biện", "research idea", "is this worth building", "viết
  PRD/spec", "grill me". Challenges the premise through product, business, engineering,
  UX, security and ops lenses, researches prior art with cited evidence against it,
  compares approaches, and writes a dev-ready spec pack (brief, PRD, architecture, ADRs,
  roadmap).
---

# Brainstorming

Turn a loose idea into a decision the operator owns and a document pack any agent or
engineer can build from without coming back to ask. The work is understanding, challenge
and research; no product code, scaffolding or dependency installs happen here.

## Pick the mode

| Situation | Mode | Pack |
| --- | --- | --- |
| No repo yet, or a new product/app/service | **New project** | full pack + `AGENTS.md` seed |
| Existing repo, capability that touches more than one module or needs a product decision | **New feature** | brief + PRD + plan (architecture section), ADR only when it qualifies |
| A plan, spec or pitch already exists and the ask is "phản biện", "review this plan", "is this worth it" | **Critique** | findings + revised premises; edit the existing doc instead of writing a new pack |
| Everything that matters is in the request (one module, one obvious way) | none | do the task; this skill does not apply |

If the request is really several independent products, say so, agree an order, and run
one at a time.

## Interaction rules

- **Look before you ask.** Read the repo, the docs the operator pointed at and recent
  history first. Facts are your job; ask only for decisions and preferences.
- **Ask in rounds, not drips.** Each round asks every open decision whose prerequisites
  are settled, numbered, each with your recommended answer worded so "yes" accepts it
  (the house intake rule in
  [operating-contract](../agent-orchestration/sections/operating-contract.md)). Open with
  one open question about *why* and *for whom* when that is unknown; options steer, so
  give choices only once the goal is known.
- **Unattended or "cứ làm đi".** Do not stop to ask. Record each open decision as
  `ASSUMED: <call> — because <reason>` in the brief, pick the recommended answer, and
  finish the pack. Assumptions are listed first in the handoff so they can be reversed.
- **Play back** each part once you understand it, in a few lines, separating what the
  operator said from what you proposed.
- **Stated defaults.** Any choice you made (stack, platform, hosting) appears in the pack
  as your call with its reason, never as something the operator agreed to.
- **Build gate.** Nothing gets built until the operator approves the brief (or opted out
  of questions). A spike the operator agrees to is allowed, labelled throwaway; keeping
  it is a new request.

## Process

1. **Frame.** Problem in the user's words, who has it, why now, what exists today, and
   the destination of this session (a go/no-go, a spec pack, or a revised plan).
2. **Challenge the premise.** Run the forcing questions and lenses in
   [sections/lenses.md](sections/lenses.md). Output a numbered `PREMISES` list the
   operator agrees or disagrees with; a rejected premise loops back to step 1.
3. **Research.** Prior art, status-quo workarounds, platform limits and the strongest
   evidence against the idea, each claim cited or tagged `ASSUMPTION`
   ([sections/research.md](sections/research.md)). Run it in a background worker when
   the harness has one, so questioning continues.
4. **Alternatives.** Two or three real approaches: the minimal viable one, the ideal
   long-term one, and a lateral one when it exists. Each with effort (S/M/L/XL), risk,
   what it reuses, and what it gives up. Recommend one, tied to the stated goal; the
   operator picks.
5. **Scope.** State the scope mode (expand, selective, hold, reduce; see lenses) and the
   cut line: v1, later, never. Name one kill or success line with a date and a number.
6. **Write the pack** from [sections/spec-pack.md](sections/spec-pack.md). Mark every
   unresolved point `[NEEDS CLARIFICATION: …]`; never fill it silently.
7. **Cold read.** Hand the pack (not your conclusions) to a fresh-context worker acting as
   the builder: "what would you have to ask before starting?" Without a worker, re-read
   it yourself as that builder. Sort the questions: answered already → put the answer in
   the doc; minor → decide, mark as your call; operator's → one final round.
8. **Handoff.** Assumptions made, the decision asked of the operator, the pack's paths,
   the readiness checklist result, and the next skill to run.

## Section index — Read each section when its situation applies

| When | Read |
| --- | --- |
| Step 2, and any critique-mode review of an existing plan | [sections/lenses.md](sections/lenses.md) |
| Step 3, or the operator asks only for research | [sections/research.md](sections/research.md) |
| Step 6–7, writing or checking the document pack | [sections/spec-pack.md](sections/spec-pack.md) |

## Hand-offs to other skills

- Mobile app or game → `mobile-app-playbook` sets the quality bar the PRD must meet.
- Visible UI direction → `frontend-design`; the pack records flows and states, not pixels.
- Auth, payments, uploads, user data or LLM features → `secure-code-audit` threat list
  becomes a section of the architecture doc.
- Multi-tenant data → `tenant-scope-integrity`; KPIs or dashboards → `metric-integrity`.
- Executing the roadmap with parallel workers → `agent-orchestration`.
- Keeping docs true after features ship → `docs-sync` (this skill writes the pre-build
  design; `docs-sync` maintains the shipped description).
- Reader-facing copy in the pack passes `anti-slop-review`.

## Done when

- The operator approved the brief and the recommended approach, or the assumptions are
  listed for review after an unattended run.
- Every pack file passes the readiness checklist in spec-pack.md, with remaining
  `[NEEDS CLARIFICATION]` items counted in the handoff.
- No product code, scaffold or dependency change was made by this skill.

Sources and adaptations: [PROVENANCE.md](PROVENANCE.md).
