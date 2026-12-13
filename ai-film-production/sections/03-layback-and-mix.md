# 03 — Lip-sync lay-back and mix

## 3.1 Measured onset method (voice must not lead the mouth)
1. **Lip table.** Before placing any line, the sensory judge measures, per clause, the mouth-open onset and close frames from crops at the edit fps. Times are shot-local at the row's in/out. Never place a line from rough numbers in verdict prose.
2. **Place by measurement.** Clause voice onset = the first 10 ms window above about −42 dBFS, measured on the processed clip (after gain/filters). That onset goes on the mouth-open frame. When a row's in point changes, rebase every onset.
3. **Re-measure the render.** After each build, measure the rendered dialogue stem again: row, mouth on, voice on, delta, mouth end, tail. Targets: delta (voice onset minus mouth onset) between 0 and +0.10 s, aim ≤ 0.02 s; tail ≤ 0.20 s. A second judge measures independently and checks missing measurements and internal pauses; builders often mark the end at an internal pause.

## 3.2 Fitting a line
- Split the master at breaths so each clause lands on its own mouth window. Leave the breath silence at the split.
- Tempo: `atempo` 0.80–1.15 only (flag lines near 0.80). Fades 6 ms in / 12 ms out. Never cut a clause while it is still loud; extend `src_out` by ~0.05 s.
- Mouth closed for PART of a clause (e.g. 0.6 s hold mid-line): first measure whether the voice can move. Slide the onset to the first open-mouth frame, or re-split at the nearest breath and shift the tail. If a hold > 0.3 s has no fit, trim to the good range and cover the rest with an L-cut or an action cut. Only if no usable range carries the line is it a generation fail (→ [02](02-route-decision.md)).
- Mouth never opens for a clause → cut the shot just after the last good clause and run the rest as an off-screen L-cut over the listener's shot. A voice crosses a cut only where that is designed.
- Wrong speaker's mouth moving → re-lay to the right shot, or crop/cut so the moving mouth is off screen.
- Cartoon animals: get mouth motion right at generation; lip-sync tools refuse or fail on non-human faces.

## 3.3 Lay-back mechanics
- Decode every master once to 48 kHz WAV and cut clauses from the WAV (`atrim`, then `atempo`).
- Mix on a silent base: `anullsrc` + `adelay` per clause + `amix=duration=first:normalize=0`. Without the base, every clause shifts by the first clause's offset. Verify onsets ±20 ms.
- Remove the model audio from dialogue shots. You can still mine it deliberately for SFX or ambience (fire, thud, giggle).
- Never trim from lay-back flags alone. Measure the WAV speech end and leave a 0.15–0.25 s closure margin.

## 3.4 Mix rules
- **Loudness:** two-pass EBU R128 to the series target from the overlay, true-peak limited. No overall raise to fix a quiet feeling; contrast is the tool.
- **Re-measure every filtered line.** A filter chain (EQ + compressor + echo) without makeup gain can drop a line ~10 dB under its neighbours. Compare each line's active RMS to its neighbours after any filter change.
- **Silence vs quiet:** flag unintended silence below −50 dBFS for more than 0.5 s separately from quiet beds below −40 dBFS for more than 1 s. Where a bed is quiet and it is not a designed hush, lift ONLY the ambience/music bed to about −32…−35 dBFS. Never raise the master.
- **Slams:** when a cut jumps more than about +15 dB, add a 150–300 ms bed pre-swell so the hit lands as an accent.
- **Ducks:** music ducks under dialogue (~−11 dB), deeper under proverb/quote lines (~−15 dB) with a beat of silence before them.
- **SFX:** place by measurement (contact frame; the file's onset offset). Shift SFX when frames are added before them. Never invent an asset that isn't there.
- **Per render:** check 0 voiced overlaps, silences over 0.5 s, LUFS/TP/LRA and decoded export lag against the stem; record them in the draft notes.

## 3.5 Banned
Freeze-frame or `tpad` fills; blind trims; whole-film re-mixes without re-measuring; shipping a line nobody listened to in context.
