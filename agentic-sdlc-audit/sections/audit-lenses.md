# Audit lenses (Phase 1)

## Contents

[1. Codebase as memory](#1-codebase-as-memory) · [2. Runtime self-verification](#2-runtime-self-verification) · [3. Selective property and formal verification](#3-selective-property-and-formal-verification) · [4. Agent rules and skills audit](#4-agent-rules-and-skills-audit) · [5. High-trust feedback loop and meta-loop](#5-high-trust-feedback-loop-and-meta-loop)

Inspect the actual repository before recommending changes. Cite concrete paths, counts and
examples for every lens.

## 1. Codebase as memory

Agents copy neighboring patterns faster than they obey prose rules.

- **Viral anti-patterns:** count and sample lint, compiler and type suppressions
  (`eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `#[allow(...)]`, `# noqa`,
  `type: ignore`), unsafe escapes (`any`, raw SQL string interpolation, skipped hooks),
  legacy workarounds and error-prone APIs.
- **Root examples from history:** inspect recent reverts, fixups, hotfixes or user-supplied
  recurring mistakes in `git log`. Read the neighboring files an agent would have copied
  and identify the root pattern or API that led it astray. Target that root example before
  adding prose.
- **Foundational cleanups:** list the top 3–5 legacy patterns worth deleting, replacing with
  a safer API/default, or banning via an existing linter or CI check.

## 2. Runtime self-verification

Find where agents are a "brain in a vat" — able to edit code and run unit tests, yet unable
to launch the system, reach the changed behavior and observe real outputs.

- **Audit runtime feedback:** map how an unfamiliar agent starts the app/service, seeds or
  authenticates, reaches target flows, inspects logs/DB/DOM and cleans up. Flag manual-only
  or broken steps.
- **Design one concrete path:** pick one high-churn subsystem and specify a minimal
  project-local verification CLI or script plus a short feature/entry-point map (prefer an
  executable path over prose walls).
- **Match evidence to the domain:** specify convincing proof per domain (UI browser flows
  and state persistence, analytics reconciliation against independent oracles, API contract
  and live request/response checks, stateful retry/ordering/idempotency checks, distributed
  runtime telemetry) using [VERIFICATION-EVIDENCE](../../effective-development/VERIFICATION-EVIDENCE.md).

## 3. Selective property and formal verification

- **Scan for high-leverage targets:** state-heavy user or backend flows (sync, billing,
  notifications, auth/tenancy transitions, queues, distributed workflows) and intricate core
  algorithms where subtle bugs evade example-based unit tests.
- **Explicitly skip low-leverage areas:** name simple CRUD and ordinary UI surfaces that
  should stay on types, linters, narrow tests and runtime checks.
- **Layered proposal (1–2 candidates max):** fit the repository's stack — property-based
  testing (`fast-check`, `Hypothesis`, `proptest`), executable models or user-perspective
  statecharts (`TLA+`, `Alloy`, `P`, or rendered state diagrams reviewed alongside runtime
  traces), or targeted formal tools (`Kani`, `Verus`, `CBMC`, `Dafny`, `Lean`) only when
  risk justifies maintenance cost.

## 4. Agent rules and skills audit

- **Inventory instruction files:** inspect `AGENTS.md`, `AGENTS.override.md`, `CLAUDE.md`,
  `GEMINI.md`, `.claude/rules/`, `.codex/`, `.agents/agents/`, `.agents/hooks.json`,
  `.cursor/rules/`, repository skills and prompt docs. Measure byte/line footprints and
  check adapter parity (`coding-env-bootstrap/PROJECT-RULES.md`).
- **Classify defects:** flag stale rules, contradictions, references to deleted paths or
  commands, and prose duplicating what types, linters or CI already enforce.
- **Separate by hierarchy:** list rules to promote into APIs/types or mechanical checks vs
  rules that genuinely require concise written judgment.
- **Ablation candidates:** pick 1–3 high-cost or questionable rules and propose concrete
  controlled ablation tasks (run with vs without each rule, tracking correctness,
  regressions, context usage, elapsed time and human intervention) per
  [EVOLUTION-AND-ABLATION](../../skill-miner/EVOLUTION-AND-ABLATION.md) before retiring or
  rewriting them.

## 5. High-trust feedback loop and meta-loop

- **Operational loop (pick one shape matching repo maturity):**
  - *Triage-to-evidence loop:* ingest a bug or feedback item → reproduce through the
    verification harness → propose fix + domain proof → check post-release signals.
  - *Bounded autonomous lane:* one low-risk internal tool or bounded subsystem where agents
    carry scoped work end-to-end through existing gates.
- **Meta-loop:** define how recurring agent failures feed back into deleting misleading root
  examples, strengthening APIs/CI checks, pruning noisy rules and upgrading verification
  tooling so each iteration leaves a cleaner codebase for future agents.
