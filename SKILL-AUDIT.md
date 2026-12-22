# Skill audit log (latest 2026-12-22)

The 2026-10-02 audit follows; later sections are dated below.

Supersedes the 2026-09-15 audit. Scope: all 32 first-party skill entrypoints and the
files they reference, the install/update tooling (`harness.py`, `refsync.py`,
`loadouts/*`), and the validators. Six read-only reviewers covered the skills in parallel;
the orchestrator verified the install path with isolated fixtures and made the edits.
This is a source, fact and behavior review, not proof that any skill works against a live
third-party service.

## Install and update path

Fixtures ran with `HOME=$(mktemp -d)`, `CONAN_AGENT_ENSURE=0`, never against a real
home: fresh `apply --target all --profile core`, `verify`, a second `apply` (idempotent,
no new backups), `auto` with and without a browser, every explicit profile on a fresh
clone, `upgrade` on a copied checkout, dangling and stale links, pre-existing user files,
a same-name collision, and an agy directory holding unlisted entries. 49 checks pass.

Two defects were found and fixed, each with a unittest:

| Defect | Fix |
| --- | --- |
| `harness.py apply --profile auto` (the documented workstation command) linked the skills and then crashed in the audit step looking for `loadouts/auto.txt`; exit 1 on every fresh install | the audit resolves `auto` per target the same way `refsync.py loadout` does |
| A dangling link to a wanted skill (the checkout moved or an old clone was deleted) was treated as a collision and the whole apply was refused | a broken link protects nothing; it is repointed |

Also fixed: `ref-skills/tests/test_prune_dead_hooks.py` was pytest-style and never ran
under `unittest discover` (3 tests, now 11 in that suite); the suite is in the `AGENTS.md`
validation list and CI. `agent-session-backup/scripts/backup.py --help` created a
directory named `--help` and ran a backup into it. Two `.bak-*` files committed on
2026-09-30 are removed and the pattern ignored.

## Wraps and upstream drift

gstack `main` is at 1.91.12.0 (read 2026-10-02). `ship`, `qa` and `qa-only` now carve
their bodies into `sections/*.md` files that the wraps tell the agent to read, and
`upstreams.ini` listed only two of them. `refsync.py ensure` now fetches every section a
fetched `SKILL.md` references; one upstream references but has not published
(`qa-only/sections/browser-setup.md`) is reported, not fatal. Four of five wrap
fingerprints no longer match the vendored or the live upstream; `refsync.py upgrade`
(an authorized update, not run here) re-fetches and asks for `--accept` per wrap.

Every wrap now states that its `../.vendor/...` paths are relative to the skill's real
directory in the checkout, and what to do when a vendored file is absent. `browsing-web`
regained the Chrome-MCP ban its `REF.md` lists as a must-survive override.

## Corrections to shipped content

| Skill | Defect | Correction (source, 2026-10-02) |
| --- | --- | --- |
| secure-code-audit | step 1 named no secret-scan command; `--config auto` sends metrics by default; LLM Top 10 unversioned | gitleaks `git`/`dir --redact`, trufflehog `--no-verification`; `--metrics=off`; OWASP Top 10 for LLM Applications 2025 ids (genai.owasp.org) |
| a11y-audit | 3.3.8 described as "don't block paste"; large text "19px bold" | criterion text (no cognitive-function test without alternative); 18.66px bold |
| web-perf-audit | Next.js `priority` prop | deprecated in Next.js 16 for `preload`; `fetchPriority="high"` (nextjs.org docs) |
| appstore-review-guard | restore blockquote presented as guideline text; Play promo-video tolerances asserted | 3.1.1 quoted verbatim, rejection wording labelled; Play video requirements from answer/9866151, tolerances marked unverified |
| store-screenshots | example forced Kokoro voiceover while docs say silent default; example rendered the 6.5" slot; TTS "~1¢" | silent default; 1320×2868 (6.9"); token pricing from the OpenAI model page, per-preview cost unverified |
| mobile-app-playbook | `Uuid` "stable from Kotlin 2.4"; CMP "fatal-errors" stated as fact; keywords "100" without unit | `Uuid.random()` still Experimental in 2.4.0 (whatsnew24); claim marked unverified; 100 bytes |
| autonomous-loops | section index promised harness content the file no longer has; hook exit-code 2 stated for all events | index row rewritten; blockable events named; `/loop` 7-day expiry and `CLAUDE_CODE_DISABLE_CRON` added (code.claude.com docs) |
| routing.md | `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` precedence incomplete | FORCE-alone and both-set behavior from the sub-agents page; no model ID, price or date changed |
| MANUAL.md | named one model per harness as "the lead" | the active parent session is the lead; model tables live only in routing.md |
| README / MANUAL / ARCHITECTURE / BOOTSTRAP | "verified 2026-09-15" for routing; "TanStack Table v8"; "~74 skills"; impeccable "23 commands"; toolchain versions from 2026-07; model names in an index row | dates match routing.md; TanStack v9 current; count dropped; 24 commands (impeccable 4.1.0); versions re-read from release feeds; model names removed |

Synthetic examples replaced product-specific residue in `metric-integrity`,
`backtest-integrity` and `demo-data-craft`; an employer file name left `AUDIT.md`;
`bug-class-audits` no longer competes with `investigating-bugs` on the same Vietnamese
trigger; `delegate-run` dropped bullets that restated `agent-orchestration`.

## Context budget

`anti-slop-review` grew on 2026-09-29 (formatting-slop, negative-parallelism and
process-stamp rules; a 23 KB sign catalogue as on-demand reference) and failed the
ratchet. The skeleton was trimmed and the ceilings raised deliberately (eager 4800,
on-demand 24600). Twelve other skills grew by 20–350 bytes from the corrections above
and their ceilings were raised to measurement + 5%; three shrank and were ratcheted down.

## Verification and limitations

Validators: `project_rules.py check`, `validate_skills.py` (32 skills, 0 errors,
0 warnings), `context_budget.py --no-ratchet`, and the four unittest suites pass;
`git diff --check` is clean. Facts carry the page they were read from and the date.

