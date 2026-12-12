## (k) Measurement gates, prompt layers, stop rules (adopted 7 Dec 2026)

**Animatic gate (before any generation spend).** Per scene, assemble a cheap animatic first: 6-10 storyboard frames in script order + temp subtitles. Watch it **muted**; if the story doesn't read silently, fix storyboard/script before spending. Generation starts only on a passing animatic.

**Whisper transcript-diff gate (automated, pre-QC).** Before any sensory listen, transcribe each dialogue take's **native model audio** (Whisper or ElevenLabs Scribe, word timestamps) and diff word-by-word vs the locked script line. Any invented, dropped or changed word = take **rejected, no human listen**. This is the automated catch for invented dialogue. Runs **before** the sensory review in (g); the reviewer judges only transcript-clean takes.

**Measured audio verification (never by ear alone).**

- **SFX placement:** cross-correlate the SFX source file against the mix to find its exact ms position. Measure each SFX file's **onset offset** (file start -> actual sound start) and place at action-time minus onset; aligning by file start is systematically late. (In-house precedent: Tần Số 0 B1 tape correlation.)
- **Final master:** check loudness with FFmpeg `ebur128` — target ≈ **-16 LUFS integrated, true peak <= -1 dBTP** for social masters. Run `silencedetect` on the dialogue stem to catch unexpected dropouts before delivery.

**Seedance two-layer timestamp prompts.** For dialogue/performance shots, write each time segment in two layers: **physical** (shot size, composition, one visible action, timed start/end) + **subtext** (what the audience should feel that beat). Per Pixo's Seedance 2.5 timestamp-script method, dropping the subtext layer visibly flattens performance. For an A/B test, measure pass rate with vs without the subtext layer on the same shots before promoting to doctrine.

**The 6-try rule.** If one shot fails to connect/pass after **6 generation tries**, STOP re-rolling that staging. Re-stage instead: cut to the other character's reaction, show the action's result, or re-block the shot — then generate the new staging. Sits alongside the ladder in (b): escalate tiers per the ladder, but never past 6 tries on one staging. (Scar tissue: the 182,052-cr Lily standing-talk intro burn on @vecungcon was exactly this failure mode.)

**Appendix — source notes.** Items in (k) adopted from @yangleiocx3's AI-video guide (X article, 6 Dec 2026). Side facts: (a) the guide's Flow matrix = Omni Flash 1.2 + Veo 3.1 Lite — consistent with the FLOW MODEL LAW; still re-verify live before each run. (b) MiniMax H3's license excludes the US market — check before any US-facing use.

## (l) Guess beats, audio contrast, younger-kid framing (adopted 8 Dec 2026)

**Guess beats.** When the film asks the audience a question («Ai nấp gần đó?» — who is hiding?), the picture must give kids something to GUESS WITH: a **visible clue in frame** (a white tail tip beside the drum — a hint, not the reveal itself) and a **held beat of ~2–3 s** on that clue before the answer lands. A question with no clue and ~1.5 s to the reveal is a question kids only HEAR — they can't play. Audit every question / hide-and-reveal beat at script stage: clue visible? hold ≥ 2 s? If either fails, fix staging/pacing, not the line. Corollary: **prefer picture + hold over one more narrator explanation** — if the picture can show it, park the explaining line and give its seconds to the clue.

**Audio contrast, not level.** Never fix a quiet-feeling scene by raising the overall master. What lands is dynamic CONTRAST (thunder → near-silence → first raindrop on a leaf → rain thickening). Protect true quiet pockets: score drops out, **no narration over them**, and after loudnorm MEASURE the pockets — if normalisation filled one in, duck the programme around it by hand. Masters stay at the series target (Cổ Tích: ≈ −15.2 LUFS / TP ≈ −1.2).

**Younger-kid violence framing.** Sustained physical-domination shots (a paw pinning a character down for ~8 s) are cuttable for 4-year-olds: tell threat through RESULT + REACTION (the hammer falls, the surrender hand goes up) instead of a held domination close-up. Run the menace-staging audit in the same script-stage pass as the guess-beat audit.

## (m) Composite & static-shot animation standard (adopted 8 Dec 2026 — owner hard directive)

A composite or static-derived shot (plate composite, title/end card, graphic insert, held frame) must be **fully animated** — assembling stills and holding them is a defect, not a technique. Mandatory stack, as applicable per shot: camera motion (push/pan with measured easing), parallax between layers, character micro-motion (breathing, ear twitch, tail, blink-masked eye switches), animated particles (ember/flame, dust, rain), smoke drift, heat shimmer, fur/edge movement, light flicker on faces from in-scene sources, and SFX placed by cross-correlation measurement. The test is liveliness: a viewer must not be able to tell the shot apart from a generated one by its motion.

QC: composite/static shots are judged **in motion** inside the full-film viewer pass — **"slideshow feel" anywhere = blocking FAIL**. The QC package reports each composite's motion treatment explicitly, per layer (what moves, and how), not just the verdict. A static-derived card that would sit dead on screen is animated (camera, light, particles, timed graphic motion) or escalated to generation. Reuse excerpts of generated clips are true motion and meet the standard by construction, provided the source clip passes its own QC.

## (n) Replication-grade framing, first-frame and prompt-weight rules (adopted 10 Dec 2026)

**10% grid coordinate lock.** When a shot must match a reference (source clip, approved still, or a prior take), overlay a 10% grid on its keyframes and read the subject's geometry as numbers: head-top at X% of frame height, eye line at Y1–Y2%, shoulder line at S%, at each beat where the framing changes. Write those numbers into the prompt together with the camera law («fixed camera, no digital zoom») and state explicitly whether a framing change is the camera moving or the subject moving toward/away from it. Prose shot sizes («medium close-up») drift; measured percentages hold. Directly targets the framing-drift / camera push-in failure class.

**First-frame traps at split points.** A segment's first frame is a gate, not a by-product. Before any segment goes to generation, eyeball its first frame for: blink / half-closed eyes (a split landing mid-blink wastes the whole segment — shifting the cut ±0.07 s often rescues a clean open-eyed frame), motion blur, black frames, and baked-in contamination (stickers, platform watermarks, hard subtitles) — anything visible in frame 0 gets painted through the entire take. A contaminated first frame is regenerated clean, never fed in dirty. Applies to every multi-segment split and every frames-mode start/end still.

**Two-tier prompt-length routing.** Decide the tier before writing a word. **Close-up / micro-performance single takes** (face-led, one unbroken shot): LONG prompts pay — micro-physiology detail (pores, breathing, blink cadence, skin texture) is where the fidelity lives. **Full-body / action / multi-cut shots:** SHORT prompts, weight on strong verbs, weight transfer, beat timing and cut points — long texture blocks steal the model's attention and stiffen the action. Never carry a close-up texture block into an action prompt.

**Living motion sequence.** Write human (and humanoid) motion in physiological order: **eyeballs move first → eyelids follow a half-beat later → head turns → shoulders/neck engage → hair and clothing lag a final half-beat.** One line in the prompt, in that order, kills most of the puppet feel; motion written as a single simultaneous block reads as a mannequin.

Source: LiEvancool's 1:1 viral-video replication teardown (X article 2129933833927901184, reposted by @gelen5_young 2130804447668515071), evaluated by the owner 2026-12-10. NOT adopted: the article's Meta Muse Video platform limits (10 s generation cap, 720p/24fps native, ASCII-only upload filenames) — they do not apply to the Flow/Seedance lanes; the replication-of-beauty-videos use case itself stays rejected for Nina (beauty format killed 2026-12-01).
