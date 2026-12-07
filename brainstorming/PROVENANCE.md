# Provenance

`brainstorming` is a native skill: it reads no upstream file at runtime and is not a
wrap. It synthesizes techniques from four MIT-licensed suites, read 2026-11-28 at the
commits below.

| Upstream | Commit | Files read | Taken |
| --- | --- | --- | --- |
| mattpocock/skills | `bbadaa631c37af594e5a05c9cefacd9956136b18` | productivity/grilling, engineering/to-spec, to-tickets, research, domain-modeling, prototype, wayfinder | frontier rounds with recommended answers (already in agent-orchestration intake); spec sections; vertical-slice tickets with blocking edges and expand–contract; primary-source research; ADR three-condition test; glossary without implementation |
| garrytan/gstack | `778934c098f5d5c5e33931ed9c9ecee1807f9fe7` | office-hours (+ sections/phase-2a-startup-diagnostic), plan-ceo-review, plan-eng-review, autoplan | six forcing questions; premise challenge with an agree/disagree list; minimal / ideal / lateral alternatives; distribution check; scope modes; kill or success line; engineering cognitive patterns condensed into the engineering lens |
| obra/superpowers | `22f0b463e7a5e579904dd6211a520321035526f7` | skills/brainstorming, writing-plans | look before asking; ask why before offering options; play back in chunks; stated defaults; approaches in their own message; builder cold read sorted into answered / minor / operator's; build gate with the spike exception |
| github/spec-kit | `f2010547121b3351e4923fe467205079e4593a32` | templates/spec-template, plan-template, commands/clarify, extensions/assess/research | prioritized independently testable stories with Given/When/Then; FR-/SC- numbering; `[NEEDS CLARIFICATION]` markers; technical-context block; ambiguity taxonomy (feeds the lenses); research tagged cited vs assumption with a mandatory evidence-against section |

## Deliberate departures

- **No hard gate on every creative task.** Superpowers fires before any creative work and
  gstack asks one question at a time. Here the skill applies to new projects, non-trivial
  features and explicit critique or research requests, asks in rounds, and has an
  unattended path that records assumptions, because agents stopping to ask after
  authority was delegated is the largest recorded pain cluster (SKILL-AUDIT.md).
- **No tool dependency.** No issue tracker, AskUserQuestion, Aside, telemetry or helper
  binaries; Codex and agy run it with files and plain chat.
- **Docs location.** Pre-build specs carry a design-direction label and hand over to
  `docs-sync` once features ship, keeping `docs/` truthful.
