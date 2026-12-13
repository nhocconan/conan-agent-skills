## (o) Enforceable gates — vendor guide, scene logic, provenance, claims (adopted 10 Dec 2026)

### (o).1 Vendor-guide rule — prompting follows the vendor's current official guide

- [ ] At **every round start**, re-check the CURRENT official prompting guide for each generator the round uses. Name the guide + access date in the round brief. **House habit is not a source.**
- [ ] Lock the prompt template version against that guide before take 1; any template change mid-round is a new version, logged with its source.
- [ ] Where house rules contradict the vendor guide, the brief records keep / revise / reject per rule with evidence (measured house failures can outrank generic vendor advice — but the conflict must be written down, never silently ignored).

**Google Flow — two dialects (verified against Google sources 2026-12-10; re-verify live each round).** Flow's live video models: **Omni Flash 1.2** and **Veo 3.1 Lite**. **Omni = intent + constraints + end state** (intent-led, less prescriptive). **Veo Lite = complete shot specification** via Google's five-part formula **[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]** + separately labelled audio — a diagnosed escalation only, never a blind re-roll. Do not paste a Veo-style inventory into Omni. **Frames locks composition; Ingredients locks identity**; both needed → build/fix a still from the ingredients first, then use it as the start frame. With a source frame, **prompt motion only** — the image already carries subject/scene/style; re-describing them confuses the model. One focused scene per short clip; camera language is a named term (`locked-off wide shot`), at most one camera move; sound gets its own final sentence; prompt text in English. **Episode-specific canon lives in the project overlay and decision log; do not hard-code it here.**

Settings table. Vendor facts here were verified on 2026-12-10; re-verify each round. Model choice per shot class is an overlay default (example). Read back model/mode/aspect/duration/resolution/output count/displayed cost in the UI before Generate; any mismatch = stop and report:

| Shot class | Mode | Model | Duration / aspect / output | Why / escalation |
|---|---|---|---|---|
| Exact composition; built start frame, optional built end frame | **Frames** | **Omni Flash 1.2** | Exact authorised slot (Omni 3–10 s, up to 15 s paid); **16:9; 720p; x1** | Default. 360p is only an authorised wording smoke test, never the gated take. |
| Recurring identity, framing may be newly composed | **Ingredients** (2–3 refs max) | **Omni Flash 1.2** | Exact authorised slot within 3–10 s; **16:9; 720p; x1** | Identity mode; each ref gets a named role. |
| Fully specified simple shot; Omni failed a diagnosed adherence/camera point; slot exactly 4/6/8 s | Frames or Text; Ingredients only if 8 s authorised | **Veo 3.1 Lite** | **4/6/8 s only; 16:9; 720p; x1** (Ingredients = 8 s only) | Alternate dialect: rewrite to the five-part Veo formula first. Never stretch a beat to fit. |
| Character must recur across many future Flow shots | Flow **Character** (`@Name`) or Ingredients | Omni Flash 1.2 | Per authorised shot; 16:9; 720p; x1 | Creating/replacing a saved character is a canon change — needs lead approval first. |
| Any frozen shot, or defect class killed twice | — | — | **Do not generate** | Settled stop rules outrank community vary/re-roll advice. |

**Frames-mode template (default; motion-only — the frame carries the picture):**

```text
Locked-off [wide/medium/close-up] shot, one continuous take. Starting exactly from the supplied start frame, [the subject] [one primary action in temporal order] and ends [visible end state matching the supplied end frame, if present]. [Only the secondary living/environmental motion that must happen]. Everything else in the start frame stays in place and keeps the same appearance, light and style. The camera does not move, pan, tilt, zoom or drift. Sound: [exact ambience/SFX]; no speech and no music.
```

Fill rules: name supplied frames by role, never by filename; describe change, not the picture; one action, one end state; **no counts or pixel geometry as control** (counts belong to still build + gate); positive absence over negative dumps (at most one short `Avoid:` clause); paste as ONE paragraph (Enter submits) and read back the composer text before Generate; picker search names without `.png`; human-paced, x1, no tile-scanning.

**Dialogue variant:** for visible speech replace "no speech" with "[speaker] says in [language], [tone]: [exact manifest line]" to drive the mouth. Mute the guide audio in assembly and lay back the locked voice.

**Ingredients-mode template (identity across newly composed shots; 2–3 refs, each with a role):**

```text
Using the provided images for [role 1: character A], [role 2: character B] and [role 3: the set and light], create a locked-off [shot size] in the same stylised 3D look as the references. [Fixed short descriptor for role 1] [one primary action and visible end state]; [fixed short descriptor for role 2] [only its supporting action or stillness]. [Environment/light in one clause, only what the references do not already fix]. The camera does not move, pan, tilt, zoom or drift. Sound: [exact ambience/SFX]; no speech and no music.
```

