#!/usr/bin/env bash
# Wait for a builder's DONE marker, then launch an independent judge, then an advisor; print digests.
# Usage: run in background; set OUT (and optional WAIT_MAX_SECS, default 7200) and fill launch_judge / launch_advisor from the project overlay.
# Use a FRESH job dir: builder writes DONE.txt, judge writes VERDICT.md then JUDGE-DONE.txt, advisor writes ADVISOR.md.
# Advances only when VERDICT.md's FIRST line is `VERDICT: PASS ...` (or `# Gate — PASS`), and its n/10 >= MIN_SCORE
# when present (default 0). A missing file, FAIL or FIX holds with exit 7; timeout exits 9.
set -euo pipefail
OUT=${OUT:?job dir}
launch_judge() { echo "FILL: overlay judge command; brief: $OUT/JUDGE-BRIEF.md"; return 1; }
launch_advisor() { echo "FILL: overlay advisor command; task: $OUT/ADVISOR-TASK.txt"; return 1; }
MIN_SCORE=${MIN_SCORE:-0}
WAIT_MAX_SECS=${WAIT_MAX_SECS:-7200}
POLL_SECS=${POLL_SECS:-30}

wait_for() {
  local target="$1" elapsed=0
  while [ ! -f "$target" ]; do
    if [ "$elapsed" -ge "$WAIT_MAX_SECS" ]; then
      echo "TIMEOUT_WAITING_FOR: $target (${elapsed}s)" >&2
      return 9
    fi
    sleep "$POLL_SECS"
    elapsed=$((elapsed + POLL_SECS))
  done
}

if [ -e "$OUT/JUDGE-DONE.txt" ] || [ -e "$OUT/VERDICT.md" ] || [ -e "$OUT/ADVISOR.md" ]; then
  echo STALE_JOB_DIR
  exit 2
fi
wait_for "$OUT/DONE.txt" || exit $?
launch_judge || exit 8
wait_for "$OUT/JUDGE-DONE.txt" || exit $?
L=$(head -n1 "$OUT/VERDICT.md" 2>/dev/null || true)
S=$(printf '%s\n' "$L" | sed -nE 's#^VERDICT: PASS[^0-9]*([0-9.]+)/10.*#\1#p')
if ! printf '%s\n' "$L" | grep -Eq '^(VERDICT: PASS|# Gate — PASS)' \
   || { [ -n "$S" ] && ! awk "BEGIN{exit !($S >= $MIN_SCORE)}"; }; then
  echo HOLD_JUDGE_NOT_PASS
  head -3 "$OUT/VERDICT.md" 2>/dev/null || true
  exit 7
fi
launch_advisor > "$OUT/advisor.log" 2>&1
[ -f "$OUT/ADVISOR.md" ] || { echo HOLD_NO_ADVISOR_FILE; exit 7; }
head -3 "$OUT/VERDICT.md"
head -3 "$OUT/ADVISOR.md"
