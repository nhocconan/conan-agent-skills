---
name: ai-film-production
description: >-
  Use when producing an AI film with dialogue, fixing lip-sync, or reviewing the
  final cut. Triggers include “lay back the locked voice”, “làm phim AI”, “lồng
  tiếng nhân vật” and “sửa khớp miệng”. Covers Seedance, Flow and Omni.
---

# AI film production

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

Allow **one paid take per tier per shot** in production/fixes. If a glaring model defect survives 0-credit edits, escalate one passing rung (Film 1: Mini -> Fast -> 2.5 Flash; 2.5 exceptional; plain 2.0 failed 1-2). Never blind-reroll one tier (2 Mini = 3,258 = 1 Flash > Fast); retry same tier only for proven input/driver bugs (missing ref, bad upload), never over-performance.

## (c) Small batches for production and fixes

Never bulk-generate pre-QC. Run **one scene (~5-8 dialogue shots)** -> lay back -> assemble -> judge **100% of batch** with sound -> log lessons -> adjust prompt/tier -> next scene. Catch patterns within **<=8 paid takes** (incl. retakes); split longer scenes.

At **<50% pass**, STOP and fix the recipe. Repairs use the same gate: exhaust/judge **0-credit edits** before escalating; judge 100% of the group and close its round report before the next. Never sample or skip auto-"clean" clips.

## (d) Round reports and the learning law

Open with: shot IDs, **root-cause split** (model take vs lay-back/edit: verify bursts pre-retake), changed variable (tier, prompt version, edit) and measurable delta. Skip rounds without measurable delta.

Close with: attempted IDs/takes, credits by tier (edits 0), **PASS before -> after on same shots/bar**, remaining defects, next action. Log project specifics in formula/log and promote reusable rules here, citing both. **No round N+1 paid takes with pending verdicts or unwritten lessons.** Unwritten lessons count as unlearned.

## (e) Prompt locking

