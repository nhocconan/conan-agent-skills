# 05 — QC and review

## 5.1 Automated pre-checks (before any judge listens)
- Transcript diff: transcribe the take's or line's audio (Whisper/Chirp/Scribe, word timestamps) and diff it against the manifest. Invented or dropped words = reject.
- `ffprobe` frames/fps/duration; freeze scan (frame-diff MAD; a hold over 0.3 s is flagged); RMS envelope; silences.

## 5.2 Per-take QC brief (auto-launched when a take lands)
Contents ([templates/judge-brief.md](../templates/judge-brief.md)): the take plus its start and end stills; the owner's intent line and any owner note, verbatim; canon checks; neighbour frames for the seams; the manifest line to be laid back.

Verdict, first line `VERDICT: PASS|FAIL n/10`, then: stills match; identity; shot canon; intent read (does the viewer understand the purpose?); motion (holds over 0.3 s); usable frame range; mouth-open windows per clause; model-audio notes; a prompt-effect map (which clauses worked).

## 5.3 Gates
- **Stills:** scene-logic items PASS/FAIL each ([generation (o).2](generation.md)) and score ≥ 8.5. Check both frames independently.
- **Take:** see the numeric bars in SKILL.md. Two-pass playback with sound: (1) canon, background, audio; (2) mouth vs voice.
- **Comps and edits:** a different judge from the builder. Diff outside the region; phone-size sheet.
- **Seams:** every KEEPER is checked against both neighbours (state chain, axis, light, audio).

## 5.4 Full-film passes (every draft before the owner)
One judge, 100% of the exact export, with:
- **Chronological state-chain pass:** every cut vs the state chain (teleports, regrowth, presence before cause).
- **Lip table re-measured** on the render (flag delta outside 0 to +0.10 s, tail > 0.20 s, missing measurements, internal pauses).
- **Owner-note checklist:** each note from the last review gets PASS/FAIL + timecode + evidence.
- **Phone pass:** whole film at 1× at ≈392×220 with sound; log jerks, loudness jumps, odd silences, unreadable details.
- **Silent-viewer pass:** sound off. Can the target viewer (overlay default; example: a 4–8-year-old) tell what happened at each key beat (cause → effect, the lesson's visual proof)? Name a 0-credit fix for each miss: hold, punch-in, insert.
- **Composite motion:** static or composite shots judged in motion; a "slideshow feel" is a blocking FAIL.
- **Contact & frame step:** step native-resolution frames through cuts, blinks, grips, handoffs and lifts (`approach → contact → weight transfer → release`); count hands/props including corners and check occlusion, grounded feet, matte edges, flicker and reused layers.
- **Audio & dialogue:** listen on headphones and a small speaker when available; verify sustained whistles, ambience and action sounds against contact frames; reference [Netflix animation dubbing guidelines](https://partnerhelp.netflixstudios.com/hc/en-us/articles/10258372720147-Dubbing-Creative-Guidelines-Animation-Anime) for dialogue performance.
- **Coverage proof:** watch and listen end to end on the actual release or a verified gapless set; log ranges, sampling, audio coverage, interruptions and recover any missing spans before sign-off (decoding every frame ≠ viewing every frame; sampled pass is triage only).
- **Text rule:** on-screen text follows the language rule; no partial text pops.

Collect the full multi-department issue list (time range, expected state, evidence, severity, owner, retest) before re-rendering. Then the text advisor reviews story, lessons and pacing against the owner notes and the judge's report. Ship to the owner only at the SKILL.md bar.

## 5.5 Owner-note loop
1. Map each owner note: the judge finds the timecode and frames and measures it, and gives a root cause and a 0-credit option if there is one.
2. Fix in priority order: blocking story/logic, then lip, then polish. Use the route tree ([02](02-route-decision.md)).
3. The next full-film brief lists every note verbatim. A note is closed only by a PASS with a timecode.
4. When a per-shot PASS later fails in context, write the lesson into the brief template.

## 5.6 Score language
Judges give `n/10` plus a verdict word: SHIP-TO-OWNER / FIX for the full film; PASS/FAIL for takes and gates. A score without the verdict word and a numbered fix list is incomplete.
