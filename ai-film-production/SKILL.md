---
name: ai-film-production
description: >-
  Use when producing an AI film with dialogue, fixing lip-sync, or reviewing the
  final cut. Triggers include “lay back the locked voice”, “làm phim AI”, “lồng
  tiếng nhân vật” and “sửa khớp miệng”. Covers Seedance, Flow and Omni.
---

# AI film production

Before spending, confirm authorization and a cost cap. Read the applicable procedures
before their gates. Carry each required check into the shot brief.

| Stage | Required procedure |
| --- | --- |
| Planning, animatic, reference frames, dialogue and final mix | [Measurement and framing (k–n)](sections/measurement.md) |
| Tool selection and Flow setup | [Toolbox and automation](sections/toolbox.md) |
| Before each round and each still or take | [Vendor guide, scene logic and provenance (o)](sections/generation.md) |
| Shot design, retries, parallel QC and handoff | [Short clips, continuity, escalation and case cards (p)](sections/continuity.md) |

## PRE-PRODUCTION GATE

Before any spend (incl. ladder test):

1. Map relevant **Adopt** tools in **TOOLBOX** to steps; check project `DECISIONS` for mandates/bans.
2. Verify live credit/pool balances cover shot count + escalation headroom.
3. Lock canon stills, voices, canonical lines manifest (single source for gen and QC briefs) and prompt template version. For code titles, apply Remotion skills and inspect type at delivery size.

Log checks and verification before spending.

## (a) Lay-back dialogue formula

Seedance re-synthesizes `@Audio` speech (~15-20% drift either way).

1. Attach canon character + scene refs and `@Audio1`; generate with audio on, keep raw takes.
2. Listen to the **model track** and extract its RMS envelope; mark clause onsets/ends, pauses and invented speech.
3. Compare **locked vs model bursts** first. Trim locked lead-in silence (0.06 s shifts onset after stretch). If locked TTS merges clauses the model splits, insert ~0.45 s silence at a low-RMS trough **back-to-front** so earlier offsets hold.
4. Split locked audio at breaths, place at onsets, fit with mild FFmpeg `atempo` (**0.80-1.15**; >1.15 rushes; pilots 0.82-1.11). No scripted `tpad`/freeze.
5. Mute model audio, verify decoded WAV duration/RMS, check with sound for closed/hidden-mouth speech, clipped endings and silent mouthing before mixing SFX/music.

For cartoon animals, nail mouth motion at gen (`sync.so` refused non-human faces; LatentSync, MuseTalk, Wav2Lip failed).

## (b) Tier ladder and per-shot escalation

Test one representative shot cheapest -> most expensive with fixed prompt, refs, line, resolution and duration. Select models by **exact label match** (never prefix); verify model + counter pre-submit. Lay back and judge all takes at one bar; label reused baselines.

An N=1 ladder checks **capability and price**, not bulk pass rate: it picks the **starting tier** to validate on Scene 1 (5-8 shots). If Scene 1 passes <50%, promote tier or revise prompt pre-Scene 2.

Allow **one paid take per tier per shot** in production/fixes. If a glaring model defect survives 0-credit edits, escalate one passing rung. Never blind-reroll one tier (2 Mini = 3,258 = 1 Flash > Fast); retry same tier only for proven input/driver bugs (missing ref, bad upload), never over-performance.

## (c) Small batches for production and fixes

Never bulk-generate pre-QC. Run **one scene (~5-8 dialogue shots)** -> lay back -> assemble -> judge **100% of batch** with sound -> log lessons -> adjust prompt/tier -> next scene. Catch patterns within **<=8 paid takes** (incl. retakes); split longer scenes.

At **<50% pass**, STOP and fix the recipe. Repairs use the same gate: exhaust/judge **0-credit edits** before escalating; judge 100% of the group and close its round report before the next. Never sample or skip auto-"clean" clips.

## (d) Round reports and the learning law

Open with: shot IDs, **root-cause split** (model take vs lay-back/edit: verify bursts pre-retake), changed variable (tier, prompt version, edit) and measurable delta. Skip rounds without measurable delta.

Close with: attempted IDs/takes, credits by tier (edits 0), **PASS before -> after on same shots/bar**, remaining defects, next action. Log project specifics in formula/log and promote reusable rules here, citing both. **No round N+1 paid takes with pending verdicts or unwritten lessons.** Unwritten lessons count as unlearned.

## (e) Prompt locking