Check provider docs pre-batch; lock a dated, sourced template in the formula. Freeze its version ID in the manifest before take 1 and tag every take (no mid-round drift or unchanged rerolls). [Seedance guide](https://docs.byteplus.com/en/docs/modelark/seedance-2-0-prompt-guide) · [ElevenLabs refs](https://elevenlabs.io/docs/eleven-api/guides/how-to/image-and-video/references)

> Match [speaker] to @Image1 (3-4 anchors) in [set] matching @Image2 (one clause). Locked camera; [speaker]'s face unobstructed pre-speech. [Speaker] speaks [language], lip-sync matching @Audio1: "[line]". Audio @Audio1 plays as uploaded start to end; do not modify, replace, repeat or add speech. Only [speaker]'s lips move; head/body still, others' mouths closed. After last word, close mouth and stay still/silent to cut. Avoid: extra/repeated speech, silent mouthing, music, on-screen text, plain studio backdrop.

Keep direction ~30-80 words (5 s). Quote line **once**; strip SFX/ambience/music tokens (post only); one short targeted `Avoid:` line; stage speaker visible pre-speech (no emerging mid-line).

## (f) Banned techniques

- **Freeze-frame fills** (manual or scripted `tpad`/clone): holds >0.3 s read as glitches (worst in rain/open mouth).
- **Blind flag-based trims:** never cut from lay-back flags alone (chops words). Measure WAV speech end, leave 0.15-0.25 s closure margin, verify decoded audio + RMS. If `adelay`/`apad` corrupts timestamps (`ffprobe` audio ~0.008 s -> silent drop on trim), decode to WAV -> trim WAV -> remux fresh timestamps. Escalate if trimming harms performance.
- **Blind same-tier rerolls**, **whole-film burns**, **QC sampling/auto-clean skipping**, **shipping known/unreviewed defects**.

## (g) Acceptable-bar QC and full-film viewer pass

**Pass bar:** canon character + scene background; mouth moves with speech; sync close enough a child misses small offsets (~±0.10-0.25 s breath lead-in, clean closure; static smiles, sighs, sneezes or <=0.35 s mouth settle with no new syllables pass).

**Hard FAIL:** silent multi-syllable mouthing **>~0.4 s**; closed/hidden-mouth speech; wrong/broken character or missing bg (grey void); freezes >0.3 s or jump cuts; clipped words, broken splices, mute audio. Fix small offsets in lay-back; reserve retakes for glaring defects.

**Method:** Route watching/listening to a multimodal sensory judge (e.g. **agy Gemini Neon**, high/xHigh; see `agent-orchestration` routing); code models handle code/text. Build QC briefs from lines manifest (never memory); check audible speech vs locked file. Judge **100% of batch shots** via 2-pass sound playback (pass 1 canon/bg/audio; pass 2 mouth vs voice) + 6-12 fps RMS/frame-diff contact sheets, `ffprobe` and raw-take checks on borderline clips.

**Pre-delivery:** Watch/listen **100% of exact export** (dialogue, plates, silent-shot VOs, titles/end cards, runtime); diff timecoded defects vs prior cut (resolved/remaining/new) until **zero known defects**.

## (h) Credit discipline

Log per take: round, shot, prompt version, tier, `counterBefore->After`, price, charge, verdict. Reconcile timeouts via API + counter pre-retry (timeouts can charge; validation/moderation refusals did not; shared counters lag 1-2 ticks). Total takes x price/tier (edits 0) across **all phases** (pilot, ladder, prod, fixes) vs premium pricing.

Budget per monthly slate (Film 1: ~1.8M EL cr/mo for several films; ~452K all-2.5 ceiling, not target). Verify live prices for duration/resolution.

## (i) ElevenLabs operating notes

- **Short audio:** `@Audio` <1.8 s fails uncharged; pad upload copy **to >=2.1 s total** (not +2.1 s), keep original for lay-back.
- **Moderation:** Audio can false-flag; re-render allowed text in locked voice, listen, retry.
- **Harvest/timeouts:** Match prompt, tier, gen ID in History (never newest tile). On hang/timeout/`NOT_FOUND`, check generations API + balance pre-retry.
- **Voices:** Design `eleven_ttv_v4`, save `POST /v1/text-to-voice` (others 404); render lines `eleven_v3`, clean punctuation.
- **Seedream:** Refused 5-6 refs (use ref-strips); inspect corners for invented ID text and canon colors.
- **Balance:** "X left" = `floor(shared / price)` -> balance in `[X*P, (X+1)*P)`.

## (j) Continuous operation

Run a ~30-min watchdog on logs, files and workers. After >45 min stalled, reconcile in-flight jobs via API + counter, restart from resume point, report. Surface verdicts and WIP cuts internally with QC status to keep review -> fix -> review active within spend gates; **never deliver to owner/client pre-100% full-film QC**.

## (k) Measurement gates, prompt layers, stop rules (adopted 7 Dec 2026)

**Animatic gate (before any generation spend).** Per scene, assemble a cheap animatic first: 6-10 storyboard frames in script order + temp subtitles. Watch it **muted**; if the story doesn't read silently, fix storyboard/script before spending. Generation starts only on a passing animatic. Applies from EP2 onward.

**Whisper transcript-diff gate (automated, pre-QC).** Before any sensory listen, transcribe each dialogue take's **native model audio** (Whisper or ElevenLabs Scribe, word timestamps) and diff word-by-word vs the locked script line. Any invented, dropped or changed word = take **rejected, no human listen**. This is the automated catch for invented dialogue — the failure that killed plain 2.0 in the Film 1 ladder (see Case learnings). Runs **before** the agy Neon pass in (g); Neon judges only transcript-clean takes.

**Measured audio verification (never by ear alone).**

- **SFX placement:** cross-correlate the SFX source file against the mix to find its exact ms position. Measure each SFX file's **onset offset** (file start -> actual sound start) and place at action-time minus onset; aligning by file start is systematically late. (In-house precedent: Tần Số 0 B1 tape correlation.)
- **Final master:** check loudness with FFmpeg `ebur128` — target ≈ **-16 LUFS integrated, true peak <= -1 dBTP** for social masters. Run `silencedetect` on the dialogue stem to catch unexpected dropouts before delivery.

**Seedance two-layer timestamp prompts (A/B test, EP2).** For dialogue/performance shots, write each time segment in two layers: **physical** (shot size, composition, one visible action, timed start/end) + **subtext** (what the audience should feel that beat). Per Pixo's Seedance 2.5 timestamp-script method, dropping the subtext layer visibly flattens performance. Status: adopted as an **A/B test on EP2 «Em bé thông minh»** — measure pass rate with vs without the subtext layer on the same shots before promoting to doctrine.

**The 6-try rule.** If one shot fails to connect/pass after **6 generation tries**, STOP re-rolling that staging. Re-stage instead: cut to the other character's reaction, show the action's result, or re-block the shot — then generate the new staging. Sits alongside the ladder in (b): escalate tiers per the ladder, but never past 6 tries on one staging. (Scar tissue: the 182,052-cr Lily standing-talk intro burn on @vecungcon was exactly this failure mode.)

**Appendix — source notes.** Items in (k) adopted from @yangleiocx3's AI-video guide (X article, 6 Dec 2026). Side facts: (a) the guide's Flow matrix = Omni Flash 1.2 + Veo 3.1 Lite — consistent with the FLOW MODEL LAW; still re-verify live before each run. (b) MiniMax H3's license excludes the US market — check before any US-facing use.

## TOOLBOX

@0xCarrera (2128860499328618820): scene -> cutout -> effects -> polish -> MP4. Dialogue films: generate -> lay back -> assemble -> sensory QC (cutouts/FX/upscaling = post).

**Adopt:** [Remotion](https://github.com/remotion-dev/remotion) & [Remotion Skills](https://github.com/remotion-dev/skills) (in force: timeline scenes/titles, 13 fleet skills); [FFmpeg](https://github.com/FFmpeg/FFmpeg) (in force: measure, trim, lay back, mix, export); [Lottie](https://github.com/airbnb/lottie-web) (vector marks/titles, motion-design skill); [rembg](https://github.com/danielgatis/rembg) (cutouts, check edges); [Impeccable](https://github.com/pbakaus/impeccable) (critique graphics/titles; sensory judge grades film); [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) (@heli8866, 28 Nov: 20/124 cards in `product-demo-video`, 2 Dec).

**Reject:** [ComfyUI](https://github.com/Comfy-Org/ComfyUI) (rented-GPU ComfyUI banned; local ref only); 6 of @heli8866's 8 repos (duplicate/unlicensed).

**Reference:** [HyperFrames](https://github.com/heygen-com/hyperframes) (HTML-to-video), [Blender MCP](https://github.com/ahujasid/mcp-for-blender) (3D blocking), [Three.js](https://github.com/mrdoob/three.js) (3D inserts), [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) (polish: trial 720p/preview upscale, check flicker), [EffectCraft](https://github.com/storytold/effectcraft) (off-edit FX), [Meng To Skills](https://github.com/MengTo/Skills) (end-card type), [unslop](https://github.com/heydamir/unslop) (UI critique), [Taste Skill](https://github.com/Leonxlnx/taste-skill) (art direction), [Hallmark](https://github.com/Nutlope/hallmark) (AI cues), [CineCode](https://github.com/sarpstar/cinecode) (@heli8866, code scenes).

## Lane note — Google Flow / Omni

Use Flow (Veo/Omni) first for silent action/plates (Film 1 P4: 57 `omni-1.2-flash`, ~12.6 cr/clip); lock continuity across cuts. Native Omni pairs Image + Voice Ingredients and keeps native audio; Seedance uses (a); both use QC gates. Follow `flow-episode-factory` for Flow episodes. [Automation recipes](sections/automation-recipes.md) (Oct) covers Flow scripts: section 3 "never stretch or mute" is Omni-only (never Seedance); verify live models (`omni-1.2-flash`, `eleven_v3`) and strip project voice IDs/local paths.

## Case learnings

**Cổ Tích film 1, 5 Dec 2026.** 5 s 720p ladder on **shot 1-2 (N=1; 13,381 cr, 5 takes incl. 1 prefix-bug dup Fast)**. Pilot 2.5: 3 shots = 14,937 cr (3/3 PASS).

| Tier | Cr/take | Shot 1-2 result (N=1, post lay-back) |
|---|---:|---|
| 2.0 Mini | 1,629 | PASS (-0.17 to -0.25 s onset, ±0.02 s close); start tier, high bulk fail rate |
| 2.0 Fast | 2,618 | PASS (best sync ±0.00-0.10 s); R4 showed Fast still adds/mis-times bursts |
| 2.0 | 3,258 | FAIL: invented 4-syllable tail (~0.9 s silent mouthing) |
| 2.5 Flash | 3,258 | PASS: best image, ~0.08-0.15 s sync, 1.8 s onset |
| 2.5 | 4,979 | Pilot baseline (3 overnight shots passed) |

- **Bulk P3:** 59 shots (3 pilot + 1 ladder + 55 P3 Mini). Unbatched P3 spent 59 Mini ticks (96,111 cr, incl. `4-2` timeout, `6-2` retries) pre-QC. Only 39/55 judged (16 unreviewed): **26/39 FAIL (33% PASS)**; **3/12 (25%) of auto-"clean" sample failed**.
- **R2:** 26 Mini (42,354 cr), **0/26->16/26** (`11-5` grey void).
- **R3:** 6 Mini (9,774 cr) + 4 freezes (0 cr), **0/10->1/10** (only `11-5`; **0/5 Mini 3rd-rolls, 0/4 freezes**: frozen rain/open mouth, `4-2` jump cut).
- **R4 (19:50 ICT):** 6 Fast v1 (15,708 cr) + 3 trims (0 cr), **0/9->4/9** (`3-6`,`4-2`,`11-8`,`12-5`). Exposed 3 bugs (`12-4` mute trim from corrupt `adelay`/`apad`, `11-11` mid-word flag-trim, `5-3`/`11-11` merged bursts) + 2 Fast fails (`2-2` mud-hole/1.6 s gap, `3-7b` 2nd throat-clear).
- **R5A/R5B (20:05 ICT):** R5A 3 edits (0 cr), **0/3->1/3** (`12-4` WAV remux; `11-11` front-to-back split -> redone back-to-front + RMS gate; `5-3` escalated). R5B 3 Flash v2 (`2-2`,`3-7b`,`5-3`) = 9,774 cr (pending). Fixes R2-R5B: **77,610 cr** (R2-R4 = 67,836); all dialogue ~**202K** vs ~452K ceiling.
