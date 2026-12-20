---
name: verify
description: >-
  Use when the user asks to commit, or on "verify", "check trước khi commit". Runs the
  repo's own gates with exit codes, checks for residue, replays a named flow, blocks the
  commit on any failure.
---

# Verify before commit

Pre-commit check of the working tree. It does not push, bump versions or write
changelogs; that is [shipping-changes](../shipping-changes/SKILL.md). Docs- or
tests-only changes need only the gates that touch them. Automatic pre-commit triggering
applies only where the harness wires it (e.g. Claude Code ≥ 2.1.286); on Codex and agy,
invoke `verify` explicitly before committing.

1. **Run the repo's own gates.** Find them in `AGENTS.md`/`CLAUDE.md`, package scripts,
   `Makefile` or CI config; run every required one and `git diff --check`. Capture each exit
   code before filtering output ([shipping-changes](../shipping-changes/SKILL.md) rule 4).
   In orchestrated runs a runner executes gates and the lead reads exit codes from its
   results file ([tracking](../agent-orchestration/sections/tracking.md)); reuse a green run
   on the exact same tree/env ([effective-development](../effective-development/SKILL.md#reuse-valid-evidence)).
2. **Inventory residue.** List started processes, ports and temp files with pid/port; tear
   down only finished items ([dev-env-lifecycle](../dev-env-lifecycle/SKILL.md)).
3. **Replay flow and check domain proof.** Run any operator-named flow on the running build
   (else write `not replayed`). Confirm domain proof exists for the touched behavior
   ([VERIFICATION-EVIDENCE](../effective-development/VERIFICATION-EVIDENCE.md)).
4. **Report one line per gate**: `<command> EXIT=<n>`, verified vs inferred. Any failing,
   skipped or unrun required gate blocks the commit — never commit around it or bypass hooks.