Check provider docs pre-batch — mandatory form in (o).1 (vendor's current official guide, re-checked every round start, guide + date named in the brief); lock a dated, sourced template in the formula. Freeze its version ID in the manifest before take 1 and tag every take (no mid-round drift or unchanged rerolls). [Seedance guide](https://docs.byteplus.com/en/docs/modelark/seedance-2-0-prompt-guide) · [ElevenLabs refs](https://elevenlabs.io/docs/eleven-api/guides/how-to/image-and-video/references)

> Match [speaker] to @Image1 (3-4 anchors) in [set] matching @Image2 (one clause). Locked camera; [speaker]'s face unobstructed pre-speech. [Speaker] speaks [language], lip-sync matching @Audio1: "[line]". Audio @Audio1 plays as uploaded start to end; do not modify, replace, repeat or add speech. Only [speaker]'s lips move; head/body still, others' mouths closed. After last word, close mouth and stay still/silent to cut. Avoid: extra/repeated speech, silent mouthing, music, on-screen text, plain studio backdrop.

Keep direction ~30-80 words (5 s). Quote line **once**; strip SFX/ambience/music tokens (post only); one short targeted `Avoid:` line; stage speaker visible pre-speech (no emerging mid-line).

## (f) Banned techniques

- **Freeze-frame fills** (manual or scripted `tpad`/clone): holds >0.3 s read as glitches (worst in rain/open mouth).
- **Blind flag-based trims:** never cut from lay-back flags alone (chops words). Measure WAV speech end, leave 0.15-0.25 s closure margin, verify decoded audio + RMS. If `adelay`/`apad` corrupts timestamps (`ffprobe` audio ~0.008 s -> silent drop on trim), decode to WAV -> trim WAV -> remux fresh timestamps. Escalate if trimming harms performance.
- **Blind same-tier rerolls**, **whole-film burns**, **QC sampling/auto-clean skipping**, **shipping known/unreviewed defects**.

## (g) Acceptable-bar QC and full-film viewer pass

**Pass bar:** canon character + scene background; mouth moves with speech; sync close enough a child misses small offsets (~±0.10-0.25 s breath lead-in, clean closure; static smiles, sighs, sneezes or <=0.35 s mouth settle with no new syllables pass).

**Hard FAIL:** silent multi-syllable mouthing **>~0.4 s**; closed/hidden-mouth speech; wrong/broken character or missing bg (grey void); freezes >0.3 s or jump cuts; clipped words, broken splices, mute audio. Fix small offsets in lay-back; reserve retakes for glaring defects.

**Method:** Route watching/listening to a multimodal sensory judge with access to both audio and video (see `agent-orchestration` routing); code models handle code/text. Build QC briefs from lines manifest (never memory); check audible speech vs locked file. Judge **100% of batch shots** via 2-pass sound playback (pass 1 canon/bg/audio; pass 2 mouth vs voice) + 6-12 fps RMS/frame-diff contact sheets, `ffprobe` and raw-take checks on borderline clips.

**Pre-delivery:** Watch/listen **100% of exact export** (dialogue, plates, silent-shot VOs, titles/end cards, runtime); diff timecoded defects vs prior cut (resolved/remaining/new) until **zero known defects**.

## (h) Credit discipline

Log per take: round, shot, prompt version, tier, `counterBefore->After`, price, charge, verdict. Reconcile timeouts via API + counter pre-retry (timeouts can charge; validation/moderation refusals did not; shared counters lag 1-2 ticks). Total takes x price/tier (edits 0) across **all phases** (pilot, ladder, prod, fixes) vs premium pricing.

Set a monthly budget. Verify live prices for duration/resolution.

## (i) ElevenLabs operating notes

- **Short audio:** `@Audio` <1.8 s fails uncharged; pad upload copy **to >=2.1 s total** (not +2.1 s), keep original for lay-back.
- **Moderation:** Audio can false-flag; re-render allowed text in locked voice, listen, retry.
- **Harvest/timeouts:** Match prompt, tier, gen ID in History (never newest tile). On hang/timeout/`NOT_FOUND`, check generations API + balance pre-retry.
- **Voices:** Design `eleven_ttv_v4`, save `POST /v1/text-to-voice` (others 404); render lines `eleven_v3`, clean punctuation.
- **Seedream:** Refused 5-6 refs (use ref-strips); inspect corners for invented ID text and canon colors.
- **Balance:** "X left" = `floor(shared / price)` -> balance in `[X*P, (X+1)*P)`.

## (j) Continuous operation

Run a ~30-min watchdog on logs, files and workers. After >45 min stalled, reconcile in-flight jobs via API + counter, restart from resume point, report. Surface verdicts and WIP cuts internally with QC status to keep review -> fix -> review active within spend gates; **never deliver to owner/client pre-100% full-film QC**.