Not done: no live store submission, deployment, browser journey, history mining or real
restore. No installer ran; `.vendor/` was not refreshed and no wrap was `--accept`ed.
Model IDs, prices and dates in routing.md were not re-verified (owner did so 2026-09-30).
agy skills directory: Google's Antigravity docs list `~/.gemini/antigravity-cli/skills`
as the CLI's global directory, but a 2026-10-02 probe of agy 1.2.14 (`agy -p` asked to
list its skills) returned every entry of `~/.gemini/config/skills` plus built-ins and
none of the entries present only in `antigravity-cli/skills`. The repo keeps
`~/.gemini/config/skills`; the probe is model self-report, so re-probe on an agy upgrade. The Codex "2% of the
context window" cap does not state its unit. OpenAI's Codex docs now 308-redirect to
`learn.chatgpt.com`; routing.md keeps the original URLs until the redirect proves stable.

## 2026-10-17 — orchestration token review (one project, seven days)

Scope: every Claude Code transcript of one project from 2026-10-10 to 2026-10-17 — 10 lead
sessions and 507 subagents, 60,037 assistant turns — read by a streaming script over the
`usage` fields (input, cache read, cache creation, output per turn; list-price equivalent
from the routing tables). Private script, raw tables and incident references live in
`.agents/token-review-2026-10-17/`. One project, one harness: a measurement of this
operating pattern, not a benchmark of the models.

Totals: 10.37 B cache-read tokens, 314 M cache-creation, 6.7 M output, ≈ $5,100 list price;
cache reads are 80 % of it, so cost tracked context size × calls, not output. Two days
carried 61 % of the turns ($1,300 and $1,800). Ranked causes, each with the rule it changed:

| # | Measured cause | Share | Change |
| --- | --- | --- | --- |
| 1 | Long workers: 223 of 507 subagents passed 80 turns or 150k average context (Sonnet builders averaged 133–187 turns; 0 of 512 spawns set a turn cap, 5 set effort, 137 set no model) | 76 % of worker spend ($3,100 of $4,060) | routing: cap per tier, `maxTurns`/runtime control named, re-brief from the results file; brief: settings travel with the brief |
| 2 | Hardest tier doing runner work: 86 Fable subagents ($1,630, 32 %); 44 Fable reviewers made 1,881 shell calls including 79 test/E2E runs; the largest single review ran 455 turns ($127); 26 routine reviews ran on Fable although the definition says Sonnet | 32 % | routing: work-nature → tier table; a reviewer reads artifacts and runs no suite; 17 % of spend was review on the hardest tier |
| 3 | Lead context: ten Opus leads at 250k–720k average context (budget 120k), 6,517 turns, 4.8 M output tokens; 135 test/E2E commands and 455 log reads in the lead's own context; 197 resumes (median 532 B) beside 512 spawns; 3 agents spawned only to wait | 21 % ($1,070) | tracking: lead runs no gate/suite/browser itself; resume and placeholder waste named with numbers |
| 4 | Expensive tiers on browser/E2E work: 1,579 E2E commands in Sonnet agents, 292 Opus, 169 Fable, 107 Haiku; agents running them cost $1,450 (Opus), $1,340 (Sonnet), $860 (Fable), $9 (Haiku) | — | routing: mechanical-run row with what the cheapest tier did reliably (24 prod checks + 2 gate runs, correct verdicts, $10) and when it escalates |
| 5 | Overlap: 84 `git reset`/`restore --staged` commands untangling foreign staged files (one a step from reverting another agent's commit); 144 revert/restore/checkout commands; 68 `git add -A`/`.`; docs map 5 writers, review index 4, product spec 3; 3 agents referenced the same new migration number; writers blocked on another writer's typecheck | rework, not tokens | DAG: ownership manifest, reserved-resource ledger, commit-by-path, shared typecheck surface; templates carry both |

Not measured: wall-clock, operator interventions, defects caught per tier, and whether any
Haiku verdict was later contradicted (none found in lead text; 27 runs is a small sample).
Token counts are the harness's own usage fields; prices are the routing tables' list rates,
not the account's bill. Context budget: agent-orchestration on-demand ceiling raised for the
table and the ownership protocol; effective-development eager raised for one paragraph;
both recorded in `skill-miner/context-budget.json` in the same commit.
`effective-development` joined the core, codex-dev and agy-dev load-outs because the
quality gate and the runner rule both link to it.

## 2026-11-03 — design-skill trigger review (one project, ~4 days)

Scope: Claude Code transcripts of one project, 3 lead sessions and 132 subagents
(2026-10-31 to 2026-11-03, all that was on disk), scanned for UI-file edits and Skill calls;
private script and per-session table in `.agents/design-review-2026-11-03/`. Codex sessions
were not scanned. Counts, not trends.

| Measured | Result | Change |
| --- | --- | --- |
| Significant UI-editing sessions (≥3 UI files or ≥150 lines) that invoked any design skill before the first UI edit | 0 of 6 (1 invoked `design-qa` after its edits) | `frontend-design` description now fires on any visible change, chrome and small tweaks included, with Vietnamese phrasing; body is a 7-step loop with artifacts |
| Worker briefs that named the design skills ("use if available") | 4 of 6; none loaded one before editing | brief.md: UI acceptance is the loop's evidence, not advice |
| Screenshots in UI sessions / with dark mode | 6 of 11 / 3 of 11 | loop step 4 fixes the set: 1440 and 390, light and dark, open states |
| Detector hook | 335 stop-hook passes, 2 findings (both one `side-tab`) | documented as a source floor; composition goes to `design-qa`'s counted rubric and `layout-probe.js` |

Three docs disagreed on the owner of UI building (MANUAL said impeccable, README said conan
`frontend-design`, design-qa pointed at impeccable). README and MANUAL now name one entry point
and route impeccable by command. Context budget: `frontend-design` and `design-qa` always-on and
on-demand ceilings raised in the same commit for the wider trigger text, the rubric and the probe.
The Codex load-out (`codex-dev`) still omits the design skills; adding one is an operator
decision because that load-out is capped by Codex's description budget.

## 2026-11-05 — full review, usage history, upstream comparison

Scope: all 34 skills (33 after one merge). Six read-only reviewers by skill group and nine
builders with one owner per directory (Sonnet 5.5); one integration review of the combined
diff (Fable 5.1: ACCEPT-WITH-FIXES, 0 P1, 16 P2; 11 fixed, 5 accepted as noted below); lead
Opus 5.5. Private tables, briefs and the history scan scripts live in
`.agents/skill-review-2026-11-05/`.

Reviews raised 145 findings (6 P1). The P1s:

| Defect | Change |
| --- | --- |
| `context_budget.py --no-ratchet` exited 1 at base: three skills over their ceilings, one by 99 KB from a vendored upstream | ceilings set deliberately in the same diff (list below) |
| vendored taste-skill shipped a nested `SKILL.md` with its own frontmatter (a second UI skill one glob away from registering) | renamed `UPSTREAM-SKILL.md` |
| `shipping-changes` (and `investigating-bugs`, `web-qa`, `design-qa` REFs) sent the agent to upstream sections that no longer exist (`refsync.py status`) | re-pointed to the current vendored text; fingerprints left for `refsync.py upgrade --accept` |
| private project names in a public file (`effective-development`) | anonymized; they remain in git history and three commit subjects |
| `agent-orchestration`: one section said clear the lead's context at 300k, two said 120k | 120k, owned by tracking.md |

Usage, from this machine's Claude Code and Codex history (local history starts 2026-10-26:
39 lead sessions, 803 subagent sessions, 27 Codex rollouts, 630 human turns; agy logs are
not parseable): every skill showed some use; the lowest were `backtest-integrity` and
`interactive-course-builder` (one spawn mention each). Leads rarely call the Skill tool
(`agent-orchestration` 9); most use is by path read.

