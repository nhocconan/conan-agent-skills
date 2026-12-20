## (o) Enforceable gates — vendor guide, scene logic, provenance, claims (adopted 10 Dec 2026)

### (o).1 Vendor-guide rule

- [ ] At **every round start**, re-check the current official prompting guide for each generator; name guide + date in the brief. Lock template version before take 1; log mid-round template changes and any evidence-backed override of vendor advice.

**Google Flow dialects (verified 2026-12-10; re-verify each round):** **Omni Flash 1.2** = intent + constraints + end state; **Veo 3.1 Lite** = five-part shot spec (`[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]` + separate audio, diagnosed escalation only). Never paste a Veo inventory into Omni. **Frames** locks composition; **Ingredients** locks identity (if both needed, build a still first, then use Frames). With a source frame, **prompt motion only** — never re-describe the picture. One scene per short clip, named camera term (`locked-off wide shot`), ≤ 1 camera move, final audio sentence, English prompt. Episode canon lives in the overlay/DECISIONS.

Settings (read back model/mode/aspect/duration/res/count/cost in UI before Generate; mismatch = stop):

| Shot class | Mode | Model | Settings | Rule |
|---|---|---|---|---|
| Exact composition (built start ± end frame) | **Frames** | **Omni Flash 1.2** | Authorised slot (3–10 s; 15 s paid); 16:9; 720p; x1 | Default (360p = wording smoke test only). |
| Recurring identity, new framing | **Ingredients** (2–3 refs) | **Omni Flash 1.2** | Authorised slot (3–10 s); 16:9; 720p; x1 | Name each ref's role. |
| Simple shot after Omni adherence/camera fail | Frames/Text (Ingredients: 8 s only) | **Veo 3.1 Lite** | 4/6/8 s; 16:9; 720p; x1 | Rewrite to 5-part Veo formula; never stretch a beat. |
| Recurring character across many shots | Character (`@Name`) / Ingredients | Omni Flash 1.2 | Authorised slot; 16:9; 720p; x1 | Creating/replacing saved character = canon change (lead approval). |
| Frozen shot / defect killed twice | — | — | Do not generate | Stop rules beat re-roll advice. |

**Frames template (motion-only):**
```text
Locked-off [shot size], one continuous take. Starting from the supplied start frame, [subject] [one primary action in temporal order] and ends [visible end state matching end frame if present]. [Required secondary motion only]. Everything else keeps its place, appearance, light and style. Camera does not move, pan, tilt, zoom or drift. Sound: [ambience/SFX]; no speech, no music.
```
**Ingredients template (2–3 role-named refs):**
```text
Using the provided images for [role 1], [role 2] and [role 3: set/light], create a locked-off [shot size] matching their look. [Fixed descriptor 1] [one primary action + end state]; [fixed descriptor 2] [supporting action/stillness]. [Only unfixed environment/light]. Camera does not move, pan, tilt, zoom or drift. Sound: [ambience/SFX]; no speech, no music.
```
Fill rules: name frames by role (never filename); describe change, not the picture; counts belong to still gate (not prompt); ≤ 1 short `Avoid:` clause; paste as one paragraph (Enter submits) and read back before Generate; strip `.png` in picker search; human-paced x1. Dialogue variant: replace "no speech" with `[speaker] says in [language], [tone]: [exact manifest line]`, mute guide audio in assembly and lay back locked voice. Sources (2026-12-10): Flow Help, DeepMind Gemini Omni guide, Cloud Veo 3.1 guide, Google Blog Flow tips.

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

Follow [fleet verification](../../agent-orchestration/sections/fleet-verification.md): every lane diagnosis is a CLAIM until backed by a timestamped direct read (log, process table, hash, API read), root causes carry OBSERVED / HYPOTHESIS / SUPPORTED / ROOT CAUSE labels, and the same failure signature twice freezes the line until the cause is proven.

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
