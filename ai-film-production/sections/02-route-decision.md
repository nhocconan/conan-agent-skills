# 02 — Route decision per shot

## 2.1 Decision tree
```
shot needs footage
 0. A passed take or usable range already exists?            -> REUSE (trim, insert, cutaway). 0 credit.
 1. DEFAULT GENERATOR (overlay; e.g. Flow Frames, 4 s, 720p)  needs: both stills gated, template filled, lock held.
    take FAILS QC -> classify the defect (2.3), change ONE variable:
      a. defect is in a time range or small region           -> 0-CREDIT FIX (04): trim, slow, crop, comp, cut on impact.
      b. defect comes from the stills / geography            -> REDESIGN STILLS (closer end, ground contact, 2nd character,
                                                                wider frame, new geography), same generator.
      c. defect comes from the prompt (extra action, prop     -> REWRITE PROMPT (motion only, one beat), same stills.
         telekinesis, two beats)
      d. account/session block (unusual activity)            -> COOL DOWN, same inputs. Never "fix" a block by rewording.
 2. SAME FAILURE SIGNATURE TWICE on one beat                  -> CHANGE ROUTE, not wording. Order:
      redesign stills -> 0-credit edit/cut -> PAID LANE -> drop or replace the beat. Never a third identical take.
      Try a free cut or comp first for local defects; after two matching failures stop that approach. Account blocks never count.
 3. PAID LANE (overlay; e.g. a video model on another vendor) only with a documented failure list (take ids, defect, refusals)
      AND a real fix on the default generator tried, with repeated failure. Tier order and cap from the overlay.
      One take per tier per shot, judged before the next.
 4. DROP OR REPLACE THE BEAT                                  when the action is inherently unplayable (e.g. a human gesture on an
      animal, two actions in 4 s) or fails across two routes. Keep its story function (joke, lesson), not the form.
```

## 2.2 Evidence needed before each branch
| Branch | Must be written in the brief |
|---|---|
| Generator | Stills gate PASS, template version, intent line, one canon exclusion max |
| 0-credit fix | Verdict usable range; the fix keeps the seam and the beat's meaning |
| Redesign stills | Verdict text naming the still as the cause (e.g. distant end frame → clone) |
| Paid lane | Failure list + the fix already tried + the tier + the cost cap |
| Drop/replace | Two routes failed with the same signature + a root-cause sentence |

Worked patterns:
- **Same hold twice** (e.g. a closed-mouth hold at an impact) → cut on the impact frame into the next shot (0 credit).
- **Gesture the species cannot do** fails repeatedly → replace it with a natural action that keeps the beat's function.
- **Travel reads as the wrong direction** → geography redesign (side-on, landmark close), then re-gate.

## 2.3 Failure catalogue (symptom → cause → fix; still and end-frame failures: [generation (o).5](generation.md))
| Symptom | Cause | Fix |
|---|---|---|
| Refusal "third-party content" on an animal | Lone character in medium/close framing reads as a famous film character | Wider frame (subject ≤ ~⅓ height), keep a 2nd character, drop iconic beats; after 2 refusals change tool |
| "Unusual activity" block | Service refusal | Pause submissions. Record the UI message, pending jobs and any refund notice. Respect service restrictions and cooldowns. Retry only if permitted, once after the configured wait. If still blocked, continue independent work and report. Never rotate identities to evade a block. |
| Teeth/marks regrow against canon | The prompt lets the mouth open or the model re-completes | "Lips stay shut"; paint-out comp ([04](04-fix-recipes.md)) |
| Static hold > 0.3 s in the tail | Too much time for one beat | Trim to the usable range; end the prompt with a continuing micro-motion |
| Background objects pop in | Background not locked across sets | "Background stays exactly the same, no trees appearing"; stills with a locked BG |
| Download not confirmed | Operator cannot list the download folder | Harvest-only job (find tile, download once) + filesystem check; never regenerate |

## 2.4 Paid-lane notes (generic)
- Failure list (one line per take): `shot | route | take id | defect (timecode) | fix tried | why the next free route fails`. Cap per shot from the overlay (default ≤ 2 paid takes; a 3rd needs the owner).
- Read the model label back exactly before submitting (no prefix match). Audio off when the voice is laid back later.
- Quote ≠ charge: log both. Reconcile a timeout through the provider history before retrying.
- Short audio references (< ~1.8 s) fail: pad the upload copy to ≥ 2.1 s total, keep the original for lay-back.
- Timeline prompts fill every second to the end; never name an absent character as an actor.

## 2.5 Stop rules
- Six tries on one staging → stop and re-stage (reaction shot, show the result, re-block).
- Below 50% pass in a scene batch → fix the recipe before the next scene.
- Detail simplification ladder: [continuity (p).5](continuity.md).