Pain clusters (372 human turns, 16 clusters, 12 verified in context): in six of them the
covering skill existed and was not loaded in the session where the pain happened.

| Cluster (prompts / sessions / projects) | Change |
| --- | --- |
| Agent stops to ask or hands the operator commands after authority was delegated (19 / 8 / 5); `delegate-run` loaded 0 times, `agent-orchestration` 8 | `delegate-run` merged into `agent-orchestration` (operating-contract, two eager lines, its triggers) and retired |
| Covering skill not loaded (runaway processes, slop, instance-not-class fixes, sign-in loops) | skill-routing table in `coding-env-bootstrap/templates/global-instructions.md` |
| Paid third-party jobs: invented caps, retries while a job runs (16 / 5 / 4) | "Paid third-party jobs" in agent-orchestration `sections/cost.md` |
| Lead's own detached job dies unnoticed (9 / 4 / 3) | liveness check in `sections/tracking.md` |
| Unsourced thresholds, limits or causes (6 / 5 / 4) | source-or-"assumed" rule in `senior-operator` |
| Host resource-share caps (4 prompts / 3 projects) | enforced mechanically, checked in the process table (`dev-env-lifecycle`) |

Upstream comparison: mattpocock/skills @4ae2317 (39 skills, MIT). Nothing installed: the
plugin is all-or-nothing, updates itself outside the load-out, collides with `/code-review`,
and its model-invocable skills add ~2.3k chars to Codex's ~8k skill list. Four techniques
ported with attribution: diagnosing-bugs → `investigating-bugs`, tdd → `effective-development`,
grilling → agent-orchestration intake, writing-for-agents → `skill-miner`.

Third-party load-out: of 17 names, `vercel-react-best-practices` is installed (vercel-labs/
agent-skills @1a2c79d, Claude and Codex); `context7` and OpenAI docs stay MCP servers; 14 were
removed (duplicates of repo skills, hooks or global config, or no findable upstream).

Routing: the Claude focused tier is now Haiku 5.5 (released 2026-10-07, effort `low`–`max`,
default `medium`); Haiku 4.5 is legacy (platform.claude.com, read 2026-11-05; IDs in routing.md).

Context budget: ceilings raised deliberately to about measurement + 3 % for growth the
review asked for — `agent-orchestration` (merged delegate-run, paid-job rules), `frontend-design`
on-demand 19,000 → 120,000 B (the vendored taste-skill; its step-1 reads cost about 30k tokens, so
the operator made the gate on demand the same day: new design, UI review, or when asked), `investigating-bugs` and `effective-development`
(ports), `skill-miner`, `secure-code-audit` and `resilient-data-harvest` (content moved to
on-demand files), `browsing-web`, `docs-sync`, `autonomous-loops`. 21 ceilings ratcheted down.

Accepted from the integration review without change: dated measurement notes in
agent-orchestration brief/tracking (no private names); attribution for the grilling port sits
beside the ported text in operating-contract.md.

Not done: stale vendor facts were flagged, not re-verified (store guidelines and slot sizes,
WCAG criterion text, Next.js image props, Playwright versions, the toolchain table, scanner
flags; list in the private results). Wrap drift is not accepted. The global template is edited,
not applied to any harness. Description edits kept every quoted trigger phrase (checked
mechanically) but trigger rates were not measured. Usage covers about ten days on one machine.
`harness.py` still writes `~/.claude/...` and ignores `CLAUDE_CONFIG_DIR` (backup scripts now honor
it); harmless where the account directory links back to `~/.claude`, as it does here.

## Maintenance bar

Keep a skill only when it changes a decision the base agent would otherwise get wrong and
has a distinct trigger boundary. Prefer updating an existing skill to adding a near-duplicate.
Re-verify vendor facts on a release, deprecation, rejected ID or retirement within 90 days.
Run `refsync.py upgrade` within an authorized update and review each wrap preview before
`--accept`; a wrap pointing at a vanished upstream section is wrong, not stale.

## 2026-11-06 — trigger firing and harness fit (34 skills)

Scope: whether skills load when they should in Claude Code 2.1.319 and Codex CLI 0.167.0,
judged by a three-reviewer panel (firing, decision value, portability). Harness facts were
read from the vendor docs on 2026-11-06 (code.claude.com skills/plugin-evals/changelog;
learn.chatgpt.com build-skills; agentskills.io specification).

