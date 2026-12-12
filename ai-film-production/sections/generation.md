## (o) Enforceable gates — vendor guide, scene logic, provenance, claims (adopted 10 Dec 2026)

### (o).1 Vendor-guide rule — prompting follows the vendor's current official guide

- [ ] At **every round start**, re-check the CURRENT official prompting guide for each generator the round uses. Name the guide + access date in the round brief. **House habit is not a source.**
- [ ] Lock the prompt template version against that guide before take 1 (extends (e)); any template change mid-round is a new version, logged with its source.
- [ ] Where house rules contradict the vendor guide, the brief records keep / revise / reject per rule with evidence (measured house failures can outrank generic vendor advice — but the conflict must be written down, never silently ignored).

**Google Flow — two dialects (verified against Google sources 2026-12-10; re-verify live each round).** Flow's live video models: **Omni Flash 1.2** and **Veo 3.1 Lite**. **Omni = intent + constraints + end state** (intent-led, less prescriptive). **Veo Lite = complete shot specification** via Google's five-part formula **[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]** + separately labelled audio — a diagnosed escalation only, never a blind re-roll. Do not paste a Veo-style inventory into Omni. **Frames locks composition; Ingredients locks identity**; both needed → build/fix a still from the ingredients first, then use it as the start frame. With a source frame, **prompt motion only** — the image already carries subject/scene/style; re-describing them confuses the model. One focused scene per short clip; camera language is a named term (`locked-off wide shot`), at most one camera move; sound gets its own final sentence; prompt text in English (locked dialogue stays in the audio/lay-back layer). **Scope lock: no Flow generation for any shot with a tiger in frame** (stripes re-invented in motion from verified-plain frames); a worked example below is not authorisation to fire.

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

Flow sources (accessed 2026-12-10; re-check each round): Flow Help "Create videos in Google Flow" + models/credits pages; DeepMind Gemini Omni prompt guide; Google Cloud "Ultimate prompting guide for Veo 3.1" (2025-10-16) + "Best practices for generating videos"; Google Blog "5 tips for using Flow" (updated 2026-01-07).

### (o).2 Scene-logic gate — mandatory before any take

Write the beat's **named physical relationships** from the script BEFORE building the still (who touches what, who occludes whom, what is anchored to what, what must be absent, prop states per the continuity tables). Every pinned still is then judged **item by item, PASS/FAIL each**, at 1:1 by the sensory judge. **A still failing any item is poisoned — nothing is built on it.** A still failing the gate twice is dead-lettered to the panel. A take never fires on an unpassed still.

- [ ] **Anchors:** every scripted attachment visibly made (rope circles trunk AND torso; yoke sits on neck; egret's feet touch the branch/back).
- [ ] **Occlusion order:** each overlapping pair reads in the scripted depth order (tail in front of root plane; buffalo clear of trunk interpenetration and of the rope span; hat brim over mouth).
- [ ] **Counts the story states:** wraps, bands (exactly 5 torso, plain limbs/tail), straw-ring opening on the correct side — counted by the gate, never trusted to the prompt.
- [ ] **Absences:** no teeth where mouth is closed, no phantom props, no text, no watermark residue, no composite seams/paste boxes.
- [ ] **First-frame traps:** eyes open (no mid-blink), no motion blur, no contamination (see [first-frame checks](measurement.md)).
- [ ] **End-state reachability:** last frame reachable from first within the slot at a physically plausible speed — if the maths fails, restage, don't prompt harder.
- [ ] **Identity anchors match canon** at 1:1 (face, coat, hat, props) — a beautiful still of the wrong character is a fail.

**Check both frames independently.** A tether around a character can still miss the
anchor. A closed fence can block a scripted exit. Reject either mismatch even when
the still was previously approved.

### (o).3 Still provenance — built and gated, never extracted

- [ ] Every pinned frame is **built for the shot** (generate/edit/decompose-recomposite/repair) and passes (o).2 before any take exists.
- [ ] **Extraction from a failed take is disqualified** as a pinned-frame source (5-5 canary root cause: frames extracted from t6 inherited its self-tied tiger).
- [ ] Build order per shot: (1) write the physical-relationship checklist; (2) build the still; (3) gate; (4) only then prompt the take.

### (o).4 Claims discipline — a diagnosis is a CLAIM until verified

- [ ] A lane's status/diagnosis is a **CLAIM**, never evidence. It becomes fact only via a **direct read at that minute** (log line, process table, file hash/size, pmset/ioreg, API/dashboard read), quoted with its timestamp.
- [ ] Every root cause carries a label: **OBSERVED / HYPOTHESIS / SUPPORTED / ROOT CAUSE**. Below SUPPORTED it is reported as a hypothesis **with its discriminating test named** — never stated as the cause.
- [ ] Same failure signature twice = line frozen until a root cause is written or the path is positively proven clean (pre-flight: prior occurrence? stop condition? success/failure verification?).
