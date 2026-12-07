# Spec pack — documents ready for development

Loaded by `brainstorming` at steps 6–7.

## Contents

[Layout](#layout) · [brief.md](#briefmd) · [prd.md](#prdmd) ·
[architecture.md](#architecturemd) · [ADRs](#adrs) · [GLOSSARY.md](#glossarymd) ·
[roadmap.md](#roadmapmd) · [AGENTS.md seed](#agentsmd-seed) ·
[Readiness checklist](#readiness-checklist)

## Layout

Plain Markdown, so Claude Code, Codex, agy and people read the same files. Match an
existing docs convention when the repo has one; otherwise:

```
AGENTS.md                          new project only: rules seed (+ CLAUDE.md / GEMINI.md
                                   containing only @AGENTS.md)
docs/
  specs/<YYYY-MM-DD>-<slug>/
    brief.md                       one page; the document the operator approves
    prd.md                         what and why, technology-agnostic
    research.md                    cited evidence (format in research.md section)
    architecture.md                how: stack, components, data, contracts, risks
    roadmap.md                     milestones and vertical-slice tickets
  adr/NNNN-<decision>.md           only decisions that qualify
  GLOSSARY.md                      domain terms, no implementation
```

Feature mode writes `brief.md`, `prd.md` and `architecture.md` (named `plan.md` if the
repo already uses that), plus `roadmap.md` when it needs more than one slice.

Every file in `docs/specs/` opens with `Status: Draft | Approved <date> | Superseded by
<path>` and the line `Design direction, not a description of shipped behaviour.` Once
features ship, `docs-sync` moves the truth into the product docs and marks the spec
superseded. Question logs and raw research notes stay in the ignored agent directory.

## brief.md

```markdown
# <Name> — brief
Status: Draft · Owner: <operator> · Date: <date>
Design direction, not a description of shipped behaviour.

## Problem            who has it, in their words; what they do today and what it costs
## Why now
## Users              the named primary user; secondary users
## Goals              measurable, at most five
## Non-goals          deliberately not doing in v1
## Anti-goals         outcomes that count as failure even if it technically works
## Premises           the agreed PREMISES list
## Approaches         the 2–3 considered, trade-offs, which was picked and why
## Scope              mode; v1 / later / never
## Success or kill line
## Assumptions        ASSUMED: <call> — because <reason>   (one line each)
## Open questions     [NEEDS CLARIFICATION: …]
```

## prd.md

Technology-agnostic: no framework names, file paths or code.

```markdown
# <Name> — product requirements

## User stories (priority order; each one alone is a demoable increment)
### US-1 <title> (P1)
As a <role>, I want <capability>, so that <benefit>.
Why this priority: …
Acceptance:
1. Given <state>, when <action>, then <outcome>.
2. …

## Edge cases            empty, error, offline, concurrent edit, limits, permissions

## Functional requirements
- FR-001 The system MUST …
- FR-002 Users MUST be able to …   [NEEDS CLARIFICATION: …] where open

## Non-functional requirements
- NFR-001 Performance: <number and percentile>
- NFR-002 Availability / recovery: …
- NFR-003 Security & privacy: …
- NFR-004 Accessibility & localisation: …

## Key entities          what each represents and how they relate; no schema

## Success criteria      SC-001 <measurable, user- or business-facing outcome>

## Out of scope
```

Each FR traces to at least one user story; each P1 story has acceptance scenarios a
tester can run.

## architecture.md

```markdown
# <Name> — architecture

## Technical context
Language/runtime · frameworks · storage · hosting · target platforms (web / iOS /
Android / desktop / backend / CLI) · testing tools — each with the reason, or
[NEEDS CLARIFICATION]

## Platform matrix       per platform: v1 or later, shared vs native code, release
                         channel (store, registry, web deploy), offline needs
## Components            boxes and responsibilities; a diagram in the repo's format
## Data model            entities → tables/collections, identity, lifecycle states,
                         migrations strategy
## Contracts             external APIs and their failure modes; public API shape
                         (OpenAPI/GraphQL/events) with versioning rule
## Security              auth, roles, tenant isolation, secrets handling, threat list
## Operations            environments, CI/CD, observability, backups, cost estimate at
                         launch and at 10× (sources dated)
## Testing strategy      the highest seam each story is tested at; what is not tested
## Risks                 pre-mortem causes with signal and mitigation
## Decisions             links to ADRs
```

Stack choice: prefer what the team or existing repo already runs; a new technology needs
a stated reason in an ADR. Verify current versions and support windows from vendor docs
on the day of writing.

## ADRs

Write one only when the decision is hard to reverse, surprising without context, and the
result of a real trade-off. Otherwise a line in architecture.md is enough.

```markdown
# NNNN — <decision>
Status: Accepted · Date: <date>
## Context        forces and constraints
## Decision
## Alternatives   each with why it lost
## Consequences   what becomes easier, harder, and what would make us revisit
```

## GLOSSARY.md

One entry per domain term, defined in the users' language, with the terms it must not be
confused with. No implementation details. Create it when the first term is settled.

## roadmap.md

Milestones end at something demoable. Tickets are vertical slices: one narrow path
through every layer, verifiable alone, sized for one agent session. A wide mechanical
change (rename across the codebase) is sequenced expand → migrate in batches → contract.

```markdown
## M1 <name> — demo: <what can be shown>
### T-01 <title>
Delivers: <end-to-end behaviour, from the user's view>
Covers: US-1, FR-001..003
Blocked by: none
Acceptance:
- [ ] …
```

Order tickets blockers-first. Put the walking skeleton (deploy pipeline, auth stub, one
end-to-end path) in M1.

## AGENTS.md seed

New project only. Shared rules any harness loads; keep it short and factual:

- what the product is, in two lines, and a link to `docs/specs/<slug>/brief.md`
- stack and the exact install, dev, test, lint and build commands (mark `planned` until
  they exist)
- directory layout and where agent working files go (an ignored `.agents/`)
- conventions decided in the pack (naming, error handling, i18n, accessibility bar)
- definition of done: the checks every change runs

Add `CLAUDE.md` and `GEMINI.md` containing exactly `@AGENTS.md`
(see `coding-env-bootstrap/PROJECT-RULES.md` in the conan skills checkout).

## Readiness checklist

A builder who has not seen the conversation can start when all hold:

- [ ] brief approved, or every assumption listed for review
- [ ] each P1 story has acceptance scenarios; each FR maps to a story
- [ ] non-functional targets carry numbers, not adjectives
- [ ] stack, platforms and hosting are chosen with reasons, versions checked with date
- [ ] data model names identity and lifecycle for each core entity
- [ ] security section covers auth, roles, personal data and secrets
- [ ] roadmap M1 is a walking skeleton; every ticket has blockers and acceptance
- [ ] research.md has an "Evidence against" section and dated sources
- [ ] `[NEEDS CLARIFICATION]` items are counted; none blocks M1
- [ ] the cold read's questions are answered in the documents
