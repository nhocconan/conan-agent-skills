# 08 — Thumbnail, publish pack, retrospective

## 8.1 Thumbnail standard
- One hero, large and mid-action, with a strong expression.
- The key prop as a visual element. The antagonist or conflict in frame.
- Warm cinematic light with clear contrast.
- A huge, legible title in the series font and colours (bilingual title/subtitle is an overlay default).
- Spoiler-free: no end-state reveal.
- Canon exact: counts, colours, eyes.

Process:
1. The builder makes 3–4 options (text-free art plus layout).
2. An independent judge ranks them at 320×180 (click appeal, hero, prop, conflict, light, cleanliness, canon, diacritics at 2× zoom). PASS at the overlay's first-round bar.
3. Polish the winner per the judge's smallest fixes.
4. Re-gate: ≥ 9.0, and it must beat the previous winner.

Overlay default: one thumbnail per language upload (title language first). PNG under 2 MB.

## 8.2 Publish pack (prepared, never uploaded without the owner)
- Final draft path, md5, duration, LUFS/TP.
- Upload master (1440p) built and re-measured.
- Subtitles per language as separate tracks: text from the manifest, checked against what is actually spoken (STT), diacritics verified, ≤ 42 chars per line, ≤ 2 lines, no cue over the end card, no cue duplicating burned-in text.
- Metadata:
  - titles per language;
  - a description with a summary, the lessons, the sourced proverbs, the source/credits block and the list of softened changes (if the series requires it);
  - chapters per act from the edit list (first at 0:00, each ≥ 10 s);
  - tags.
- Owner-to-choose notes: audience setting (e.g. made for kids), the synthetic-content disclosure, playlist, and the second-language route.
- A checklist file with every item [x]/[ ] plus its evidence path. Give the owner one message: the paths, plus the questions that are theirs.
- Archive each candidate separately and keep the last approved master intact. Compare source manifests by shot/mix to confirm selected overrides reached the timeline, record output hashes, version, frame count, duration and subtitle checks, and verify package checksums after final packaging. Any changed master invalidates prior sign-off and requires a new full review naming the current hashes.
- Release: send the double-passed draft for owner viewing. Record explicit release approval, channel, language route and settings before upload. After upload, log the live URL and verify playback and captions read-only.

## 8.3 Platform loudness
Keep the series loudness doctrine. Platform normalisation only turns loud masters down, so a quieter series master plays slightly under the platform reference; acceptable when the doctrine favours dynamics. Log the decision.

## 8.4 Retrospective (after publish; before the next episode)
Run four miners in parallel (hands workers). Each writes one file:
1. **Owner feedback:** human-typed messages and decision-log entries: standing rules, quality themes with root cause and fix, repeated issues with the earliest prevention rule.
2. **Techniques:** every fix and build method with recipe, parameters, verifier and file pointer.
3. **Generation ops:** route tree with real examples, failure catalogue, prompt templates with verdicts, costs, pass rates.
4. **Skill audit:** stale rules, gaps, structure problems a less capable lead would trip on.

Then the lead updates:
- this skill, generically;
- the project overlay/playbook, with commands, accounts by role, voices and constants;
- the reusable tools folder.
Keep a diff copy of the skill change in the project. A fresh worker then answers sample scenarios using only the skill, to prove it is usable.
