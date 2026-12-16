# 04 — 0-credit fix recipes (picture)

Try these before re-generating when the defect sits in a time range or a small region. Builder: a multimodal model or scripted worker. Verifier: a different judge (bar ≥ 8.5).

**Common frame for every comp:**
- Work from the row's OWN source clip and frame range, never from frames grabbed out of a draft. If an eye fix was built on an old source, the conform must refuse it.
- Output: same resolution, fps and pix_fmt; H.264 CRF 14–16; source audio stream-copied (md5 equal).
- Prove nothing else changed: mean abs diff outside the edit region vs the source is about 0.7–1.8/255 (codec noise).
- Before/after contact sheets plus a phone-size (≈392×220) sheet.

| Fix | Symptom | Recipe | Pitfalls |
|---|---|---|---|
| **Iris recolour** | Eye colour drifts from canon | Per-frame iris tracking inside a face gate, 3-frame smoothing. Soft mask = iris ∩ eyelid aperture − pupil − highlight − sclera. Shift hue/saturation to canon, keep the shading. Mask → 0 on blinks, drop the far eye in profile, 2-frame fades | Tracking drops out on head turns (re-detect per frame); green spill when the far eye hides |
| **Plate patch** | Wrong background feature (e.g. a forked trunk) on static shots | Fix the canonical still first (edit the region only), export a soft mask. Composite the plate through the mask with a per-clip colour gain from a feathered ring. Carve the mask where the foreground moves in (diff vs frame 0, dilate, soft edge) | Moving shots → re-generate from the fixed stills instead |
| **Paint-out** (teeth, marks) | Canon says absent, model shows it | Per-frame region mask stabilised with optical flow. Fill from the same frame's surrounding material with shading + grain, ~2 px feather. Large changes: hand-key 2 frames, track with flow | Flat fill vs textured clay; flicker at the clean→patched boundary |
| **Clone patch** | A small static region is wrong for N frames | Clone a clean frame's rectangle, smoothstep feather, per-frame colour offset from a static ring, alpha fade-in | Stop before moving foreground enters the rect |
| **Particles** (embers, smoke) | Effect too weak or missing | Per-frame subject contour (median background + colour mask). Spawn additive-halo particles with lifetimes and taper. Never on faces | Keep counts low; don't cover canon marks |
| **Slowdown "hold"** | A beat is too short to read | Optical flow (DIS or `minterpolate mci`), ≤ 2× on any range, ease in and out. Never a freeze | Check limbs, horns and teeth at 1:1 for warping |
| **Punch-in / crop** | Detail unreadable on a phone, or an unwanted element at the frame edge | Crop from source + Lanczos upscale (≤1.3× invisible, ≤1.7× briefly). Smoothstep over ≥ 8 frames, or a straight cut-in | Re-shift SFX if frames were added |
| **Impact cut** | The model inserts a wrong beat after an impact (e.g. the mouth closes before the teeth fly) | Cut on the contact frame into the next shot's action already in progress. SFX on the contact frame, optional 2× slowdown on the last 4–6 frames | The next shot must already show the consequence |
| **Trim / row removal** | Flash, repeated action, head reset | Move in/out; remove a flash-only row; re-sync dialogue | Re-check the seams |
| **Salvage** | A repeated word or extra burst | Drop the burst range, 2–4 frame flow morph across the gap, lay the locked voice per clause | Judge ear check |
| **Insert shot** | A handling beat keeps failing (prop floats) | Cut in a close-up insert of the hand/prop action from existing material and cut around the failing range. An insert costs zero only from existing material; a new insert goes through the normal still, spend and take gates | Insert must match light and hand |
| **Scrim** | Card text hard to read on a phone | Blurred rounded-rect, ~35% black, eased in/out under the text; text unchanged | Assert every line fits the safe width |
| **Text removal** | Text breaks the language rule | Textless source first; else inpaint flat areas or fill from a static plate | Eye-check for leftover nubs |
| **Transitions** | Hard opening or act seams | 6–8 frame dissolves, page-flip, slowdown into the title | Not over live dialogue |

Text and titles are rendered with an imaging library (e.g. PIL) using the series fonts, never with ffmpeg drawtext. Verify every diacritic at 2× zoom.
