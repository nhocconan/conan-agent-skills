## (p) Short clips, snapshot chaining, prompt-effect verdicts, two-tier gate, simplification, parallel pipeline, case cards (adopted 10 Dec 2026, evening)

### (p).1 Short-clip split method — pin canon, shorten the leash

A complex shot is **split into short single-action clips** (Flow minimum 3 s) instead of one long take. Each clip's **start frame is pinned** (end frame too when the end state matters) with **canon props present in the pin**, so the model has neither the time nor the freedom to drift canon mid-clip; clips are stitched in edit. **Canon props are mandatory class**: never remove a canon prop to make generation easier — re-pin it in the still or restore it in post.

### (p).2 Snapshot chaining — the seam is a pinned frame, not a hope

For a beat stitched from multiple clips, **the last frame of clip N becomes the pinned start frame of clip N+1** (extracted from a *passed* clip only — (o).3 still disqualifies extraction from failed takes). Before the beat is called done, every seam is verified at the stitch: pose, props, and light continuity across the join, frame by frame. A seam that jumps is a failed beat even if each clip passed alone.

Snapshot chaining, prompt reviews and case cards draw on muse-video-prompt-skill.

### (p).3 Verdict prompt-effect field — which words worked

Every take verdict records, beside the pass/fail items, a **prompt-effect map**: which prompt clauses **took effect**, which **failed to take effect**, and any **side effect a clause caused** — each mapped onto the shot's living defect table. The next take changes **exactly one variable**, chosen from that map; the changed variable is named in the round log before firing. **No blind re-rolls**: a re-roll with no named variable change is spend without information.

### (p).4 Two-tier gate — structure at 1:1, surface at delivery size

Gate items split into two tiers, judged differently:

- **Structure items** — counts, kill items, contact/separation, anchors, occlusion order ((o).2) — are judged **native 1:1 on the still**. No delivery-size leniency; a wrong count is wrong at every size.
- **Surface-style items** — skin/material read, texture realism, minor blemish — are judged **blind at delivery resolution (1920) with no defect hints**, plus a **cross-cut comparison** against a cleared shot of the same character, plus a **binding re-judge on the rendered take at 1280/1920**. A 1:1-only surface blemish invisible at delivery size **does not fail the still**.

### (p).5 Script-detail simplification law — ask before grinding

Before simplifying a difficult detail, ask the authorized script reviewers which constraints are mandatory. Record any unresolved decision before spending again.

- **Mandatory:** kill/continuity items and plot-causal outcomes; canon props ((p).1).
- **Function mandatory, form flexible:** lesson / motif / comedy function — the panel decides the acceptable form.
- **Simplifiable:** repetition counts, choreography, staging flavour — the production lead decides, and the loss is recorded in DECISIONS. Counts stay binding when the film reuses the number elsewhere.

**Threshold:** 2 distinct failure modes OR 3 failed takes OR cap hit → climb the ladder in order: **edit-fix → split into single-action clips ((p).1) → simplify keeping function → route change last, and only for mandatory class.**

### (p).6 Parallel gen/QC pipeline — never sequentially idle

Generation and QC run **in parallel**, never one waiting on the other. Within the approved batch, submit only takes allowed by the per-tier and cost limits in (b) and (h) — still **one Flow submit at a time, human pace** ((o).1) — each take changing one prompt variable from the shot's defect table ((p).3); QC judges landed takes concurrently. Verdicts update the living defect table **as they land**; a **PASS closes the shot and cancels its queued takes**; edits target **only the defect the verdict named**, nothing else. Idle-waiting for analysis between takes is a process defect, reported like a stall.

### (p).7 Case cards — paid lessons are inherited, not re-bought

**One card per shot-class case**, filed with the project: setup (shot class, route, pin strategy), prompt clauses that worked, the failure signature, and the fix that closed it. Before firing a new shot of a known class, the lane **consults the card first**; a card is written or updated the same round a case closes, while the evidence is fresh. DECISIONS records *what was decided*; the case card records *how to do it again*.