Fill rules: fixed short descriptors repeated verbatim every prompt; do not re-describe what the reference carries; references clean (plain background, one look, no extra subjects); never use Ingredients to fix exact composition — build the still and use Frames. For visible speech use the same dialogue variant as Frames.

Flow sources (accessed 2026-12-10; re-check): Flow Help (create videos, models, credits); DeepMind Gemini Omni prompt guide; Google Cloud Veo 3.1 prompting guide (2025-10-16); Google Blog "5 tips for using Flow" (2026-01-07).

### (o).2 Scene-logic gate — mandatory before any take

Write the beat's **named physical relationships** from the script BEFORE building the still (who touches what, who occludes whom, what is anchored to what, what must be absent, prop states). Every pinned still is judged **item by item, PASS/FAIL each**, at 1:1 by the sensory judge. **A still failing any item is poisoned — nothing is built on it.** A still failing twice goes to the panel. A take never fires on an unpassed still.

- [ ] **Anchors:** every scripted attachment visibly made (e.g. a tether circles both the post and the body; a perched bird's feet touch its perch).
- [ ] **Occlusion order:** each overlapping pair reads in the scripted depth order (no limb or body passes through a prop; characters keep a clear gap unless they touch on purpose).
- [ ] **Counts the story states:** wraps, countable marks (per canon), openings on the correct side — counted by the gate, never trusted to the prompt.
- [ ] **Absences:** no teeth where mouth is closed, no phantom props, no text, no watermark residue, no composite seams/paste boxes.
- [ ] **First-frame traps:** eyes open (no mid-blink), no motion blur, no contamination (see [QC pre-checks](05-qc-and-review.md)).
- [ ] **End-state reachability:** last frame reachable from first within the slot at a physically plausible speed — if the maths fails, restage, don't prompt harder.
- [ ] **Identity anchors match canon** at 1:1 (face, coat, hat, props) — a beautiful still of the wrong character is a fail.

**Check both frames independently.** A tether can still miss its anchor; a closed fence can block a scripted exit. Reject either mismatch even if the still was approved before.

### (o).3 Still provenance — built and gated; extraction only from a passed predecessor

- [ ] Every pinned frame is **built for the shot** (generate/edit/decompose-recomposite/repair) and passes (o).2 before any take exists.
- [ ] Only a passed predecessor's last usable frame may become the next start pin by extraction, after a fresh still gate. **Extraction from a failed take is disqualified** (it inherits the defect).
- [ ] Build order per shot: (1) write the physical-relationship checklist; (2) build the still; (3) gate; (4) only then prompt the take.

### (o).4 Claims discipline — a diagnosis is a CLAIM until verified

- [ ] A lane's status/diagnosis is a **CLAIM**, never evidence. It becomes fact only via a **direct read at that minute** (log line, process table, file hash/size, API/dashboard read), quoted with its timestamp.
- [ ] Every root cause carries a label: **OBSERVED / HYPOTHESIS / SUPPORTED / ROOT CAUSE**. Below SUPPORTED, report it as a hypothesis **with its discriminating test named**.
- [ ] Same failure signature twice = line frozen until a root cause is written or the path is proven clean.

### (o).5 End-frame design rules (each prevents a known failure)
- [ ] **Reachable:** the end pose is reachable in the clip length (walking covers about ⅓–½ of the frame width in 4 s); a distant destination makes the model clone the character.
- [ ] **Grounded:** the end pose touches the ground (at rest, or mid-stride with one foot planted); an airborne end still produces hover or glide.
- [ ] **Same depth plane** when the subject should not change size. Exactly one of each character; keep a visible gap unless they touch on purpose.
- [ ] **Faces seen:** any face visible in the clip appears, canon-correct, in at least one still, or the model invents features (marks, eye colour); add one canon exclusion line.
- [ ] **Props held:** a carried prop sits in the same hand/place in both stills, or it flies or teleports (or cut around it, or add an insert).
- [ ] **Refusal-safe framing:** a lone stylised animal in medium or close framing may read as a famous film character; frame wider, keep a second character.
- [ ] **Intent reads:** the geography makes the intent line obvious at phone size ([01 §1.1](01-preproduction.md)).
- [ ] **Descriptions from pixels:** operator start/end descriptions come from the stills (zoomed), not the script, or the start-image check fails.
- [ ] **Edit, don't regenerate:** fix a still by masked image edit. Max 3 passes, then redesign.
