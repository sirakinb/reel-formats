# Reference remake

![Trial reels frames](../examples/reference-remake/trial-reels.jpg)
![ChatGPT runs your Instagram frames](../examples/reference-remake/chatgpt-instagram.jpg)

**What it is:** Aki hands over a reel that works, and we make a PostSocial version that **feels** like it: the same palette, motion density and sound design, with PostSocial purple as the accent and PostSocial's real features. It's not restyled into black Pentridge.

**Use it when:** Aki sends a reference link and says "make one like this".

**Examples:**
- `reels/trial-reels/out/trial-reels-v3.mp4`: "Claude can now post trial reels", after @getripping. Cream paper, clay tiles, odometer numbers that never stop ticking, bar races, cards flying in and landing, debris bursts, highlight boxes behind caption words. Caption: `reels/trial-reels/caption.md`.
- `reels/gpt-connector/out/chatgpt-runs-instagram.mp4`: "ChatGPT can now run your Instagram", after the @borja.obeso Pozy reel. A dark 3D plug-into-socket opening built in Three.js, then cream prop scenes and an italic serif caption. Caption: `reels/gpt-connector/caption.md`, plan: `reels/gpt-connector/plan.md`.

**Templates to copy:** `reels/trial-reels/gen2.py` (motion vocabulary plus one SFX track written alongside the motion) and `reels/gpt-connector/gen.py` (adds the Three.js opening). Sound pack: `reels/trial-reels/sfx.py`.

## Steps
1. **Download the reference** into `ref/` with Apify. Transcribe it, make a frame strip at about 8 fps, and split the audio into voice and background with demucs.
2. **Write the breakdown** in `plan.md`: the look per section, caption style, pace, and how far the background sits under the voice and where it peaks.
3. **Check the claims.** Swap any feature PostSocial doesn't have. For example, PostSocial doesn't reply to comments, so "replies" became "stats".
4. **Script** to the reference's length and beat count. Voice it with Aki's clone (speed it up if the reference is fast) and transcribe it.
5. **Build** by copying `gen2.py` or `gen.py`. Rebuild the reference's motion vocabulary and put a sound cue on every motion event.
6. **Render**, compare side by side with the reference, and iterate. Trial reels took three versions.
7. **Cover:** a designed card or UI crop. No Aki face and no Adzo on the cards.

## What Aki approved and rejected
- Rejected: v1 of trial reels, which used static black Pentridge cards with light motion.
- Approved: v3, which copied the reference's density and its soft thock and click sound design.
- Aki chose "comment POST and I'll send you access" for these, so flag that DM automation has to be live.
- Use Three.js inside HyperFrames for 3D shots instead of AI video (no budget).
