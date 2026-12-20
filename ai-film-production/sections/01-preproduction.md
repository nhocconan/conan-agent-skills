# 01 — Pre-production: script, state chain, canon, manifest, animatic

Run all of this before the first paid take of an episode, and again (q.4, q.5) at every resume.

## (q) Story continuity gate
- **q.1 State chain.** One row per shot covering:
  who is present with body state (marks, costume, injuries); props and where they are; set, camera axis and screen direction; light and time of day; positions; entry and exit state.
  Add one column per recurring changeable thing (for example a mark count, a missing feature, prop state, water level). Source: the script, then DECISIONS overrides. A shot with an empty or conflicting row is not generated.
- **q.2 Seam rule.** A take is judged alone AND at its in/out seams against the previous and next accepted shots: state-chain fields, axis, light, audio. PASS alone is not KEEPER.
- **q.3 Cut audit.** After every assembly, one reviewer reads the cut against the state chain, one line per cut: expected vs seen. Look for teleports, things that vanish or regrow, and a character appearing before its cause. Run this before lip polishing.
- **q.4 Inventory first.** Before generating or rebuilding, list every passed or KEEPER take across ALL version folders (grep the verdict files), with path, md5, duration and usable range. Reuse beats regenerate. Log "why not reuse" for each new take.
- **q.5 Canon reconcile.** Diff the script canon against DECISIONS (newest first). Fix the script or log the conflict before building anything.

## 1.1 Staging and intent sheet
For every shot with movement or a staging goal, write one line each:
- **Intent:** what the viewer must understand, in plain words. Example: "the hero leaves the work area to REST in the shade", not "walks left".
- **Geography:** the landmark, its screen side, the camera side, and the path. If the destination sits behind the action area, the move will read as going INTO that area: redesign the geography (side-on camera, landmark close at one frame edge).
- **Reachability:** distance coverable in the clip length (≈ ⅓–½ frame width in 4 s at walking pace).
- **Count:** exactly one of each character. State it when a clone is possible.
Copy the intent line into every still, take QC and full-film brief for that shot.

## 1.2 Lines manifest and voices
- One canonical lines manifest (shot, speaker, text, master file) feeds generation, lay-back, QC briefs and subtitles. Never write a line from memory.
- Voices are locked per series (overlay). Re-renders update the manifest, so the SRT matches what is spoken.

## 1.3 Animatic and audience-reading checks (before generation spend)
- Muted animatic per scene: 6–10 frames in script order with temp subtitles. If the story does not read silently, fix it now.
- **Guess beats:** when the film asks a question, show a visible clue and hold it 2–3 s before the answer.
- **Opening:** a "why" tale may show the end state while the narrator asks why, then go back. Decide this in the script, not in the edit.
- **Audience framing** (overlay default; example: young children): tell threat through result and reaction, show recovery and avoid humiliation. Plan visual comedy as setup → reversal → callback with a quiet beat after the laugh.
- **Folklore & education** (overlay default): compare independent editions with source/locator/variant, separate sourced events from adaptation, and attest every proverb/quote (source + URL logged) or omit it. Give all required advisors the same dated treatment, source table and open questions separately (story logic, visual staging, family read-aloud) and resolve disagreements in DECISIONS before script lock.

## 1.4 Vendor guide file (before any prompt)
For each generator the round uses, keep a dated research file in the project with these parts:
- the vendor's current official guide, plus current best practice from other sources;
- a locked prompt template;
- a failure catalogue.
Re-check the guide at each round start and cite file + date in the brief ([generation (o).1](generation.md)).

## 1.4b Starting a new episode
1. Source the tale (research, sourced variants) and write the script with lessons + real, sourced proverbs; the advisor reviews it before recording.
2. Lock voices/casting, render locked lines (the lines manifest), build the animatic and the shot list with shot ids; every later note maps to a shot id.
3. The lead (through the generation operator) creates the episode's generation project; the overlay names account and project naming.
4. Round budget (overlay default; example: scene 1, 5–8 shots × ≤ 2 takes on the included lane; paid lane ≤ 2 takes per shot, logged with quote and charge).

## 1.5 Pre-spend checklist
- [ ] Owner/project bans and mandates read (DECISIONS, overlay).
- [ ] Budget for the round set. Per-generation balance checks are NOT required unless the overlay says so; reconcile once per round.
- [ ] Canon stills, voices, lines manifest and prompt template version locked.
- [ ] q.4 inventory and q.5 reconcile done.
- [ ] State chain + intent sheet complete for this round's shots.
- [ ] Watchdog armed for the queue.
