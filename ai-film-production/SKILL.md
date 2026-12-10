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

## (l) Guess beats, audio contrast, younger-kid framing (adopted 8 Dec 2026 — Dot review of film 1 v11c)

**Guess beats.** When the film asks the audience a question («Ai nấp gần đó?» — who is hiding?), the picture must give kids something to GUESS WITH: a **visible clue in frame** (a white tail tip beside the drum — a hint, not the reveal itself) and a **held beat of ~2–3 s** on that clue before the answer lands. A question with no clue and ~1.5 s to the reveal is a question kids only HEAR — they can't play. Audit every question / hide-and-reveal beat at script stage: clue visible? hold ≥ 2 s? If either fails, fix staging/pacing, not the line. Corollary: **prefer picture + hold over one more narrator explanation** — if the picture can show it, park the explaining line and give its seconds to the clue.

**Audio contrast, not level.** Never fix a quiet-feeling scene by raising the overall master. What lands is dynamic CONTRAST (film 1: thunder → near-silence → first raindrop on a leaf → rain thickening). Protect true quiet pockets: score drops out, **no narration over them**, and after loudnorm MEASURE the pockets — if normalisation filled one in, duck the programme around it by hand. Masters stay at the series target (Cổ Tích: ≈ −15.2 LUFS / TP ≈ −1.2).

**Younger-kid violence framing.** Sustained physical-domination shots (a paw pinning a character down for ~8 s) are cuttable for 4-year-olds: tell threat through RESULT + REACTION (the hammer falls, the surrender hand goes up) instead of a held domination close-up. Run the menace-staging audit in the same script-stage pass as the guess-beat audit.

Source: external review by Dot of film 1 v11c (frame-checked + VN audio-track analysis; self-declared: recording analysis, not headphone listening), relayed by the owner 2026-12-08 with the order to keep what's usable. Full text: `production/DOT-REVIEW-v11c-2026-12-08.md` in the Cổ Tích repo; EP5 application: DECISIONS 45.

## (m) Composite & static-shot animation standard (adopted 8 Dec 2026 — owner hard directive)

A composite or static-derived shot (plate composite, title/end card, graphic insert, held frame) must be **fully animated** — assembling stills and holding them is a defect, not a technique. Mandatory stack, as applicable per shot: camera motion (push/pan with measured easing), parallax between layers, character micro-motion (breathing, ear twitch, tail, blink-masked eye switches), animated particles (ember/flame, dust, rain), smoke drift, heat shimmer, fur/edge movement, light flicker on faces from in-scene sources, and SFX placed by cross-correlation measurement. The test is liveliness: a viewer must not be able to tell the shot apart from a generated one by its motion.

QC: composite/static shots are judged **in motion** inside the full-film viewer pass — **"slideshow feel" anywhere = blocking FAIL**. The QC package reports each composite's motion treatment explicitly, per layer (what moves, and how), not just the verdict. A static-derived card that would sit dead on screen is animated (camera, light, particles, timed graphic motion) or escalated to generation. Reuse excerpts of generated clips are true motion and meet the standard by construction, provided the source clip passes its own QC.

Origin: EP5 shot 6-6 (fire/ember) is produced by plate composite after direct generation failed on content priors; the owner ruled the composite route carries the full animation stack or it does not ship. EP5 application: DECISIONS 48.

## (n) Replication-grade framing, first-frame and prompt-weight rules (adopted 10 Dec 2026)

**10% grid coordinate lock.** When a shot must match a reference (source clip, approved still, or a prior take), overlay a 10% grid on its keyframes and read the subject's geometry as numbers: head-top at X% of frame height, eye line at Y1–Y2%, shoulder line at S%, at each beat where the framing changes. Write those numbers into the prompt together with the camera law («fixed camera, no digital zoom») and state explicitly whether a framing change is the camera moving or the subject moving toward/away from it. Prose shot sizes («medium close-up») drift; measured percentages hold. Directly targets the framing-drift / camera push-in failure class (EP5 5-5 t7: push-in +2.89% after t6 had locked at ≤0.16 px).

