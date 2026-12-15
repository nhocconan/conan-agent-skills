# 00 — Roles, job contract, judges, advisors, reporting

Apply the corresponding [story, action and release checks](review-chain.md) before advancing this stage.

## 0.1 Roles (the overlay maps each role to a concrete model or command; example: lead = Opus or Sonnet, hands = Sonnet, poller = Haiku)
| Role | Does | Never does |
|---|---|---|
| **Lead** | Decides, routes, writes briefs, reads digests, integrates, logs DECISIONS, reports to the owner | Drive browsers, poll, read big files, grade its own builds |
| **Hands worker** | Browser operation, conform/assembly, harvest, publish pack, scripted edits | Accept its own output as final |
| **Poller** (cheapest model or a bash loop) | Wait on files, move files, append logs | Decide |
| **Builder** (often the multimodal model) | Image gen and edit, video comps, scripts drafts, EN adaptation | Judge what it built |
| **Sensory judge** (multimodal, watches AND listens) | Per-take QC, still gates, full-film passes, lip tables, casting picks | Build the thing it judges |
| **Text advisor** (a strong reasoning model) | Story and script review, hard calls, adaptation review | Judge audio or picture alone |

Rules:
- Every spawned worker gets an explicit model. Browser work and polling go to the cheapest model that can do them.
- Builder ≠ judge: a second judge with a fresh context checks every build (still, comp, mix, translation, thumbnail).
- Judges run at the effort the overlay sets (example: HIGH). Fire independent judges in parallel.
- The lead reads ≤5-line digests and grep ≤20 lines. Workers write details to files.

## 0.2 Job contract (every delegated job)
1. **Brief file in.** The brief states the goal and the evidence paths. It also states the owner's intent in words (for example "the hero goes to rest, not out to work"), the canon checks, the output paths, the bar, and the DONE marker. Template: [templates/builder-brief.md](../templates/builder-brief.md), [templates/judge-brief.md](../templates/judge-brief.md).
2. **Output file + DONE marker out.** The verdict file starts with one line: `VERDICT: PASS|FAIL n/10` or `# Gate — PASS|FAIL`. Use a fresh job directory per job.
3. **Chain, don't poll by hand.** A background loop waits for the DONE file, then launches the next job, so one window builds and another judges ([templates/chain.sh](../templates/chain.sh)). Judges and advisors write their own files. Builder writes `DONE.txt`, judge writes `VERDICT.md` then `JUDGE-DONE.txt`, advisor writes `ADVISOR.md` (done when it exists and the process has exited). Advance only when the verdict file's FIRST line is the required PASS (and the score meets the bar); a missing file, FAIL or FIX holds. Independent judges/advisors on the SAME finished file run in parallel; chain in series only when one gate decides whether the next is worth running (chain.sh holds the advisor on a judge FAIL).
4. **Digest.** The lead reads the first lines and the numbered fix list.

## 0.3 Lead checks a verdict before accepting it
- When a verdict is borderline (7–8.5), contradicts another judge, or concerns an owner note, the lead views the evidence: a contact sheet, or ≤6 frames at small size.
- A per-shot PASS that the owner flagged before is re-checked against the owner's words. Pattern: an exit that passed per-shot but read as the wrong direction in context.
- Two judges disagree → measure (frames, audio onsets) and decide on the measurement.

## 0.4 Story and canon decisions (no owner questions)
1. Ask the text advisor and the sensory judge separately, one file each. Add researched sources if the question is factual.
2. The lead rules and writes a DECISIONS entry with the rationale and the superseded rule.
3. The owner is asked only about money, accounts, deletions, publishing, or a channel choice (for example the EN upload route).

## 0.5 Reporting and watchdogs
- Send the owner a short status in the owner's language at least every 15–20 minutes (overlay default) while long jobs run, and at once on any verdict that changes the plan. Long silence is a standing owner complaint.
- Every queue or chain gets a watchdog that alerts on a HOLD/STOP marker or a stall (no file change for over 20–25 min). On a stall, reconcile with the provider (account history, counters) before re-running anything.
- The resume file (`LEAD-STATE`, ≤80 lines) is updated after every dispatch and verdict: rules in force, key files, shot status, running jobs, next step.
- Stop only the processes you started.

## 0.6 Cost routing
- Several cheap takes beat one expensive take, unless the failure is an image-side refusal or a known weak action.
- Every spend line goes in the spend log in the same cycle: tool, shot, settings, cost, md5, later the verdict. For paid lanes, log the quote and the actual charge.
- 0-credit edits are tried before any re-generation whose defect sits in a time range or a small region ([04](04-fix-recipes.md)).
