---
name: agentic-sdlc-audit
description: >-
  Use when asked to audit or redesign a repository's agentic SDLC so coding agents ship
  reliably with less babysitting — "audit our SDLC", "reinvent SDLC", "agent readiness
  audit", "audit agent rules and CI", "cải tổ quy trình cho agent". Covers viral
  anti-patterns, runtime self-verification, selective property testing, rule ablation
  and feedback loops. Not for ordinary feature work, single-bug debugging
  (investigating-bugs), or single-class fixes (bug-class-audits).
---

# Agentic SDLC Audit

Audit and improve a repository's engineering environment so coding agents inherit clean
examples, verify real runtime behavior, and rely on mechanical constraints rather than
repeated review comments.

## Scope boundaries

- **On-demand only.** Never invoke this skill during ordinary feature work, routine bug
  fixes (`investigating-bugs`), or targeted single-class enforcement (`bug-class-audits`).
- **Repository-local outputs.** Keep project-specific scripts, entry-point maps, harnesses
  and rules inside the audited repository. Never hardcode one project's stack, paths or
  assumptions into shared global skills.
- **Preserve mandatory gates and security.** Never weaken required CI, auth, tenancy or
  release checks in the name of speed or simplification.

## Modes

Default to `audit-only` unless the user explicitly selects another mode:

| Mode | Behavior |
| --- | --- |
| `audit-only` (default) | Read-only inspection of code, git history, CI, tooling and agent instructions. Deliver the prioritized report; edit nothing. |
| `audit + propose plan` | Deliver the audit report plus an ordered execution plan (dependencies, pre-specified evidence, rollback, out-of-scope), then wait for approval. |
| `implement authorized improvements` | Execute only the explicitly approved slices under [execution rules](sections/execution-and-report.md#phase-2-execution-rules). Never self-authorize extra refactors. |

## Decision hierarchy

Apply the 4-tier constraint hierarchy owned by [bug-class-audits](../bug-class-audits/SKILL.md)
(1. architecture/APIs/types/safe defaults → 2. existing tests/linters/CI before custom scripts →
3. concise judgment prose in canonical `AGENTS.md`, never adapters — see
`coding-env-bootstrap/PROJECT-RULES.md` → 4. human review for novel tradeoffs). Push each
recurring constraint as high as maintenance cost, false-positive risk, performance,
compatibility and authorized scope allow.

## Workflow

1. **Ground the audit in repository evidence.** Inspect actual source files, recent git
   history (reverts, fixups, churn), lint/type/CI configs, dev/test commands and existing
   agent instructions. Cite concrete file paths, counts and examples; omit generic advice.
2. **Run the five audit lenses.** Load [audit lenses](sections/audit-lenses.md) and assess:
   codebase-as-memory anti-patterns, runtime self-verification gaps, selective
   property/formal verification targets, agent rule/skill quality and ablation candidates,
   and one small high-trust feedback loop + meta-loop.
3. **Deliver the prioritized report.** Follow the schema in
   [report and execution](sections/execution-and-report.md) — concise findings per lens plus
   a top 3–5 shortlist ordered by leverage vs effort, naming concrete evidence, prevention
   tier, expected impact, effort and risks.
4. **Execute only when authorized.** For approved slices, follow
   [execution rules](sections/execution-and-report.md#phase-2-execution-rules),
   [VERIFICATION-EVIDENCE](../effective-development/VERIFICATION-EVIDENCE.md) and
   [bug-class-audits](../bug-class-audits/SKILL.md).