**First-frame traps at split points.** A segment's first frame is a gate, not a by-product. Before any segment goes to generation, eyeball its first frame for: blink / half-closed eyes (a split landing mid-blink wastes the whole segment — shifting the cut ±0.07 s often rescues a clean open-eyed frame), motion blur, black frames, and baked-in contamination (stickers, platform watermarks, hard subtitles) — anything visible in frame 0 gets painted through the entire take. A contaminated first frame is regenerated clean, never fed in dirty. Applies to every multi-segment split and every frames-mode start/end still.

**Two-tier prompt-length routing.** Decide the tier before writing a word. **Close-up / micro-performance single takes** (face-led, one unbroken shot): LONG prompts pay — micro-physiology detail (pores, breathing, blink cadence, skin texture) is where the fidelity lives. **Full-body / action / multi-cut shots:** SHORT prompts, weight on strong verbs, weight transfer, beat timing and cut points — long texture blocks steal the model's attention and stiffen the action. Never carry a close-up texture block into an action prompt.

**Living motion sequence.** Write human (and humanoid) motion in physiological order: **eyeballs move first → eyelids follow a half-beat later → head turns → shoulders/neck engage → hair and clothing lag a final half-beat.** One line in the prompt, in that order, kills most of the puppet feel; motion written as a single simultaneous block reads as a mannequin.

Source: LiEvancool's 1:1 viral-video replication teardown (X article 2129933833927901184, reposted by @gelen5_young 2130804447668515071), evaluated by the owner 2026-12-10. NOT adopted: the article's Meta Muse Video platform limits (10 s generation cap, 720p/24fps native, ASCII-only upload filenames) — they do not apply to the Flow/Seedance lanes; the replication-of-beauty-videos use case itself stays rejected for Nina (beauty format killed 2026-12-01).

## (o) Enforceable gates — vendor guide, scene logic, provenance, claims (adopted 10 Dec 2026)

Origin: EP5 «Trí khôn» canary failure, 10 Dec 2026. Both pinned stills **passed** the gate then in force while depicting a tiger tied to itself (no rope anchor around the trunk); the take inherited the error and sprouted neck stripes. The stacked failure was a **gate-content failure**, not a skipped gate. The four checklists below are mandatory; a round that cannot tick them does not spend.

### (o).1 Vendor-guide rule — prompting follows the vendor's current official guide

- [ ] At **every round start**, re-check the CURRENT official prompting guide for each generator the round uses. Name the guide + access date in the round brief. **House habit is not a source.**
- [ ] Lock the prompt template version against that guide before take 1 (extends (e)); any template change mid-round is a new version, logged with its source.
- [ ] Where house rules contradict the vendor guide, the brief records keep / revise / reject per rule with evidence (measured house failures can outrank generic vendor advice — but the conflict must be written down, never silently ignored).

**Google Flow — two dialects (verified against Google sources 2026-12-10; re-verify live each round).** Flow's live video models: **Omni Flash 1.2** and **Veo 3.1 Lite**. **Omni = intent + constraints + end state** (intent-led, less prescriptive; default for EP5). **Veo Lite = complete shot specification** via Google's five-part formula **[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]** + separately labelled audio — a diagnosed escalation only, never a blind re-roll. Do not paste a Veo-style inventory into Omni. **Frames locks composition; Ingredients locks identity**; both needed → build/fix a still from the ingredients first, then use it as the start frame. With a source frame, **prompt motion only** — the image already carries subject/scene/style; re-describing them confuses the model. One focused scene per short clip; camera language is a named term (`locked-off wide shot`), at most one camera move; sound gets its own final sentence; prompt text in English (locked dialogue stays in the audio/lay-back layer). **Scope lock: no Flow generation for any shot with a tiger in frame** (EP5 verdict — stripes re-invented in motion from verified-plain frames); a worked example below is not authorisation to fire.

Settings table (read back model/mode/aspect/duration/resolution/output count/displayed cost in the UI before Generate; any mismatch = stop and report):

