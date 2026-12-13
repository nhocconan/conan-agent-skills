#!/bin/zsh
# Wait for a builder's DONE marker, then launch an independent judge, then an advisor; print digests.
# Usage: run in background; set OUT and fill launch_judge / launch_advisor from the project overlay (judge/advisor commands).
# Use a FRESH job dir: builder writes DONE.txt, judge writes VERDICT.md then JUDGE-DONE.txt, advisor writes ADVISOR.md.
# Advances only when VERDICT.md's FIRST line is `VERDICT: PASS ...` (or `# Gate — PASS`), and its n/10 >= MIN_SCORE
# when present (default 0). A missing file, FAIL or FIX holds with exit 7.
OUT=${OUT:?job dir}
launch_judge() { echo "FILL: overlay judge command; brief: $OUT/JUDGE-BRIEF.md"; return 1; }
launch_advisor() { echo "FILL: overlay advisor command; task: $OUT/ADVISOR-TASK.txt"; return 1; }
MIN_SCORE=${MIN_SCORE:-0}
[ -e $OUT/JUDGE-DONE.txt -o -e $OUT/VERDICT.md -o -e $OUT/ADVISOR.md ] && { echo STALE_JOB_DIR; exit 2; }
until [ -f $OUT/DONE.txt ]; do sleep 30; done
launch_judge || exit 8
until [ -f $OUT/JUDGE-DONE.txt ]; do sleep 30; done
L=$(head -n1 $OUT/VERDICT.md 2>/dev/null)
S=$(print -r -- "$L" | sed -nE 's#^VERDICT: PASS[^0-9]*([0-9.]+)/10.*#\1#p')
print -r -- "$L" | grep -Eq '^(VERDICT: PASS|# Gate — PASS)' && { [ -z "$S" ] || awk "BEGIN{exit !($S >= $MIN_SCORE)}"; } \
  || { echo HOLD_JUDGE_NOT_PASS; head -3 $OUT/VERDICT.md 2>/dev/null; exit 7; }
launch_advisor > $OUT/advisor.log 2>&1
[ -f $OUT/ADVISOR.md ] || { echo HOLD_NO_ADVISOR_FILE; exit 7; }
head -3 $OUT/VERDICT.md; head -3 $OUT/ADVISOR.md
