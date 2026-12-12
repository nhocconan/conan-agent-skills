## TOOLBOX

@0xCarrera (2128860499328618820): scene -> cutout -> effects -> polish -> MP4. Dialogue films: generate -> lay back -> assemble -> sensory QC (cutouts/FX/upscaling = post).

**Adopt:** [Remotion](https://github.com/remotion-dev/remotion) & [Remotion Skills](https://github.com/remotion-dev/skills) (in force: timeline scenes/titles, 13 fleet skills); [FFmpeg](https://github.com/FFmpeg/FFmpeg) (in force: measure, trim, lay back, mix, export); [Lottie](https://github.com/airbnb/lottie-web) (vector marks/titles, motion-design skill); [rembg](https://github.com/danielgatis/rembg) (cutouts, check edges); [Impeccable](https://github.com/pbakaus/impeccable) (critique graphics/titles; sensory judge grades film); [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) (@heli8866, 28 Nov: 20/124 cards in `product-demo-video`, 2 Dec).

**Reject:** [ComfyUI](https://github.com/Comfy-Org/ComfyUI) (rented-GPU ComfyUI banned; local ref only); 6 of @heli8866's 8 repos (duplicate/unlicensed).

**Reference:** [HyperFrames](https://github.com/heygen-com/hyperframes) (HTML-to-video), [Blender MCP](https://github.com/ahujasid/mcp-for-blender) (3D blocking), [Three.js](https://github.com/mrdoob/three.js) (3D inserts), [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) (polish: trial 720p/preview upscale, check flicker), [EffectCraft](https://github.com/storytold/effectcraft) (off-edit FX), [Meng To Skills](https://github.com/MengTo/Skills) (end-card type), [unslop](https://github.com/heydamir/unslop) (UI critique), [Taste Skill](https://github.com/Leonxlnx/taste-skill) (art direction), [Hallmark](https://github.com/Nutlope/hallmark) (AI cues), [CineCode](https://github.com/sarpstar/cinecode) (@heli8866, code scenes).

## Lane note — Google Flow / Omni

Use Flow (Veo/Omni) first for silent action/plates; lock continuity across cuts. Native Omni pairs Image + Voice Ingredients and keeps native audio; Seedance uses (a); both use QC gates. Use `flow-episode-factory` when available for Flow episodes. Prompting itself is governed by (o).1 (Omni/Veo dialects, Frames + Ingredients templates, settings table) and every pinned still by the (o).2 scene-logic gate + (o).3 provenance rule; no Flow generation for any shot with a tiger in frame. [Automation recipes](automation-recipes.md) (Oct) covers Flow scripts: section 3 "never stretch or mute" is Omni-only (never Seedance); verify live models (`omni-1.2-flash`, `eleven_v3`) and strip project voice IDs/local paths.