| Finding | Evidence | Change |
| --- | --- | --- |
| Claude's skill listing sat at its budget (1 % of context); overflow drops the least-used skills' descriptions first | `/context`: Skills 9.9k tokens = 1.0 % | descriptions cut 15.9k → 14.5k chars, trigger clause first (≤ char 217); 8 by-name skills set `name-only` in the settings template |
| Skills fired on clean English tasks but not on complaint or correction phrasing | real-harness eval: 48/64 baseline, real-style prompts 10/24 | descriptions carry the operator's natural trigger phrases. Holdout set written before edits: 20/24 → 22/24 (two runs per case; within noise). On the set the new wording was drawn from: 48/64 → 62/64. Negatives 18/18, near-miss 8/8 |
| Codex load-out was cut to 12 skills on an 8,000-character premise | Codex budget is `skills.max_context_tokens` (2 % of window, ≤ 10,000 tokens); echo probe: 49 entries, none shortened | `codex-dev` carries all 34 first-party skills |
| No check that a description fires or is front-loaded | — | `validate_skills.py` warns on late trigger clause, > 520 chars, unknown keys (error); `skill-miner/trigger_eval.py` + synthetic set, run after description edits (AGENTS.md) |
| Claude Code runs a skill named `verify` before every commit (2.1.286) | changelog | new `verify` skill: repo gates with exit codes (runner in orchestrated runs), residue inventory, replay of the operator's named path |

Content cuts of base-default material (a11y, web-perf, admin-crud, remote-host, senior-operator,
effective-development) removed about 5.8 KB of eager text. Limits: one model (Opus 5.5),
two runs per case, read-only tools in a synthetic fixture repo; Codex firing is not measured
by a runner, only by catalog inspection.

## 2026-11-07 — testing, effective-development and host load (29 files changed, 8 added)

Scope: whether the testing skills stop agents writing low-value tests, narrating comments and
bloated rule files, and whether the e2e guidance matches current practice. Playwright facts
were read from the 1.65.0 package source on 2026-11-07; other sources are dated in the files.

| Finding | Evidence | Change |
| --- | --- | --- |
| The test-slop list reached no agent writing a test: no skill fires on "add a test" (negative case n03), and builder briefs never carried it | `agent-orchestration/sections/brief.md`, trigger set | Tests and Comments lines in the global template; test-diff bullet in briefs; `tests:` line in builder returns |
| Nothing enforced the test or comment rules | — | `effective-development/scripts/slop_audit.py`: 6 high-precision errors and 10 warnings, `--base` judges added lines only; 14 fixture tests in CI |
| No rule decided when a project rule earns a line, so rule files only grew | arXiv 2602.11988: context files cost > 20 % more inference with no general success gain | "Rule hygiene" in PROJECT-RULES; `project_rules.py check` warns over 200 lines / 32 KiB or more than 3 all-caps emphasis tokens |
| No file owned browser-suite design (auth reuse, seeding, selection, flake) | — | new `effective-development/E2E.md` |
| `--only-changed` and empty selections were undocumented | playwright 1.65.0 `runner/index.js`: it follows imports, and a zero-test run under it exits 0 | E2E.md Selection; SETUP-TIME §3 canary covers it |
| Vendored QA/ship/design-review steps write TESTING.md "100% coverage", `CLAUDE.md ## Testing` and ticket/date comments | gstack `qa/sections/test-bootstrap.md:84`, `ship/sections/tests.md:177` | overrides in web-qa, shipping-changes, design-qa |
| Worker counts were literals; "load up to 40 on 32 CPUs" had no answer | 32 CPUs = 16 cores × SMT (+13 % geomean, Phoronix 2025-02-06); make `-l` / parallel `--load` stop at load ≥ CPUs | `effective-development/scripts/host_load.py`: cgroup-aware CPUs, loadavg, PSI, MemAvailable → workers and admit/defer (exit 75); 10 fixture tests |
| Production containers and agent jobs shared CPU and memory at equal weight, no pressure-based OOM | cgroup v2 weights all 100, systemd-oomd absent | `dev-env-lifecycle/scripts/colocate.sh` apply/status/revert: production `MemoryLow`, agent `CPUWeight`/`MemoryHigh`/`MemoryMax`/`TasksMax`, systemd-oomd on `user@.service` |

Limits: no speedup was measured on an application repo. `colocate.sh apply`/`revert` need
root and were reviewed but not executed here. `senior-operator` keeps the comment rule because
the agy target receives no managed global block.

## 2026-11-07 — Codex and agy portability

Interim findings; the follow-up below records repairs and subsequent validation.

The review found executable-workflow gaps despite valid skill metadata. All 34 repository
entrypoints were read for harness assumptions, authority and dependencies; deeper inspection
focused on wrappers, orchestration, installation and verification. This establishes a content
review, not equal effectiveness across models or an industry ranking.

| Finding | Change and evidence |
| --- | --- |
| Shipping required gstack binaries and upstream sections despite a markdown-only install | Native git/gh release path; optional prose references; required gates refreshed after release edits. Independent forward review covered missing `.vendor` and authorized commit/push/draft PR |
| QA loaded Claude startup and could block on missing upstream browser setup | Use portable exploration/reporting with an available approved driver; retain report-only default, reproduction, accessibility and artifacts. Independent forward review covered Playwright with missing setup |
| Hooks and resource controls assumed one harness/host | Claude hook semantics labeled; inspect active tools; use job gates when blocking hooks are unavailable. Linux systemd/cgroup recipe is conditional; other hosts disclose unenforced limits |
| Browser and security-review discovery assumed Claude commands | Active harness inventory and bounded diff-review fallback |
| Codex omitted `verify`; agy omitted nine entries relative to the revised full profile | Both workstation definitions now contain all 34 repository skills plus optional `vercel-react-best-practices`; dry run proposes 1 Codex link and 9 agy links. Global links/settings were not applied |
| Freshness status could silently reuse cached GitHub text | `status` bypasses cache for primary and secondary sources; offline upgrade keeps its existing cache behavior. Isolated regression fails on stale success, passes for changed/unreachable sources, and permits a matching remote |
| Debugging headings disappeared upstream | Optional routing supports old phase headings and current recipes; local diagnosis/proof remains self-contained. Fingerprints were not silently accepted |
| Host-load tests inherited `HOST_SHARE` from the machine | Isolate the variable; original suite had 2 failures, repaired suite passes without changing runtime behavior or expected worker counts |
| Argon access guidance omitted paid Pro and eligible-device trials | Corrected plan access from Google's current models page; API pricing and account entitlement remain separate |

