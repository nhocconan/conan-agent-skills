# <JOB> — independent judge (you did not build this)
File(s): <paths + md5>. Brief the builder followed: <path>. Previous verdict(s): <paths>.
Intent (owner's words): <...>. Owner notes to verify, verbatim: <list>.
Check, each PASS/FAIL with timecode or frame:
1. <canon / identity / state-chain items>
2. <intent reads at phone size (392x220)>
3. <motion: holds >0.3 s, warping, clones>
4. <audio: lip onsets vs mouth (measure), tails, clipped words, levels>
5. <seams with neighbours: <paths>>
Bar: <PASS >= n/10 or SHIP rule>. Measure, don't guess; sound on for audio items.
Write <VERDICT.md>: first line "VERDICT: PASS|FAIL n/10" (or "# Gate — PASS|FAIL"), usable range,
numbered smallest fixes. Then <JUDGE-DONE.txt>.

Record input SHA256, actual audio ranges, visual cadence, native frames checked and gaps. Use sections/review-chain.md. For release verify both cut and upload hashes and include them in the report. List all blockers together with timecodes, optional notes separately. End with PASS, FAIL or INCOMPLETE.
