---
name: product-demo-video
description: >-
  Use when building, rebuilding, or reviewing a product/feature demo, walkthrough,
  launch video, or hackathon submission video from screen captures, slides, Remotion
  scenes, or voiceover ("làm video demo", "quay demo sản phẩm", "product demo video").
  Locks visuals beat-by-beat to narration with beat maps, camera grammar, highlights,
  Remotion/FFmpeg recipes, and midpoint-frame QC.
---

# Product Demo Video — direction & editing rules

The demo's job is to make the product *understandable and believable* to a
first-time viewer. The most common failure (and the one that gets demos
rejected by their owner) is narration talking about a specific feature,
finding, or number while the screen shows a generic page, an unrelated
terminal, or a slow decorative pan. Every rule below exists to prevent that.

## The lockstep law (non-negotiable)

**The frame shows what the sentence says, at the moment it says it.**
Before choosing any visual, split the voiceover into beats (sentence or
clause level) with real timings, and give every beat a *named visual target*:
the exact UI element, card, line of text, or object the sentence is about.
If a beat has no visual target, rewrite the beat or the visual — never let
narration float over unrelated footage.

## Beat map first, always

1. Lock the VO script and generate/record the audio FIRST; measure real
   durations (TTS word counts lie).
2. Produce a beat table: beat #, time range, spoken text, visual target,
   camera move, highlight, super (if any). Build only from this table.
3. One idea per shot. A shot change happens when the sentence's subject
   changes — not on a fixed timer, not when a pan finishes.

## Camera grammar for screen captures

- **Establish, then punch in.** Open a new surface wide for at most ~2–3 s so
  the viewer can orient, then CUT (not slow-zoom) to a tight crop of the
  element being named, for the rest of its beat.
- Tight crops come from high-resolution captures; crop the region at 40–60%
  of frame width so UI text stays readable at final resolution. A gentle
  push-in (≤5% drift) during a hold is fine; decorative pans across dense
  pages are not — the viewer's eye has nowhere to land.
- Give the result a beat to register: after a reveal (verdict, PASS, price),
  hold the frame ~0.5–1 s past the sentence end before moving on.
- Cut dead air and navigation. No login screens, loading, or setup that adds
  no information.

## Highlights and supers

- **Highlight the exact element** the sentence names: an outline box in the
  product's accent colour around that card/line/value, for exactly its beat.
  One highlight at a time. Bake highlights into the source image when the
  camera crops freely, so the box tracks the element at every zoom level.
- **Numbers rule:** any number the narration speaks — price, count, score,
  duration — must be *visible on screen in the same beat*, enlarged or
  highlighted. If the UI renders it small, zoom to it AND add a large
  lower-third super (e.g. "$8.30 — full-episode run"). A spoken number with
  no visible number is a defect.
- Keep overlays minimal otherwise: captions + the current highlight + at
  most one super. Clutter competes with the product.

## Honesty of the footage

- Show the product's real state. If the UI is visibly broken in the capture
  (dead player, broken images, placeholder junk), that is a PRODUCT bug:
  fix the product and re-capture. Never ship broken-UI footage while calling
  it a minor footnote in the delivery note — on screen it reads as "the
  product doesn't work", and it will dominate the viewer's impression.
- Redactions (client names, secrets) must be measured to the exact text
  bounding box and contained inside the surface they sit on; a patch that
  spills past a card edge is itself a visible defect.
- A typeset "terminal card" is acceptable only while the narration is about
  issuing the command; the moment the narration moves to results, show the
  results surface.

## Captions

- Burned-in captions AND a sidecar .srt. Chunk to ≤ ~12 words / ≤ 2 lines
  per caption; verify rendered size at FINAL resolution (subtitle engines
  scale against a small reference canvas — a "21pt" style can explode;
  proof-frame it before the full render).

## QC protocol (before delivery, every time)

1. Extract one frame per beat at its midpoint. For each, check:
   (a) the named element is in frame and highlighted;
   (b) any spoken number is visible;
   (c) no unrelated content dominates the frame;
   (d) captions ≤ 2 lines, legible, not covering the target;
   (e) redactions invisible at normal viewing size.
2. Check audio: VO present on every beat, levels sane (mean ≈ −16 dB,
   peaks < −1 dB), total runtime inside the required limit.
3. Watch the full cut once end-to-end. A demo that was only spot-checked
   at segment level is not QC'd.

## Anti-patterns (all seen in the wild, all rejected by owners)

- Slow pan over a dense results page while the VO names three different
  findings in three different corners of it.
- Terminal/results slide shown during a narration beat about something else.
- Cost/results spoken with the figure nowhere readable on screen.
- "Minor known issue" disclosure for a glaring visual breakage instead of
  fixing and re-shooting.
- Feature list read over a logo slide when the product UI could show each
  feature at its beat.

## Motion-graphics path (Remotion)

Use **FFmpeg** (below) when assembling static captures or screen recordings with crops,
boxes and burned captions. Switch to **Remotion** (`remotion-dev/remotion`) when the demo
needs smooth animated UI callouts, zoomed cursor/spotlight choreography, kinetic numbers,
animated code/data scenes, or branded title/end cards at 60fps:

- Install official agent rules per project (`npx remotion skills add`, from
  `remotion-dev/skills`) rather than globally so React video rules do not pollute non-video
  sessions; validate any installed skill directory with `skill-miner/validate_skills.py`.
- The lockstep law and beat table still govern every `<Sequence>`: lock VO first, map each
  beat's measured start/end seconds to exact frame numbers (`Math.round(sec * fps)`), render
  midpoint proof stills (`npx remotion still`) for the QC protocol above before final MP4
  export.

## ffmpeg recipes (static-capture based demos)

- Tight crop with drift: `scale=<2x>,crop=1920:1080:x='X0+dx*t/D':y='Y0+dy*t/D'`
- Bake a highlight into a still: `drawbox=x=..:y=..:w=..:h=..:color=0xdc2626:t=5`
- Beat super: `drawtext=...:enable='between(t,A,B)'` with a boxed background.
- Assemble beats as separate sub-clips, concat, then lay VO by absolute
  `adelay` offsets from the beat table; burn captions last.

Sources consulted: Advids software-demo guide (dynamic callouts, zoom to UI
elements), Weet knowledge-base video guide (zoom to the part that matters,
minimal overlays), YC demo guidance via What a Story (cut dead air, show the
actual product, give results time to register), Teleprompter demo guide
(show don't tell, visuals reflect reality), ngram/FocuSee practitioner
write-ups (smart zoom follows the action; callouts and spotlights direct the
eye). Plus the project owner's direct feedback, which outranks all of them.
