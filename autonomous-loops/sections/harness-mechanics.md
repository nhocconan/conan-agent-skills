## Harness mechanics

Check harness interfaces; historical commands are not portable APIs.

1. Check the target CLI's help. Local flags verified 2026-12-20:
   - Claude Code `2.1.353` supports `--max-budget-usd` for API calls in print mode.
   - Codex `0.179.0` supports `exec --sandbox read-only` and `--output-schema` (legacy
     `codex cloud` and `codex apply` were removed in `0.175.0`; use `codex exec --cloud`).
     Validate the result against the job's acceptance check even when the schema passes.
   - agy `1.6.1` supports `-p`, `--sandbox`, `--json-schema` and `--output-format json`.
     Set `--mode` and a positive `--print-timeout` explicitly. Zero waits indefinitely.
     `agy server` and `/detach` (`1.6.0+`) keep active turns running across SSH drops.
2. Check the execution host, identity, skill paths and persistence. Claude Code
   [session schedules](https://code.claude.com/docs/en/scheduled-tasks) run while
   active. Resume can restore eligible tasks. Recurring tasks expire after 30 days
   from 2.1.330, with older seven-day schedules retaining their limit.
   For independent execution choose a cloud task, Desktop task or CI with access
   to the required files.
   In **agy** (`1.6.1`, checked 2026-12-20), the built-in `schedule` tool (and `/schedule`)
   registers either a one-shot timer (`DurationSeconds`, optional `TimerCondition` for early
   cancellation on a matching message) or a 5-field `CronExpression` (`MaxIterations`,
   `ExactTiming` — jittered by default when false — and `IsDaemon` only for an independent
   standing cron that should keep firing after the current task finishes); cancel active
   schedules via `manage_task`, and never use shell `sleep` as a timer. Verify persistence
   across CLI restarts before relying on an in-harness daemon instead of system cron/CI.
   For `agy` command hooks (`1.6.1` supports Agent Plugins 1.1.0 and portable `hooks.json`
   for `SessionStart`, `PreToolUse`, `PostToolUse`, `Stop`, `UserPromptSubmit`, validated
   by `agy plugin validate`), timeouts and cancellations kill the hook's full process group
   on Linux/macOS.
   Claude hooks: exit 2 blocks on PreToolUse, UserPromptSubmit, Stop, SubagentStop,
   PostToolBatch, PreCompact, TaskCreated/Completed (full table in the hooks docs); not
   on PostToolUse, Notification, PermissionRequest. Scheduler kill switch:
   `CLAUDE_CODE_DISABLE_CRON=1` (docs read 2026-11-11).
3. Configure supported time/iteration/cost limits, overlap protection, error
   reporting, and a kill switch. Test a forced failure in an isolated environment,
   including a duplicate trigger, expired budget and stop during a running job.
   The gate must exit non-zero to the scheduler; logging failure is insufficient.
4. Record the actual command/configuration and version in the project loop spec.
   Never claim installation or scheduling from a drafted command.
5. Separate observation from external writes: posting a comment is a write.
   Use only the authority supplied for this recurring job; prior
   read-only runs grant no permission to merge, message, or deploy.

Use `agent-orchestration/sections/routing.md` for routing and lead ownership.
For a local cron/launchd job, record owner, schedule, logs, environment, overlap
lock, and the exact removal command. Disabling a trigger may not stop a running
job; verify both when asked to stop.