| Shot class | Mode | Model | Duration / aspect / output | Why / escalation |
|---|---|---|---|---|
| Exact composition; built start frame, optional built end frame | **Frames** | **Omni Flash 1.2** | Exact authorised slot (Omni 3–10 s, up to 15 s paid); **16:9; 720p; x1** | Default. 360p is only an authorised wording smoke test, never the gated take. |
| Recurring identity, framing may be newly composed | **Ingredients** (2–3 refs max) | **Omni Flash 1.2** | Exact authorised slot within 3–10 s; **16:9; 720p; x1** | Identity mode; each ref gets a named role. |
| Fully specified simple shot; Omni failed a diagnosed adherence/camera point; slot exactly 4/6/8 s | Frames or Text; Ingredients only if 8 s authorised | **Veo 3.1 Lite** | **4/6/8 s only; 16:9; 720p; x1** (Ingredients = 8 s only) | Alternate dialect: rewrite to the five-part Veo formula first. Never stretch a beat to fit. |
| Character must recur across many future Flow shots | Flow **Character** (`@Name`) or Ingredients | Omni Flash 1.2 | Per authorised shot; 16:9; 720p; x1 | Creating/replacing a saved character is a canon change — needs main approval first. |
| Any tiger pixel, frozen shot, or defect class killed twice | — | — | **Do not generate** | Settled stop rules outrank community vary/re-roll advice. |

**Frames-mode template (default; motion-only — the frame carries the picture):**

```text
Locked-off [wide/medium/close-up] shot, one continuous take. Starting exactly from the supplied start frame, [the farmer/the buffalo/the subject] [one primary action in temporal order] and ends [visible end state matching the supplied end frame, if present]. [Only the secondary living/environmental motion that must happen]. Everything else in the start frame stays in place and keeps the same appearance, light and style. The camera does not move, pan, tilt, zoom or drift. Sound: [exact ambience/SFX]; no speech and no music.
```

Fill rules: name supplied frames by role, never paste asset filenames into the prompt; describe change, not the picture (one short identity fence allowed as an end-state, e.g. "the hat brim stays over his mouth"); one action, one end state; **no counts or pixel geometry as control** (qualitative relations required, exact counts belong to still build + gate); positive absence over negative dumps (at most one short `Avoid:` clause); paste as ONE paragraph (Enter submits) and read back the composer text before Generate; picker search names without `.png`; human-paced, x1, no tile-scanning.

**Ingredients-mode template (identity across newly composed shots; 2–3 refs, each with a role):**

```text
Using the provided images for [role 1: the farmer], [role 2: the buffalo] and [role 3: the paddy set and light], create a locked-off [shot size] in the same stylised 3D look as the references. [Fixed short descriptor for role 1] [one primary action and visible end state]; [fixed short descriptor for role 2] [only its supporting action or stillness]. [Environment/light in one clause, only what the references do not already fix]. The camera does not move, pan, tilt, zoom or drift. Sound: [exact ambience/SFX]; no speech and no music.
```

Fill rules: fixed short descriptors repeated verbatim every prompt; do not re-describe appearance the reference already carries (full locked character description is for text-only generation); references clean (subject on plain/segmented background, one consistent look, no extra subjects in location/style refs); never use Ingredients to fix exact composition — build the still and use Frames.

Flow sources (accessed 2026-12-10; re-check each round): Flow Help "Create videos in Google Flow" + models/credits pages; DeepMind Gemini Omni prompt guide; Google Cloud "Ultimate prompting guide for Veo 3.1" (2025-10-16) + "Best practices for generating videos"; Google Blog "5 tips for using Flow" (updated 2026-01-07). Full URLs in EP5 `PROMPTING-PLAN-SOTA-2026-12-10.md` §1.6.

### (o).2 Scene-logic gate — mandatory before any take

Write the beat's **named physical relationships** from the script BEFORE building the still (who touches what, who occludes whom, what is anchored to what, what must be absent, prop states per the continuity tables). Every pinned still is then judged **item by item, PASS/FAIL each**, at 1:1 by the sensory judge. **A still failing any item is poisoned — nothing is built on it.** A still failing the gate twice is dead-lettered to the panel. A take never fires on an unpassed still.

