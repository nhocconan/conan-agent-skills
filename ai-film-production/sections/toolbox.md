# Toolbox (generic)

Project overlays name the exact accounts, ports, launch commands and helper scripts. This page lists what
the method relies on and what each tool is for. Tools named here are overlay defaults (examples). Verify live model names and prices before each round.

| Need | Adopt | Notes |
|---|---|---|
| Silent action, plates, dialogue with native audio | Google Flow (Omni / Veo) | First route for every shot; one submit at a time; operator receipt before each submit ([02](02-route-decision.md)) |
| Image edits on stills (end frames, canon fixes) | Flow image model or an image editor | Edit the passed still; do not regenerate from scratch ([generation](generation.md) (o).5) |
| Locked TTS voices, voice design | ElevenLabs (TTS / voice design) | Render lines first; the locked WAV is the source of truth for lay-back |
| Paid video lane after Flow fails | ElevenLabs video (Seedance tiers) | Only with the failure evidence of [02](02-route-decision.md) §2.2; tier policy from the overlay |
| Cut, trim, mix, loudness, upload masters | FFmpeg (+ `loudnorm`, `alimiter`, `ebur128`) | Measure with `ebur128`; no `tpad` freeze holds |
| Text cards, overlays, thumbnails | PIL (or Remotion for animated titles) | Bake text from code; never let a video model draw text |
| Masks, comps, frame metrics | OpenCV / NumPy, `rembg` for cut-outs | 0-credit fixes in [04](04-fix-recipes.md) |
| Speech timing, transcript check, subtitles | Whisper-class STT | Measure onsets; check proper nouns against the script |
| Video + audio judging | A multimodal judge with sound | Never the builder ([00](00-roles-and-routing.md), [05](05-qc-and-review.md)) |
| Script, story, adaptation review | A strong text advisor | Advises; the lead decides and logs |

Do not adopt: lip-sync retargeting on cartoon animal faces (refused or failed); blind re-rolls; automation the overlay bans.
