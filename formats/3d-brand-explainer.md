# 3D brand explainer (style sampling) and its vertical cut

![Skills explainer vertical frames](../examples/3d-brand-explainer/skills-vertical.jpg)

![2:1 film frame](../examples/3d-brand-explainer/draft-2x1.jpg)

**What it is:** a cinematic 2:1 concept film (about 3 minutes) built from a HyperFrames style-sampling template, with 3D shots, custom boards and Aki's cloned voice. It's then cut into a 9:16 reel: the film sits in a cropped window, with a headline per segment above it and word-by-word captions below.

**Use it when:** a big idea deserves a short film (for example, "Why AI wants the rules in your head") and there's time for a multi-stop build.

**Examples:** the film `reels/skills-explainer/skills-film/renders/skills-in-your-head-draft.mp4` and the vertical cut `reels/skills-explainer/vertical/skills-vertical.mp4`.

**Templates:** `reels/skills-explainer/templates/` (3d-brand-explainer, animated-science-explainer, collage-explainer). The vertical cut is built by `reels/skills-explainer/vertical/gen_vertical.py` from `plan.json`.

## Steps
1. **Pick the template with Aki.** Check the topic against each of the three. 3D Brand was chosen and reframed as a product walkthrough.
2. **Script** to the template's skeleton, then run `tools/script_stats.py --minutes 3`.
3. **Voice:** Aki's ElevenLabs clone through `tools/eleven-tts.mjs` at speed about 0.87 (about 162 wpm). The HeyGen clone is canceled.
4. **Boards and shots:** draft the 3D shots, make custom boards, write the EDL, then run `assemble`, `check_defaults` and lint. Stop for Aki's review at the storyboard.
5. **Render the film**, then re-time the shots that land late.
6. **Vertical cut:** split the film into segments (`seg0–4.mp4`), write a headline per segment in `plan.json`, and run `gen_vertical.py`. Keep text between y 260 and y 1520.
7. **Cover:** `reels/skills-explainer/vertical/cover`.

## Notes
- This is the slowest format: several stops with Aki. The full log is in `reels/skills-explainer/skills-film/LOG.md`.
- The process runs through the HyperFrames skills (`hyperframes`, `style-sampling`).