- [ ] **Anchors:** every scripted attachment visibly made (rope circles trunk AND torso; yoke sits on neck; egret's feet touch the branch/back).
- [ ] **Occlusion order:** each overlapping pair reads in the scripted depth order (tail in front of root plane; buffalo clear of trunk interpenetration and of the rope span; hat brim over mouth).
- [ ] **Counts the story states:** wraps, bands (exactly 5 torso, plain limbs/tail), straw-ring opening on the correct side — counted by the gate, never trusted to the prompt.
- [ ] **Absences:** no teeth where mouth is closed, no phantom props, no text, no watermark residue, no composite seams/paste boxes.
- [ ] **First-frame traps:** eyes open (no mid-blink), no motion blur, no contamination (§n).
- [ ] **End-state reachability:** last frame reachable from first within the slot at a physically plausible speed — if the maths fails, restage, don't prompt harder.
- [ ] **Identity anchors match canon** at 1:1 (face, coat, hat, props) — a beautiful still of the wrong character is a fail.

**Canonical failures (both passed the old gate; both poisoned):**
1. **EP5 5-5 canary stills** (`KF-5-5-canary-first/last.png`): 5 rope coils wrap the tiger's torso only, loose end trailing to the ground — **no rope segment anchors the tiger to the trunk** (anchor absent 120/120 frames of the take; canon `KF-HO-TROI` has it right: coils encircle tiger + trunk). The gate then in force checked coat, wrap count and plate drift, omitting the rope-to-trunk attachment and tail/root depth.
2. **`KF-VONG-ROM_v1_LOCKED.png`**: a **closed** standing straw ring, while the locked fire law demands a **U/horseshoe ring open wide on the escape side** (EP5: open right, toward the forest). A canon lock can still fail scene logic for a specific beat — locks are references, not automatically pinned frames.

### (o).3 Still provenance — built and gated, never extracted

- [ ] Every pinned frame is **built for the shot** (generate/edit/decompose-recomposite/repair) and passes (o).2 before any take exists.
- [ ] **Extraction from a failed take is disqualified** as a pinned-frame source (5-5 canary root cause: frames extracted from t6 inherited its self-tied tiger).
- [ ] Build order per shot: (1) write the physical-relationship checklist; (2) build the still; (3) gate; (4) only then prompt the take.

### (o).4 Claims discipline — a diagnosis is a CLAIM until verified

- [ ] A lane's status/diagnosis is a **CLAIM**, never evidence. It becomes fact only via a **direct read at that minute** (log line, process table, file hash/size, pmset/ioreg, API/dashboard read), quoted with its timestamp.
- [ ] Every root cause carries a label: **OBSERVED / HYPOTHESIS / SUPPORTED / ROOT CAUSE**. Below SUPPORTED it is reported as a hypothesis **with its discriminating test named** — never stated as the cause.
- [ ] Same failure signature twice = line frozen until a root cause is written or the path is positively proven clean (pre-flight: prior occurrence? stop condition? success/failure verification?).

**Canonical failure:** EP5 5-5 still upload, 10 Dec 2026 — the lane's "Mac screen is locked" diagnosis was relayed to the owner as fact; direct reads minutes later showed the machine unlocked with sleep/displaysleep/disksleep all 0, and the real failure was in the lane's own logs (chooser never opened: NO_CHOOSER / NO_UPLOAD_BTN). It was the second "screen lock" misdiagnosis that day. Relayed diagnoses are claims; the log is the evidence.

## (p) Short clips, snapshot chaining, prompt-effect verdicts, two-tier gate, simplification, parallel pipeline, case cards (adopted 10 Dec 2026, evening — EP5 «Trí khôn» BC round)

Origin: EP5 Block C endgame, 10 Dec 2026 evening. Long takes kept re-inventing canon defects the pinned still did not contain (duplicated neck ring, opening mouth, ghost sandal); stills kept failing on surface blemishes invisible at delivery size; one scripted beat (7-9) burned two generations and nine edits before anyone asked whether the detail was mandatory. The seven rules below are the inheritances from that night; each carries its proof so the next lane inherits the lesson instead of re-buying it.

### (p).1 Short-clip split method — pin canon, shorten the leash

A complex shot is **split into short single-action clips** (Flow minimum 3 s) instead of one long take. Each clip's **start frame is pinned** (end frame too when the end state matters) with **canon props present in the pin**, so the model has neither the time nor the freedom to drift canon mid-clip; clips are stitched in edit. **Canon props are mandatory class** (owner 2026-12-10 21:39): never remove a canon prop to make generation easier — re-pin it in the still or restore it in post.

**Proof (EP5 shot 2-5, same night):** 8 long takes failed in rotation — neck ring doubled, mouth opened, ghost sandal rotating on the foot. A 3 s clip fired from a bell-pinned still **PASSED 10/10**, exactly one ring + one cowbell on all 72 frames, mouth closed, barefoot. Shot 7-9 was likewise split into 7-9a/7-9b single-action clips. Owner method stated 2026-12-10 21:40, proven within the hour; cleared 13→14/27 on it.

### (p).2 Snapshot chaining — the seam is a pinned frame, not a hope

For a beat stitched from multiple clips, **the last frame of clip N becomes the pinned start frame of clip N+1** (extracted from a *passed* clip only — (o).3 still disqualifies extraction from failed takes). Before the beat is called done, every seam is verified at the stitch: pose, props, and light continuity across the join, frame by frame. A seam that jumps is a failed beat even if each clip passed alone.

Source: adopted from the muse-video-prompt-skill evaluation (owner-sent post 2026-12-10; the skill itself was evaluated 2026-11-25 and its install declined — its fixed-field prompt frame and case cards were taken then, snapshot chaining and (p).3/(p).7 now). It is the chaining form of (p).1: the split only works if the joins cannot drift either.

### (p).3 Verdict prompt-effect field — which words worked

Every take verdict records, beside the pass/fail items, a **prompt-effect map**: which prompt clauses **took effect**, which **failed to take effect**, and any **side effect a clause caused** — each mapped onto the shot's living defect table. The next take changes **exactly one variable**, chosen from that map; the changed variable is named in the round log before firing. **No blind re-rolls**: a re-roll with no named variable change is spend without information.

Origin: same evaluation as (p).2, hardened by EP5 practice the same night — takes 2-5 t1/t2 failed on the identical duplicated-ring signature from a clean still, and only the defect-table read (model re-invents the ring in motion; bare-neck pin + short clip removes the opportunity) produced the passing take. Defect names alone do not iterate a prompt; clause→effect mapping does.

### (p).4 Two-tier gate — structure at 1:1, surface at delivery size

Gate items split into two tiers, judged differently:

- **Structure items** — counts, kill items, contact/separation, anchors, occlusion order ((o).2) — are judged **native 1:1 on the still**. No delivery-size leniency; a wrong count is wrong at every size.
- **Surface-style items** — skin/material read, texture realism, minor blemish — are judged **blind at delivery resolution (1920) with no defect hints**, plus a **cross-cut comparison** against a cleared shot of the same character, plus a **binding re-judge on the rendered take at 1280/1920**. A 1:1-only surface blemish invisible at delivery size **does not fail the still**.

Origin: panel Astra + Fable, 2026-12-10 20:00, EP5 still 7-9 — nine edits chased photoreal tendons/toenails visible only at 1:1 while the character already read as clay at 1920 blind; the two-tier ruling let the take fire and moved the binding judgement to the rendered take, where the audience actually sees it.

### (p).5 Script-detail simplification law — ask before grinding

The script was advisor-written; when a detail proves too hard to produce, **ask the advisors (Astra + Fable) whether it is mandatory before grinding another day on it** (owner orders 2026-12-10 21:32 + 21:51). **Function over form:**

- **Mandatory:** kill/continuity items and plot-causal outcomes; canon props ((p).1).
- **Function mandatory, form flexible:** lesson / motif / comedy function — the panel decides the acceptable form.
- **Simplifiable:** repetition counts, choreography, staging flavour — the production lead decides, and the loss is recorded in DECISIONS. Counts stay binding when the film reuses the number elsewhere.

**Threshold:** 2 distinct failure modes OR 3 failed takes OR cap hit → climb the ladder in order: **edit-fix → split into single-action clips ((p).1) → simplify keeping function → route change last, and only for mandatory class.** Panel ruling: EP5 `ep5-d/qc/PANEL-7-9-SIMPLIFY-2026-12-10.md` (commit `94d50d2`).

### (p).6 Parallel gen/QC pipeline — never sequentially idle

Generation and QC run **in parallel**, never one waiting on the other (owner order 2026-12-10 21:11). The gen lane fires takes back-to-back — still **one Flow submit at a time, human pace** ((o).1) — each take changing one prompt variable from the shot's defect table ((p).3); QC judges landed takes concurrently. Verdicts update the living defect table **as they land**; a **PASS closes the shot and cancels its queued takes**; edits target **only the defect the verdict named**, nothing else. Idle-waiting for analysis between takes is a process defect, reported like a stall.

### (p).7 Case cards — paid lessons are inherited, not re-bought

**One card per shot-class case**, filed with the project: setup (shot class, route, pin strategy), prompt clauses that worked, the failure signature, and the fix that closed it. Before firing a new shot of a known class, the lane **consults the card first**; a card is written or updated the same round a case closes, while the evidence is fresh. DECISIONS records *what was decided*; the case card records *how to do it again*.

Source: same evaluation as (p).2/(p).3. First cards owed from 2026-12-10: buffalo neck-ring/cowbell (bare-neck pin + 3 s clip, (p).1), tiger stripe sprouting (Flow closed for tiger-in-frame, (o).1), rope-anchor scene logic ((o).2), surface-style two-tier judging ((p).4).

## TOOLBOX

@0xCarrera (2128860499328618820): scene -> cutout -> effects -> polish -> MP4. Dialogue films: generate -> lay back -> assemble -> sensory QC (cutouts/FX/upscaling = post).

**Adopt:** [Remotion](https://github.com/remotion-dev/remotion) & [Remotion Skills](https://github.com/remotion-dev/skills) (in force: timeline scenes/titles, 13 fleet skills); [FFmpeg](https://github.com/FFmpeg/FFmpeg) (in force: measure, trim, lay back, mix, export); [Lottie](https://github.com/airbnb/lottie-web) (vector marks/titles, motion-design skill); [rembg](https://github.com/danielgatis/rembg) (cutouts, check edges); [Impeccable](https://github.com/pbakaus/impeccable) (critique graphics/titles; sensory judge grades film); [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) (@heli8866, 28 Nov: 20/124 cards in `product-demo-video`, 2 Dec).

**Reject:** [ComfyUI](https://github.com/Comfy-Org/ComfyUI) (rented-GPU ComfyUI banned; local ref only); 6 of @heli8866's 8 repos (duplicate/unlicensed).

**Reference:** [HyperFrames](https://github.com/heygen-com/hyperframes) (HTML-to-video), [Blender MCP](https://github.com/ahujasid/mcp-for-blender) (3D blocking), [Three.js](https://github.com/mrdoob/three.js) (3D inserts), [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) (polish: trial 720p/preview upscale, check flicker), [EffectCraft](https://github.com/storytold/effectcraft) (off-edit FX), [Meng To Skills](https://github.com/MengTo/Skills) (end-card type), [unslop](https://github.com/heydamir/unslop) (UI critique), [Taste Skill](https://github.com/Leonxlnx/taste-skill) (art direction), [Hallmark](https://github.com/Nutlope/hallmark) (AI cues), [CineCode](https://github.com/sarpstar/cinecode) (@heli8866, code scenes).

## Lane note — Google Flow / Omni

Use Flow (Veo/Omni) first for silent action/plates (Film 1 P4: 57 `omni-1.2-flash`, ~12.6 cr/clip); lock continuity across cuts. Native Omni pairs Image + Voice Ingredients and keeps native audio; Seedance uses (a); both use QC gates. Follow `flow-episode-factory` for Flow episodes. Prompting itself is governed by (o).1 (Omni/Veo dialects, Frames + Ingredients templates, settings table) and every pinned still by the (o).2 scene-logic gate + (o).3 provenance rule; no Flow generation for any shot with a tiger in frame (EP5 verdict). [Automation recipes](sections/automation-recipes.md) (Oct) covers Flow scripts: section 3 "never stretch or mute" is Omni-only (never Seedance); verify live models (`omni-1.2-flash`, `eleven_v3`) and strip project voice IDs/local paths.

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
