## Verify progress across workers and hosts

For a status request, answer with the last verified milestone, its time, and what is
still outstanding. Check the same host, workspace, run ID and input revision as the
original dispatch. A local checkout cannot establish the state of a remote worker.

1. Find the dispatch acknowledgement and job handle. Without one, check the queue
   or scheduler before launching again. A proposed handoff may never have started.
2. Read current state independently of the worker's summary. Compare a completed
   step, output count or artifact digest with the last observation. Distinguish
   queued, waiting for input, computing, stalled, failed and complete.
3. Include the timestamp and evidence. Use CLAIMED for an uncorroborated report,
   VERIFIED for the specific state observed, and REFUTED when a direct check
   contradicts the claim. If access fails, give the last known state and its age.
4. Continue within the existing order. A status question alone leaves the job running.

| Claim | Independent check | Common false positive |
| --- | --- | --- |
| Build advancing | New completed target for this revision | Live process printing retries |
| File delivered | Destination hash and required content | Stale file from an earlier attempt |
| Release live | Target environment serves the expected revision | Local commit or queued deployment |
| Batch settled | Provider job ID, terminal state and reconciled usage | Client timeout after submission |

### Detect stalls

Before dispatch, record the success condition, proof for each milestone, expected
quiet intervals, deadline and recovery owner. For long jobs without a project cadence,
check every 15 minutes and investigate 30 minutes without progress. Account for
documented silent phases. Confirm with a second signal such as queue position, an
approval prompt or an exit status. Report the last advance and any missed deadline.

Separate OBSERVED facts from a HYPOTHESIS. Name the check that could disprove it.
Mark it SUPPORTED after a discriminating check and ROOT CAUSE only when the evidence
explains the failure and rules out competing explanations.

### Survive a disconnected supervisor

For authorized work that must outlive the session, use a durable scheduler or bounded
driver. Verify that it exists on the execution host. Record the handle, stop command,
deadline and cleanup owner. Without a durable runner, describe the checkpoint and the
limit on unattended execution.

- Persist the run ID, inputs, step, attempt count, completion predicate and evidence
  atomically. Allow one owner per step. Advance last-success only on validated progress.
- On restart, reconcile pending writes and check for an existing worker. Validate the
  artifact against the current inputs before skipping a step. Resume from the first
  incomplete step. Never replay a charge or publication on an ambiguous timeout.
- Bound each attempt. Retry transient errors at most twice with new evidence. Stop
  earlier on a permanent error or the same failure twice. Mark the item BLOCKED with
  the reason, preserve partial results and continue independent work.
