## Model routing and quality ownership

Canonical model policy. [Verification dates](#freshness-and-evidence) do not establish access.

## Contents

- [Lead ownership](#the-lead-slot-belongs-to-the-active-harness)
- [Work nature → tier](#work-nature--tier)
- [Claude](#claude-models) · [OpenAI](#openai-models) · [Gemini](#gemini-models)
- [Cross-provider fleets](#cross-provider-fleets)
- [Harness mechanics](#harness-mechanics)
- [Freshness and evidence](#freshness-and-evidence) · [Provider checks](#provider-checks-before-sharing-work)

### The lead slot belongs to the active harness

**The active harness owns the lead slot.** Its lead defines acceptance, resolves
architecture, reviews the combined diff and evidence, and accepts the result.

The active parent session is the harness lead. The table recommends models for future
sessions and scoped workers; it does not replace or disqualify the current lead. A stronger
worker supplies advice or independent review, never final acceptance. Do not substitute a
lead across harnesses. Preserve the user's explicit model choice. Report final review pending
when the actual harness lead cannot review, or an explicitly required review is unavailable;
an unavailable optional specialist alone does not block acceptance.

| Harness | General session / technical work | Hardest scoped judgment | Bounded builder | Focused checked work |
| --- | --- | --- | --- | --- |
| Claude (Claude Code, Agent SDK) | `claude-opus-5-5` | `claude-fable-5-2` when exposed | `claude-sonnet-5-5` | `claude-haiku-5-5` |
| Codex (OpenAI) | `gpt-6.2-sol` | `gpt-6.3-astra` | `gpt-6.2-sol` | `gpt-6.1-terra` (or `gpt-6-luna` where exposed) |
| agy (Antigravity CLI) | `gemini-4-neon` or an entitled Orchestrator. Use `gemini-helium` (or `gemini-4-hydrogen`) on Free/Plus and standard Pro trials | `gemini-4-carbon` (`high`), then Neon (`high`/`xhigh`) or Helium (`xhigh`) where capable | `gemini-helium` (`medium`/`high`) or `gemini-4-hydrogen`; Neon for complex multi-file work | Helium (`low`) or Hydrogen (`low`) |

### Work nature → tier

Define the outcome, risk and observable checks first; then choose a capable model and effort
for the actual work, subject to required project review gates. The parent remains lead; only its context may grow (≤ 120k,
[tracking](tracking.md)); record each worker’s budget in its brief.

| Work | Tier | Effort | Cap | Return |
| --- | --- | --- | --- | --- |
| Specific unresolved hard question; an explicitly requested specialist | hardest scoped judgment (Fable / Astra / Carbon, else Neon or Helium) | as needed | 60 turns; reads the diff and artifacts, runs nothing heavier than `git`/`grep` | one line per finding |
| Broader or risky build, refactor, migration, integration or review; E2E flow authoring | bounded builder (Sonnet / Sol 6.2 / Helium or Hydrogen; Neon for complex multi-file builds) | task-dependent | 80 turns / 150k context | builder contract |
| Source-based writing, chart/screen interpretation, bounded app workflows; narrow, low-risk app edits with explicit acceptance checks | scoped specialist (Codex: Terra 6.1; Gemini: Helium or Hydrogen `medium`) | task-dependent | 60 turns / 150k context | artifact + evidence + uncertainties |
| Bounded multi-step triage, source verification, narrow low-risk edits with observable checks, or specified browser checks | focused checked work (Haiku 5.5 / Terra or Luna where exposed / Helium or Hydrogen `low`) | task-dependent | 60 turns | verdict + evidence |
| A single mechanical command, waiting, relaying, or a "placeholder" | no agent needed | — | — | command result or completion notification |

For specified browser checks give routes, selectors, widths and expected text; report
measurements such as `scrollWidth`. Escalate work exceeding the worker’s capability or scope.

**Specify the worker budget in its brief.** Use a supported turn limit such as Claude
`maxTurns` when available. Codex collaboration exposes model and effort overrides on
a fresh-context spawn and has no per-spawn turn-limit field. Treat a brief's turn
budget as advisory and a runtime limit as elapsed time. Re-brief workers
past 80 turns or 150k context from their results files to bound repeated context costs.

Escalate immediately when risk, ambiguity or capability exceeds the worker’s scope. After
two failures of the same acceptance check, the lead diagnoses or takes the task back before
choosing another model. Reserve the hardest judgment tier (Fable / Astra / Carbon) for
genuinely hard, risky, or expensive-to-reverse decisions — the lead settles ordinary design
and scope calls directly. Use the smallest context needed for a specific hard question; for
Astra or Fable, seek a capable cheaper pass and counterevidence first unless explicitly
requested. An explicit operator number or constraint is never overridden by an advisor's
recommendation.
Choose effort for complexity and correctness, not price or inherited parent effort. Do not
force tiers or spawn solely to exercise a model. Vendor descriptions are not proof of project
performance. Require source/screen evidence, flag unreadable values, and verify app changes.
Tool support grants no write authority. If unavailable, choose a capable same-harness model
unless explicitly pinned.

### Claude models

| Model | Claude API ID | Context | Max output | USD/MTok in → out | Released | Earliest retirement |
| --- | --- | --- | --- | --- | --- | --- |
| Fable 5.2 | `claude-fable-5-2` | 1M | 128K | 8 → 40 | 2026-11-09 | 2027-11-09 |
| Opus 5.5 | `claude-opus-5-5` | 1M | 128K | 4 → 20 | 2026-09-22 | 2027-09-22 |
| Sonnet 5.5 | `claude-sonnet-5-5` | 1M | 128K | 2 → 10 | 2026-09-28 | 2027-09-28 |
| Haiku 5.5 | `claude-haiku-5-5` | 1M | 128K | 0.10 → 0.50 up to 100K prompt tokens, 0.50 → 2.50 above | 2026-10-07 | 2027-10-07 |

The table shows uncached Claude API rates. Verify model IDs, prices and availability for the
actual platform. Prompts above Haiku's threshold use the higher rate for the request, including
the corresponding cache rates. [Claude models overview](https://platform.claude.com/docs/en/models/overview)
· [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing)
· [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview)

All four support `low`, `medium`, `high`, `xhigh` and `max`. Claude API defaults
are `high` for Fable and Sonnet and `medium` for Opus and Haiku. Claude Code defaults all four
to `medium` unless an organization or session setting overrides it. Start Opus and Sonnet
at `medium` for scoped engineering and Haiku at `low` for short tool tasks. Start Fable at
`high` for the hardest scoped work after higher-effort Opus falls short, then raise effort
when representative evaluations show gains.
[Claude API effort](https://platform.claude.com/docs/en/build-with-claude/effort)
· [Claude Code model configuration](https://code.claude.com/docs/en/model-config#adjust-effort-level)

Opus 5.5 and Fable 5.2 keep adaptive thinking on. For tool use on those models and Sonnet
5.5, use `tool_choice: auto` with strict tool schemas where needed.
Sonnet 4.5 retired on Anthropic-operated platforms on 2026-11-30. Opus 4.5 is scheduled
to retire there on 2027-01-22. Migrate to Sonnet 5.5 and Opus 5.5, respectively.
[Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview)
· [Claude model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)

### OpenAI models

| Model | API ID | Standard $/MTok in → out | Knowledge cutoff |
| --- | --- | --- | --- |
| Astra 6.3 | `gpt-6.3-astra` | 8 → 40 | 2026-05-18 |
| Astra 6.2 (previous) | `gpt-6.2-astra` | 8 → 40 | 2026-05-18 |
| Sol 6.2 | `gpt-6.2-sol` | 2 → 10 | 2026-06-01 |
| Astra 6 (previous) | `gpt-6-astra` | 10 → 50 | 2026-04-30 |
| Sol 6.1 (previous) | `gpt-6.1-sol` | 2 → 10 | 2026-04-30 |
| Terra 6.1 | `gpt-6.1-terra` | 1 → 5 | 2026-06-01 |
| Luna 6 | `gpt-6-luna` | 0.10 → 0.50 | 2026-05-18 |
| Sol 6 (fallback) | `gpt-6-sol` | 2 → 10 | 2026-04-20 |

Use Sol 6.2 at `medium` for routine implementation and Terra 6.1 for focused checks.
Use Astra 6.3 for difficult multi-service diagnosis and design review. Fall back to
Astra 6.2 when permitted. Benchmark against the previous pin before rollout.

The [Astra 6.3 API](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
has a 1,050,000-token window. Above 272,000 input tokens, standard uncached input
and output cost $16 and $60 per million across the whole request. In Responses,
choose fixed effort (`low` through `max`) or persistent reasoning with effort omitted.
Codex has [separate context limits and modes](https://learn.chatgpt.com/docs/models).
Budget against the active session and the service tier in use.

The 2026-10-01 API notice deprecates `gpt-5.3-codex`, `gpt-5.1` and
`gpt-5.4-nano` for removal on 2027-04-01. OpenAI shut down the first-generation GPT-5
and o3 API lineup on 2026-12-11. Codex CLI `0.179.0` (2026-12-17) defaults eligible
unconfigured accounts to `gpt-6.3-astra`; `0.175.0` removed legacy `codex cloud` and
`codex apply` in favor of `codex exec --cloud`; Intel Mac Codex support ends 2027-01-15.

### Gemini models

| Model | API ID | Status | GA | Context / output | Standard $/MTok in → out |
| --- | --- | --- | --- | --- | --- |
| 4 Carbon | `gemini-4-carbon` | GA | 2026-11-10 | 1,048,576 / 65,536 (long decode up to context limit) | 4 → 20 |
| 4 Neon | `gemini-4-neon` | GA | 2026-11-18 | 1,048,576 / 65,536 (long decode up to context limit) | 3 → 15 |
| Helium | `gemini-helium` | GA | 2026-12-18 | 1,048,576 / 65,536 (long decode up to context limit) | 1.50 → 7.50 |
| 4 Hydrogen | `gemini-4-hydrogen` | GA (succeeded by Helium) | 2026-11-12 | 1,048,576 / 65,536 (long decode up to context limit) | 1.50 → 7.50 |
| 3.8 Flash | `gemini-3.8-flash` | GA | 2026-09-02 | 1,048,576 / 65,536 | 0.75 → 3.75 through 2026-12-31 (1.50 → 7.50 from 2027-01-01) |
| 3.6 Flash | `gemini-3.6-flash` | GA | 2026-07-21 | 1,048,576 / 65,536 | 0.75 → 3.75 through 2026-12-31 (1.50 → 7.50 from 2027-01-01) |
| 3.5 Flash-Lite | `gemini-3.5-flash-lite` | GA | 2026-07-21 | 1,048,576 / 65,536 | 0.30 → 2.50 |
| 3.1 Pro | `gemini-3.1-pro-preview` | Preview | — | 1,048,576 / 65,536 | 2 → 12 (≤200K input) |

Use Carbon `high` for the hardest architecture, debugging and review questions, Neon
`high` for complex engineering and general technical leadership, and **Helium** (`high`
or `medium`, succeeding Hydrogen at the same price with lower output-token usage and higher
speed) for bounded implementation, parallel subagents and orchestrator execution. Start at
`medium` for well-specified interactive work and `low` for focused checks. Use `xhigh` on
Neon, Helium or Hydrogen when `high` falls short on hard multi-step work.
[Gemini model selection](https://aistudio.google.com/docs/choosing-a-model)

| Model | API `thinking_level` values | API default |
| --- | --- | --- |
| 4 Carbon, 3.8 Flash | `low`, `medium`, `high` | `medium` |
| Helium | `minimal`, `low`, `medium`, `high`, `xhigh` | `high` |
| 4 Neon, 4 Hydrogen | `low`, `medium`, `high`, `xhigh` | `high` |
| 3.6 Flash | `minimal`, `low`, `medium`, `high` | `medium` |
| 3.5 Flash-Lite | `minimal`, `low`, `medium`, `high` | `minimal` |
| 3.1 Pro Preview | `low`, `medium`, `high` | `high` |

Gemini 4 and Helium share one context window across input, thinking and output. For long
decode, raise `max_output_tokens` above 65,536 and use background execution or client-side
continuation. Carbon caps individual non-streaming hops at 32,768 tokens.
Use `thinking_level` on Gemini 4 and Helium. In-range custom `temperature`, `top_p` and `top_k` settings
are ignored. [Thinking](https://aistudio.google.com/docs/thinking)
[Long decode](https://aistudio.google.com/docs/long-decode)

Since 2026-12-15, the API has rerouted deprecated `gemini-4-argon` calls to `gemini-4-carbon`
at Carbon rates; migrate any remaining Argon references to Carbon or Neon and recheck token
budgets and timeouts. The API has rerouted
`gemini-2.5-pro` to 3.8 Flash and `gemini-2.5-flash` to 3.5 Flash-Lite since 2026-12-01.
The 3.8 and 3.6 Flash standard paid rates rise to $1.50 in and $7.50 out on 2027-01-01.
Keep older Flash models for workflows relying on explicit API caching.
[December 1 release notes](https://aistudio.google.com/docs/changelog#12-01-2026)
[API pricing](https://aistudio.google.com/docs/pricing)

Gemini 4 uses implicit caching. From 2027-01-12, new cache writes will cost 1.25× base input
with a default five-minute TTL and cache reads billed at 0.05×. Opt out of new writes for
requests with little prefix reuse. [December 11 release notes](https://aistudio.google.com/docs/changelog#12-11-2026)
[Gemini 4 caching changes](https://aistudio.google.com/docs/caching#gemini-4-caching-pricing-changes)

### Cross-provider fleets

Cross-provider workers require exposed models and user authorization; they report to
the harness lead without inheriting acceptance. Antigravity's picker also carries Claude.

API IDs are not automatically accepted by every subagent tool. Inspect the active schema and
installed catalog before using a provider alias — a Codex surface offering only OpenAI models
cannot spawn Claude IDs. Proxy-routed agent types can pin the model and silently ignore a
`model` argument; record the model the harness reports, not the one requested, and label it
unverified when the harness exposes none. A skill cannot change the current session's model.

If a preferred worker or effort is rejected, inspect the catalog/schema and role
configuration, then choose an exposed model capable of meeting the checks or have
the lead do the work. Record the requested and actual model, effort and reason for
substitution. Do not silently substitute an explicitly required model; report that
requirement unavailable. Missing access does not authorize installs, configuration
changes, permission changes or starting another harness.

### Harness mechanics

**Claude Code.** Model precedence is Agent invocation alias → definition frontmatter →
`CLAUDE_CODE_SUBAGENT_MODEL` → spawning conversation. Use a full ID in frontmatter
for a specific version and omit the invocation alias. A matching family alias can retain
the parent's version, a mod's `agent.spawn` hook can override the invocation, and
allowlists can substitute another model. `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` overrides
invocation and frontmatter, with exceptions for forks and inherited skill subagents.
Explore and Plan have documented model rules. For a non-fork worker, set `effort` in
frontmatter or on the invocation, subject to `CLAUDE_CODE_EFFORT_LEVEL`. Confirm the
effective model and any reported effort in `/tasks`. Inspect the Agent SDK's own tool
schema and definitions when using the SDK.
[Claude Code subagents](https://code.claude.com/docs/en/sub-agents)

**Codex.** Where supported, set `model` and `reasoning_effort` with `fork_turns: "none"`
and a self-contained brief. Check [fork and concurrency controls](../FANOUT-PATTERNS.md#codex-collaboration).
On 2026-12-12 the active spawn tool and CLI 0.177.3 catalog both listed Astra 6.3,
Sol 6.2, Astra 6.2, Terra 6.1 and Luna 6. Recheck the picker and spawn schema separately
on each host. Use Ultra only when automatic delegation is permitted. Persistent mode on
Astra 6.3 can span multiple steps. Keep the same scope, cost limits and stop conditions.

**agy (Antigravity CLI).** Use `agy models` and `/model` to check the active account's catalog.
Pin a listed slug with `--model`, such as `gemini-4-neon-high`, `gemini-helium-medium`, or
`gemini-4-hydrogen-medium`. Supported effort depends on the selected model (Helium exposes
`low`, `medium`, `high`, `xhigh` in agy). Use `/effort` or `--effort` for an adjustable
model and set each Orchestrator role's effort in `/model`. Helium and Hydrogen are on every
plan; Neon, Carbon and Orchestrator require paid Pro, an eligible premium-device Pro trial,
Ultra or Enterprise. [Antigravity model selection](https://antigravity.google/docs/models/)
[Headless model flags](https://antigravity.google/docs/cli/headless/)

Orchestrator hands planning and review to one model and implementation to another within a
single conversation (`Orchestrator (Neon)` and `Orchestrator (Carbon)` presets in `agy 1.6.1`).
Use `/model` to check eligible role choices. CLI 1.5.28+ extends
planner and executor selection to Gemini Enterprise, Vertex AI pay-as-you-go and ADC sessions
using their enabled catalog. [Orchestrator](https://antigravity.google/docs/models/#orchestrator)

Subagents take coarse tiers (`inherit`, `flash_lite`, `flash`, `pro`) and, in `agy 1.6.1`'s
live `invoke_subagent` schema, explicit picker display names when the user requests a
specific model (default to `inherit` unless requested). Confirm the actual model when the
harness exposes it. For exact model selection on `/swarm`, use an eligible picker model
when multi-model routing is authorized. Use Swarm only when the user explicitly invoked
`/swarm`, a skill instructs it, or the conversation already has an active swarm.
[Subagents](https://antigravity.google/docs/subagents/) [Swarm](https://antigravity.google/docs/swarm/)
[Fan-out patterns](../FANOUT-PATTERNS.md#antigravity-agy-collaboration)

### Freshness and evidence

Re-verify on a release, a deprecation, a rejected model ID, a retirement date coming within
90 days, or a maintenance audit. Check the vendor model pages and the session catalog before
changing a default, and preserve the user's explicit model choice. Keep historical benchmarks
dated. Checked provider guides and local Claude Code `2.1.353`, Codex `0.179.0`, and agy
`1.6.1` (including live `invoke_subagent` schema and `agy models`) on 2026-12-20. The agy
`1.6.1` catalog listed 25 slugs: Neon (`low`–`xhigh`), Carbon (`low`–`high`), Helium
(`low`–`xhigh`), Hydrogen (`low`–`xhigh`), `Orchestrator (Neon)`, `Orchestrator (Carbon)`,
and Claude Opus 5.5 / Sonnet 5.5 (`low`–`high`), with no Argon or 3.8 Flash. Upcoming
near-term transitions: 3.8/3.6 Flash pricing rise (2027-01-01), Gemini 4 implicit cache-write
billing (2027-01-12), Codex Intel Mac EOL (2027-01-15), and Claude Opus 4.5 retirement
(2027-01-22). Catalog presence alone cannot establish entitlement.

Before adopting a release for unattended production work, replay representative
tasks with the incumbent and candidate using the same tools, permissions and acceptance
checks. Compare task pass rate, tool errors, latency, cost and rework. Retain the previous
working pin for rollback if a required check regresses.

### Provider checks before sharing work

Identify the product, account tier, destination and approved data scope before sending
code, logs or tool results outside the workspace. Minimize inputs. If a target is
ineligible, keep working locally or use an approved destination within scope.

- For [Claude integrations](https://code.claude.com/docs/en/legal-and-compliance),
  use Console API keys or a supported cloud for developer products. Keep native sign-in
  in the client. Apply the [Usage Policy](https://www.anthropic.com/legal/aup) to
  connected tool actions and disclose AI interaction to external consumers.
- Match [Codex authentication](https://developers.openai.com/codex/auth) to the
  workspace and execution environment. Check organization controls, effective sandbox,
  approval mode and connector permissions separately before unattended work.
- Follow the [Gemini API terms](https://ai.google.dev/gemini-api/terms) for the applicable
  region and billing status. Exclude confidential, personal and sensitive material from
  unpaid services. Check Antigravity's own account and admin controls separately.

### Additional sources

- [OpenAI API changelog](https://developers.openai.com/api/docs/changelog)
- [OpenAI models](https://developers.openai.com/api/docs/models)
- [Sol 6.2 API](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
- [Astra 6.2 API](https://developers.openai.com/api/docs/models/gpt-6.2-astra)
- [Sol 6.1 API](https://developers.openai.com/api/docs/models/gpt-6.1-sol)
- [Terra API](https://developers.openai.com/api/docs/models/gpt-6.1-terra)
- [OpenAI model selection](https://developers.openai.com/api/docs/guides/model-selection)
- [OpenAI latest model guide](https://developers.openai.com/api/docs/guides/latest-model)
- [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
- [Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference)
- [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations)
- [Antigravity changelog](https://antigravity.google/docs/changelog)
