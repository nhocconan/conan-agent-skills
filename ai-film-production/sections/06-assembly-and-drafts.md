# 06 — Assembly drafts as data

Apply the corresponding [story, action and release checks](review-chain.md) before advancing this stage.

## 6.1 The edit is a data file
One JSON edit list is the single source of the cut:
- `meta`: fps, sample rate, mix settings, beds, ducks, bed-floor target.
- `masters`: every voice file, with its kind and evidence.
- `music_cues`.
- `shots[]`, one row per shot:
  - `picture` {src, in_f, out_f};
  - `dialogue[]` / `vo[]` clauses {master, src_in, src_out, dest_offset_s, atempo, fades, gain, filter, placement, note};
  - `sfx[]`, music cue, notes.

Rows can be reordered or inserted; later times reflow. One build script renders picture, stems, mix and report; it refuses a missing file or frame range, and voice overlaps.

## 6.2 Per-draft discipline
1. Write the draft brief: base draft and md5, the numbered change list (with evidence paths), deliverables, a ≤10-line report.
2. Back up the edit list and build script (`*.draftNN.*`). Keep every draft's mp4 and report.
3. A hands worker writes a generator (`edit_json_dNN.py`: previous JSON → next JSON, logging every change) and builds.
4. After EVERY render, record in the draft notes: md5, frames, duration; LUFS/TP/LRA; overlaps and silences; the re-measured lip table; each swap's proof.
5. Swap rule: the new row's in/out lies inside the verdict's usable range. The source is the row's own clip. Prove the match by diffing the first, middle and last frames against the source before the swap. A mismatch means skip the swap and report it.
6. When rows change length, re-place later SFX/VO by their own anchors. Never move a lip-synced clause off its mouth.
7. The next judge gets a delta brief (only the changed regions ±2 s). The full-film pass runs once the planned changes are all in.

## 6.3 Draft to owner
Give the owner one path plus one line each: judge score and verdict, advisor score, what changed since the last draft (mapped to their notes), what is pending. Never send a draft below the SKILL.md bar.

## 6.4 Upload master (per platform)
- A separate upload file built from the final draft: e.g. Lanczos upscale to 1440p, light unsharp, high-quality H.264, AAC 320k.
- No loudness change unless the series doctrine says so. Re-measure afterwards.
- Keep the series master as the archive.
