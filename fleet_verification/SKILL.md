# Fleet Verification — how the supervisor tracks work and verifies results

Owner order 2026-12-10, after the 2026-12-09 relay failures (a dead Chrome test reported as "running"; a harvest stall misdiagnosed and left ~7 hours). Research basis: `~/workspace/research_notes/agent-fleet-verification-mechanisms-20261209-2314/report.md` (Duglas verification layer; Anthropic long-running-agent harness; Nelson dead-man's switch; Adroit repair loop). This skill is the operative form of the "Verification & progress law" section in `~/AGENTS.md`. When a lane's local rules conflict with this skill on reporting/verification, this skill wins.

## 1. Status vocabulary — CLAIMED / VERIFIED / REFUTED

- A worker/lane message is a **CLAIM**, never evidence. An agent's own text is never the evidence for its own status.
- **VERIFIED** = a direct world-state read taken by someone other than the claimant, at a stated timestamp: a run-log line, the process table, a browser tab list/state read, a file's hash/size/mtime, an API/dashboard read-back, a git log entry.
- **REFUTED** = the verification read contradicts the claim. Report it as refuted, with the contradicting read.
- The supervisor presents a status to the owner as fact only when VERIFIED. Otherwise it says CLAIMED and names what would verify it.

Claim → verification read (examples):
- "generation running" → tab list + tile state + the run log's last line, read now.
- "file delivered" → the file exists, size/hash matches the claim.
- "posted/published" → the platform URL loads and shows the item.
- "balance/credits X" → a live API/dashboard read, not a book estimate.

## 2. Acceptance contract before long work

Before a long job starts, its brief names: the success predicates, and for each milestone the exact artifact that proves it (log file + line pattern, output file + hash, tab state, API object). Items start unproven; only evidence flips them. A milestone does not exist until its artifact exists.

## 3. Progress, not liveness — dead-man's switch

- A job marked running must keep producing progress artifacts (run-log lines, output files, commits). A live process is NOT progress.
- No progress artifact for >30 min while claiming running = **STALL**.
- Watchdog cron `lane-progress-watchdog` (every 15 min, owned by the task-orphan-sweep goal) scans artifact timestamps for every running-claimed job, confirms a suspected stall with a second independent read, and reports it with the evidence (last progress time, last artifact).
- The worker bumps its run log on every completed step — the log is the heartbeat.

## 4. Failure ladder — never silent idle

On a blocker, in order:
1. **Classify**: transient / stuck / irrecoverable — before any retry.
2. **Retry at most twice**, each attempt fed the verifier's actual error (never a blind repeat).
3. The same failure signature twice = **BLOCKED**: write the diagnosis, dead-letter the item, and **continue other ready work**.
4. Halting a whole lane at the first blocker, or lying idle until the owner notices, are both violations.

## 5. Root-cause labels

Every diagnosis carries one label:
- **OBSERVED** — directly read from the world.
- **HYPOTHESIS** — untested; must name its discriminating test.
- **SUPPORTED** — a discriminating test passed.
- **ROOT CAUSE** — proven.

Nothing below SUPPORTED may be reported to the owner as the cause. (Case law: "the Mac screen locked because the owner slept" was a HYPOTHESIS reported as fact — pmset showed displaysleep=0 and another lane was driving the same browser all night.)

## 6. Driver loops — how long work stays alive (added 2026-12-10)

Conversational agents only run during their turn. "Next step dispatched" written in prose is fire-and-forget: no ack, no queue entry, no timer — the named failure is **Ghost Delegation** (parent closes, subtask orphaned, no error fires, nothing restarts it). Research basis: `~/workspace/research_notes/agent-fleet-idle-stall-fix-20261210-0242/report.md`.

Long jobs run under a **non-LLM driver loop**, never under chat turns:

- A dumb script (tmux window, cron, or launchd) cycles over a **state file** listing the remaining steps in order; each step names its completion artifact (file + hash, verdict file, commit).
- The driver checks **done by artifact existence** — never by agent say-so.
- Step's agent dead and artifact missing → the driver relaunches that step with its verbatim brief.
- Artifact present → the driver closes the step and dispatches the next.
- A step failing 3 attempts → dead-letter: `BLOCKED` + reason written into the state file, and the loop continues or stops loudly — never silently.
- `last-success` is touched **only** on real progress (an artifact landing), so the watchdog's stall detection reads the driver's own heartbeat.
- Bounds are mandatory: max attempts per step, timeouts per agent run. An unbounded auto-restart loop is an anti-pattern (it burns quota in crash loops).
- Chat (lane or main) is for milestone reports only. A conversational supervisor is a single point of failure and is never the engine of a long job.

First production use: EP5's resident loop (`ep5-d/tmp/run2056/LOOP-STATE.json` + driver window in tmux), ordered 2026-12-10 09:41 ICT.

## 7. Supervisor's pre-report checklist

Before relaying any lane status to the owner:
1. What is the claim, exactly?
2. What world-state read verifies it — and did I (or an independent checker) take that read, at what time?
3. If unverified: report it as CLAIMED, or take the read first (it usually takes seconds).
4. If refuted: say so, with the contradicting read.
5. Is any running-claimed job past its progress threshold? If yes, that stall is part of the report.