Codex smoke evidence: one ephemeral read-only CLI run in an empty Git fixture loaded
`web-qa`, `design-qa`, `a11y-audit` and `web-perf-audit`. It reported missing application
evidence and no established product pass or defect. This tests discovery and restraint
on one prompt; it does not test a running browser, every trigger, or real application fixes.

Sources consulted for the portability decisions: [OpenAI skills](https://developers.openai.com/codex/skills),
[Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents),
[Antigravity skills](https://antigravity.google/docs/skills/),
[Antigravity CLI](https://antigravity.google/docs/cli/reference/),
[Antigravity model access](https://antigravity.google/docs/models), and the
[Agent Skills specification](https://agentskills.io/specification).
Domain spot checks matched the current [OWASP list](https://top10.owasp.org/2025/),
[WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Web Vitals thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds),
and [Apple preview rule 2.3.4](https://developer.apple.com/app-store/review/guidelines/).
These spot checks do not refresh every vendor claim in supporting references.

Validation: 157 unit tests across six suites; project-rule, skill-structure, context-budget
and diff checks pass. Four eager ceilings were deliberately raised by a combined 1,050
bytes for executable fallbacks; descriptions are unchanged, so trigger wording was not
re-evaluated. Working logs and transcripts stay in ignored `.agents/`.

Remaining limits: live AGY discovery/task execution and full Codex trigger/behavior
coverage are unmeasured. Fresh remote status detects six changed gstack source documents
across five wrappers; this review repairs known portability/routing defects without accepting
the complete upstream diffs or running installers. Model prices, store submission details,
scanner flags and all other dated vendor facts are not certified current by this audit.
The repository profiles need an authorized loadout apply before the newly listed skills
appear in the installed catalogs. No commit or push was requested or performed.

## 2026-11-07 — repairs and installed-harness acceptance

The follow-up repairs the interim gaps above and applies the workstation profiles.
All three profiles contain 34 repository skills plus the optional React skill, with
zero pending links. Codex and agy profile verification passes. AGY now receives the
shared generated global rules and Context7 configuration; no global tool-permission
bypass was added.

Six changed gstack documents across five wrappers were reviewed at
[`5862765a20cd751b73e54fe85ffebd9e4da01e30`](https://github.com/garrytan/gstack/commit/5862765a20cd751b73e54fe85ffebd9e4da01e30).
Install sources and the vendor cache use that commit; separate tracking sources
retain live drift detection. Native git/gh/browser paths replace unavailable helper
runtimes. Pinned upgrades explicitly retain their pin until a candidate is reviewed
and the coordinated source pins are updated.

A final live check caught gstack retiring `investigate` by snapshot
`6cf00aee9c0fdedc722f35c1f0032c3db9404104`. The local debugging skill now owns
its diagnosis/proof procedure and five pattern probes. Its dead runtime/fetch
dependency is removed; source hashes, attribution and retirement evidence remain
in [historical provenance](investigating-bugs/PROVENANCE.md). Other active tracked
Markdown remained unchanged; a retained vendor snapshot is not presented as live
support for the retired skill.

Vendor corrections cover Apple/Play submission rules, screenshot and video sizes,
billing reconciliation, ad-consent scope, Android vitals, scanner commands/network
behavior and Next.js image loading. Apple's [transparency report](https://www.apple.com/legal/app-store/transparency/2025/)
replaces the false claim that no rejection counts are published. The Apple preview
example now uses five capture scenes, zero generated cards, and a 16-second silent
timeline; [2.3.4](https://developer.apple.com/app-store/review/guidelines/) permits app
captures and overlays. Backtest guidance distinguishes causal warm-up from
[full-sample preprocessing leakage](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage).
Routing specifications/prices were re-checked against current vendor documentation.

`trigger_eval.py` now supports all three installed CLIs, successful read/completion
tracking, denied-run handling, scoped public-Markdown grants for AGY, process-group
cleanup and reports without raw prompts/tool output. Regression checks caught the
Claude text-result metadata crash, failed reads passing negative cases, private
symlink grants, and rejection of valid trusted checkout ancestors.

The final synthetic corpus has 38 positive scenarios covering all 34 repository
skills and 10 negatives, each run twice in selection-only mode. Independent review
corrected labels that contradicted the test/date/UI-copy rules; those requests remain
positive checks. Pure Sharpe definitions remain negative, and the backtest description
now excludes them. The React-concept negative explicitly permits only the external
React reference; raw loads and unexpected skills remain reported. No blanket external
or repository-skill exclusion is used. The CLI enforces the existing 85% recall floor
and requires every negative to pass; `--min-recall 1` selects a stricter positive gate.

| Harness | Positive routing hits | Negatives accepted | Acceptance |
| --- | --- | --- | --- |
| Codex | 76/76 (100%) | 20/20 | Pass |
| agy | 70/76 (92.1%) | 20/20 | Pass |
| Claude | 68/76 (89.5%) | 20/20 | Pass |

Every repository skill name was loaded in each harness. Actual model identity was
stream-reported for Claude and agy; Codex's requested model remains unverified.
The App Store and backtest bodies changed during evaluation; their affected positive
cases and the Sharpe negative were re-run against stable final sources, passing
4/4 positives and 2/2 negatives per harness. The later debugging retirement received
another affected-only check: 4/4 positives and 2/2 negatives per harness. Unaffected
misses are retained: Claude has one read failure
and seven non-loads; agy has six non-loads. Earlier execution-mode/oracle variants
are retained privately and are not presented as comparable before/after scores.

All 172 unit tests and the 10 required repository gates pass. Fixture workspaces and
evaluation processes were cleaned up; working evidence stays in ignored `.agents/`.
These are routing and repository checks, not proof of equal implementation quality,
live store acceptance, scanner compatibility or every OS/tool/version combination.
No commit or push was requested or performed.

## 2026-11-11 — model releases and currency pass (34 skills, 46 files changed)

Trigger: Claude Fable 5.2 (released 2026-11-09) and Gemini 4 Carbon (GA 2026-11-10).
Seven read-only workers checked vendor and standards pages fetched that day; the lead
judged each finding against its quoted primary source, and four workers applied the
accepted ones.

| Area | Findings accepted | Main corrections |
| --- | --- | --- |
| Routing policy | 3 vendor sections | Fable 5.2 replaces 5.1 (5.1 legacy); Carbon added as agy hardest-judgment tier with Argon fallback; agy 1.5.5 catalog; Claude Code effort defaults; OpenAI table unchanged |
| Agent infrastructure | 20 of 23 | `/goal` evaluator replaces the self-attested completion phrase; no-op thinking-budget key removed from the settings template; non-existent `/handoff` and `/pickup` commands; local scheduling and the 30-day transcript cleanup for mining and backup; depth/concurrency behaviour; agy loading row |
| Web quality | 13 of 14 | Supply-chain install controls, scanner provenance, ASVS and agentic-list pointers; missing WCAG 2.2 AA items and two imprecise criteria; a theme init-script that failed in the page; `networkidle` wait |
| Mobile | 18 of 19 | Guideline 2.5.19 renumbering; a URL recipe that failed as written; 16 KB page size, Play Billing Library floor, age-rating and iPhone Duo dates; TTS model removal date |
| Process and data | 11 of 11 | TypeScript 7 `tsc`/`tsc6`; Stryker subcommand; Wikipedia and arXiv source drift; a misattributed em-dash figure; systemd 257 floor; trial-count rule for backtests |

Not changed: two vendored upstreams reported newer than their 2026-11-07 review (`design-qa`,
`shipping-changes`); an Apple guideline code with no primary source. The settings template's
global `effortLevel` moved from `high` to `medium` on the operator's decision. Thirteen size ceilings were raised by 46–1,800 B for the added
text. No frontmatter description changed, so no trigger eval was run. Limits: vendor pages
were read, no model call tested Carbon entitlement or any worker tier; the agy
`invoke_subagent` tier names and several Codex config keys have no public documentation.
No commit or push was requested or performed.

## 2026-11-13 — Gemini 4 Hydrogen, Orchestrator and agy 1.5.7 routing pass

Trigger: Gemini 4 Hydrogen (GA 2026-11-12), Antigravity Orchestrator, `/swarm` preview, and
Antigravity CLI 1.5.7 (2026-11-12). Primary Gemini API (`ai.google.dev`) and Antigravity
(`antigravity.google`) pages were fetched on 2026-11-13 alongside live `agy 1.5.7` catalog
and tool-schema checks (`agy models`, `invoke_subagent`, `define_subagent`, `swarm`).

| File | Finding | Change |
| --- | --- | --- |
| `agent-orchestration/sections/routing.md` | Hydrogen (GA 2026-11-12, flat `$1.50 → $7.50`, `low`/`medium`/`high` default/`xhigh`, 64K non-streaming hop, Free API tier, all-plan agy access) and Orchestrator (`Carbon` on Ultra, `Argon` on Pro/Ultra, fixed effort) were absent; bounded-builder and focused tiers still pointed at 3.8 Flash; 2026-11-11 backlog left Flash/3.1 Pro limits and `thinking_budget` unconfirmed | Hydrogen added to Gemini tables and assigned to agy bounded-builder (`high` default), scoped-specialist (`medium`) and focused (`low`) tiers, with `xhigh` escalation and Carbon (Ultra/Enterprise/ADC) → Argon → Hydrogen `xhigh` for hardest judgment; Orchestrator, `/swarm` model pinning, 2.5 Pro 2026-12-01 auto-route, Flash/3.1 Pro row limits, and Gemini 4 `thinking_budget` deprecation recorded |
| `agent-orchestration/FANOUT-PATTERNS.md` | `invoke_subagent` example wrapped calls in an obsolete `Subagents` array and used lowercase `enable_*` keys; `/swarm` board/model/workspace mechanics and custom `.agents/agents/*.md` rules were undocumented | Updated to the live 1.5.7 flat `invoke_subagent` call and `EnableWriteTools`/`EnableMCPTools`/`EnableSubagentTools` schema; added `/swarm` `add`/`model`/`waiting` mechanics and single-session Orchestrator distinction |
| `autonomous-loops/sections/harness-mechanics.md` | `agy 1.5.7` changed unset sessions (including headless `-p`) from `default` to `auto` mode where available | Added explicit `--mode` requirement on `agy -p` within existing byte ceiling |
| `skill-miner/validate_skills.py`, `tests/test_validate_skills.py` | `MODEL_ID_RE` matched digit-prefixed Gemini IDs only, missing `agy` Orchestrator IDs | Extended regex and added isolated containment regression test (seen failing first; 39 tests pass in `test_validate_skills.py`) |

Context budget: `agent-orchestration` `on_demand` ceiling raised `66,800 → 70,600 B` for the
Gemini 4 Hydrogen, Orchestrator and `/swarm` additions; `always_on` and `eager` totals are
unchanged across all 34 skills, so no trigger eval was run. Limits: vendor docs and live
`agy 1.5.7` schemas/catalogs were verified, but no paid worker spawn probed per-plan
entitlement, and the exact model IDs behind `invoke_subagent` coarse tiers (`flash_lite`,
`flash`, `pro`) remain undocumented. No installer, commit or push ran.

## 2026-11-18 — 35-skill catalog and model routing review

Session metadata confirmed GPT-6.2 Astra for the lead and three workers. The review covered
all 35 skill entrypoints. The [routing policy](agent-orchestration/sections/routing.md)
records the dated vendor sources, plan restrictions, and differences between API support,
CLI catalogs and the active worker tool. The bootstrap regression test checks that the
unattended Codex profile selects the model named in the hardest-judgment column.

Checked all six REF manifests against their upstream documents. Updated the shared gstack
pin, Chrome guidance index and landing-page guide. The motion guide retains its last
available revision. Two optional gstack section files remain unpublished. Local browser
and design procedures cover their roles. The six vendored taste-skill references now
total 116,436 bytes at 2.5.1. The frontend on-demand ceiling increased from 120,000
to 140,400 bytes for that reference update.

Catalog corrections cover backup session selection, headless profile selection, sortable
table semantics and accessibility audit criteria. The history scanner now commits the cutoff from the digest that was reviewed. Backup and scanner regression checks used synthetic histories. Comparative task performance across the three harnesses and paid
Antigravity account entitlements remain unmeasured.

## 2026-11-24 — web-perf-audit full-stack delivery, agy 1.5.15 parity and 35-skill audit

Scope: all 35 skill entrypoints, supporting sections, docs and validators against live
`agy 1.5.15` (`agy --version`, `agy models`, `agy --help`, `agy changelog`, live tool schemas
and official Antigravity subagents/swarm/CLI docs checked 2026-11-24).

| Area | Finding | Change |
| --- | --- | --- |
| `web-perf-audit` | 41-line stub lacked origin/reverse-proxy compression, zero-stale-deploy caching, Early Hints/font/CSS critical path, dynamic `<Link>` prefetch storms, server/DB waterfalls, `Server-Timing`, real-RTT benchmarks and CI budget/header gates; absent from `global-instructions.md` routing table | Expanded `SKILL.md` with a section index and two on-demand sections (`sections/delivery-and-caching.md`, `sections/app-waterfalls-and-budgets.md`) written vendor-neutral first (works without any CDN; Cloudflare Free isolated as an optional section); added routing line in `coding-env-bootstrap/templates/global-instructions.md` and updated `README.md` / `MANUAL.md` |
| `agent-orchestration` (`agy 1.5.15`) | `routing.md` cited `agy 1.5.12` and stale fixed-effort Orchestrator text (1.5.14/1.5.15 added configurable Planner/Executor models and effort, default `high`; 1.5.13 added Neon under `AGY_ADC_AUTH`/gateways and user-initiated `/swarm` gate); `FANOUT-PATTERNS.md` cited `1.5.7`, omitted `run_workflow` (GA `1.5.9`, trailing `return` `1.5.14`), `image-generator`, CLI `/browser` nuance, `1.5.5` worktree copies, `/swarm board` Overview (`1.5.14`), and headless/TUI flags; `tracking.md` named only Claude `/clear` | Updated `sections/routing.md`, `FANOUT-PATTERNS.md` and `sections/tracking.md` to live `agy 1.5.15` behavior and official docs (checked 2026-11-24); documented `run_workflow` primitives, `/swarm` strict user-initiation gate and all-plans preview status, and idle subagent completion delivery |
| Cross-harness `agy` & repo hygiene | `autonomous-loops` omitted `agy` `schedule`/`/schedule`, `manage_task` cancellation and `hooks.json` process-group kill (`1.5.14`); `browsing-web` omitted `agy` `/browser`; `BOOTSTRAP.md` / `MANUAL.md` used `--target both`, omitted `agy` checks/plugins and still listed retired `investigating-bugs` as a gstack wrap; `skill-miner` omitted `agy` coverage-gap note and `agy plugin validate`; `web-platform-baseline/sections/refresh.md` cited `upstreams.ini` erroneously; `ref-skills/SKILL.md` left `ARCHITECTURE.md` unlinked and `ARCHITECTURE.md` said "Two numbers" / "other 22"; 6 stale Oct-28 `.upstream-preview*.md` files sat on disk | Updated each file, linked `ref-skills/ARCHITECTURE.md`, removed the 6 stale `.upstream-preview*.md` files (including orphan `investigating-bugs/.upstream-preview.md`), and refreshed this audit header |

Context budget: ceilings raised deliberately in `skill-miner/context-budget.json` in the
same diff (`web-perf-audit` eager 3,750→5,250, on_demand 0→19,100; `agent-orchestration`
on_demand 73,100→78,500; `autonomous-loops` eager 6,100→6,200, on_demand 3,550→4,600;
`coding-env-bootstrap` on_demand 37,550→38,500; `ref-skills` on_demand 3,300→8,200 after
linking `ARCHITECTURE.md`; `skill-miner` eager 10,950→11,300). No frontmatter `description`
changed (all 35 `always_on` sizes unchanged), so `trigger_eval.py` was not re-run.

Limits and open items: `refsync.py status --target all` reports upstream drift since
2026-11-18 on the 4 gstack wraps (`browsing-web`, `design-qa`, `shipping-changes`, `web-qa`);
left un-upgraded (no `refsync.py upgrade` or `harness.py apply` ran; global template edits
are not yet applied to `~/.claude`/`~/.codex`/`~/.gemini`). Two minor Claude-specific phrases
remain in always-on descriptions (`web-qa` `/code-review`, `autonomous-loops` `/loop`) to
avoid unverified trigger drift without a live `trigger_eval.py` run. No commit or push ran.

## 2026-12-20 — 39-skill SOTA refresh, upstream wrap repins, and multi-harness history mining

Scope: all 39 skills, scripts, tests, upstream wraps and top-level docs audited against
live CLIs (Claude Code `2.1.353`, Codex `0.179.0`, agy `1.6.1` with 25-slug catalog and
live `invoke_subagent` schema), December 2026 vendor releases, and an authorized full-window
history scan (`mine_history.py --full`: 1,633 files scanned across Claude Code, Codex
active/archived, and agy; 698 non-scratchpad human prompts; 271 real corrections; 138
auto-memory files; coverage gaps: Cowork macOS stores absent on Linux, 22
`agy_incomplete_transcripts`).

| Area | Finding | Change |
| --- | --- | --- |
| Models & CLIs (`agent-orchestration`, `autonomous-loops`, `coding-env-bootstrap`) | `routing.md` predated Gemini Helium GA (`2026-12-18`), treated Argon (rerouted `2026-12-15`) as future, and cited older CLIs (`2.1.346`, `0.177.3`, `1.5.29`); `FANOUT-PATTERNS.md` and `harness-mechanics.md` omitted `agy 1.6.0–1.6.1` (`agy agentview`, `agy server`/`/detach`, Agent Plugins 1.1.0, portable `hooks.json`) and Codex `0.175–0.179` (`codex exec --cloud`, Intel Mac EOL `2027-01-15`) | Updated `routing.md`, `FANOUT-PATTERNS.md`, `harness-mechanics.md`, `BOOTSTRAP.md` to verified `2026-12-20` state; documented upcoming Jan 2027 transitions (Flash pricing `2027-01-01`, Gemini 4 cache-write `2027-01-12`, Codex Intel Mac EOL `2027-01-15`, Opus 4.5 retirement `2027-01-22`) |
| Context-budget overages & eager bloat | `agent-orchestration.eager` (5,316 > 4,800 B) and `ai-film-production.on_demand` (56,528 > 52,000 B) failed `context_budget.py --no-ratchet`; `skill-miner`, `interactive-course-builder`, and `store-screenshots` had large eager `SKILL.md` files | Moved `Multi-reviewer handoff` to `agent-orchestration/sections/quality-gate.md` (eager → <4.2 KB); folded `ai-film-production/sections/review-chain.md` into stages 01/05/08 and linked `fleet-verification.md` (on_demand → <52 KB); carved `skill-miner/sections/scanner-pipeline.md`; trimmed eager bloat in `interactive-course-builder` and `store-screenshots`; lowered 6 ceilings and adjusted deliberate SOTA/history ceilings in `context-budget.json` |
| Upstream wraps (`ref-skills`, `frontend-design`) | `gstack` wraps drifted since `2026-12-07` (`6c9ffa55` → `ec10f546`); vendored `taste-skill` drifted `2.5.1` → `2.6.0` (`7de35f0a`); `impeccable` drifted `4.13.2` → `4.13.16` | Verified all depended-on anchors intact and repinned `browsing-web`, `design-qa`, `shipping-changes`, `web-qa` + `upstreams.ini` to `ec10f546`; refreshed vendored `taste-skill` to `2.6.0` and updated `taste-gate.md` links/rules + `gemini-frontend-design` precedence; left global `npx impeccable` untouched (out of repo scope) |
| Cross-project history mining (≥2 independent projects) | Recurring procedural gaps across ≥2 independent projects: (1) `;`-chained commit/release builds & non-rolling deploys & GH Actions handoffs; (2) mock E2E green vs broken live prod & test-residue/operator-account pollution; (3) clipped tooltips/tables & downscaled collision misses; (4) tight paid caps, API vs CLI blind judging, opaque quota waits, advisor over-escalation; (5) throwaway scripts, single idempotent blocked-op scripts, finishing all authorized phases | Folded into `shipping-changes`, `web-qa`, `design-qa`, `agent-orchestration/sections/{operating-contract,cost,routing}.md`; fixed `skill-miner/mine_history.py` filtering of orchestrator-injected CLI worker briefs (with unit test); logged accepted/rejected proposals privately in ignored `skill-miner/state/PROPOSALS.md` (watermark left uncommitted due to 22 `agy_incomplete_transcripts`) |
| Script bugs & imminent 2027 breakages | `store-screenshots/store_frames.py` crashed on Linux (macOS-only font path), `preview_core.py` lacked `python3 -m piper` and hardcoded the retiring OpenAI REST TTS model (`2027-01-06`); `interactive-course-builder` hardcoded `"2026"`; `agent-session-backup/scripts/backup.py` copied symlinked `*.jsonl`/`local_*.json` and lacked `--dry-run`; `ai-film-production/templates/chain.sh` required `zsh` and polled forever without timeout; `design-qa/scripts/layout-probe.js` flagged `>2` heights vs rubric `>1` | Fixed all six scripts (added regression tests in `agent-session-backup` and `skill-miner`), added Android/Play verification recipes in `appstore-review-guard`, causality prefix-truncation check in `backtest-integrity`, TOC in `browsing-web/sections/headless-server.md`, harness note in `verify`, deduplicated `agentic-sdlc-audit` vs `bug-class-audits`, fixed CWD-relative script paths, and synced `README.md`, `MANUAL.md`, `ref-skills` docs |

Limits and open items: no frontmatter `description` changed (all 39 `always_on` sizes
unchanged), so `trigger_eval.py` was not re-run. Global user directories (`~/.claude`,
`~/.codex`, `~/.gemini`) and global `npx impeccable` (`4.13.2` → `4.13.16`) were not
mutated; run `refsync.py upgrade` or `harness.py apply` separately when ready to update
machine-level installations. No commit or push ran.

## 2026-12-22 — Claude Opus 5.6 and Sonnet 5.6 routing update

Trigger: Claude Opus 5.6 and Sonnet 5.6 (released 2026-12-21). Scope: vendor-dependent
content that changed since the 2026-12-20 pass. The other skills were searched for stale model
names, versions and prompt rules that conflict with the 5.6 guides, and were not re-reviewed.

| Area | Finding | Change |
| --- | --- | --- |
| Claude routing | Lead and builder rows named 5.5 | 5.6 rows with 5.5 kept for rollback; Sonnet 5.6 API default `medium`; 5.6 breaking changes; when to stay on 5.5; classifier fallback; Opus 4.5 replacement |
| OpenAI routing | Prices and featured models unchanged | Added the 2026-12-23 Codex switch off GPT-5.6 Sol and Terra, the 2027-01-14 shutdown of older GPT-4-series API models, and the access limits on OpenAI's cyber and Voyager models |
| Gemini routing | No Gemini API release after Helium (2026-12-18) | Corrected the agy slug count from 25 to 23 |
| Codex Security | Pinned at `0.10.0`; `0.15.1` defaults to an older Sol at `xhigh` | Pin and Node floor updated; model and effort now set explicitly; new dependency, patch and PR options need a user request |
| Trigger evaluator | Default model was Opus 5.5 | Default is Opus 5.6; earlier recorded results are not directly comparable |

Budget ceilings raised on `on_demand`: `agent-orchestration` 80,500→82,500 for the 5.6
migration notes, `secure-code-audit` 10,300→10,600, and `appstore-review-guard` 28,500→31,000
for the 2026-12-20 checklist additions, which had already exceeded it.

Limits: Codex Security `0.15.1` passed registry signature checks and an offline dry run on a
synthetic repository; no paid scan ran. No 5.5-versus-5.6 replay or trigger evaluation ran.
No frontmatter `description` changed. Open item: Claude Code now ignores the top-level
`effortLevel` in user settings for 5.5 and later models, so the value in
`claude-settings.core.json` has no effect there; `medium` is already their default. Machine-level installs were not touched; the local `cs`
is still `0.10.0`, so its preflight fails until the operator upgrades it.
