# Avatar influencer

![Human Adzo influencer frames](../examples/avatar-influencer/adzo-influencer.jpg)

**What it is:** a HeyGen avatar of a casual creator at home (human Adzo, look B), filmed selfie-style in 9:16. A hook title, three numbered reasons and a CTA, with one-word captions and pop-up cards (real logos, a Notes-style ticked list, a fanned stack of the 8 platform icons). 60–70 s.

**Use it when:** a PostSocial reel should feel like a UGC creator video without filming Aki.

**Example:** `reels/postsocial-influencer/out/postsocial-adzo-final.mp4`. The script and pop-up plan are in `reels/postsocial-influencer/script.md`.

**Template to copy:** `reels/postsocial-influencer` (`gen.py` builds `hf/index.html`: the talking head, captions and pop-ups, keyed to whisper word times).

## Steps
1. **Script:** a hook line, "three reasons", then the CTA (free web app, 2 social accounts, postsocial.xyz). Write a pop-up plan table: the line, then the pop-up.
2. **Avatar video:** generate the talking avatar from look B (`hf/assets/look-b.png`) through HyperFrames media-use (HeyGen). This costs credits, so plan with `--plan` first.
3. **Transcribe** the avatar audio to `hf/assets/words.json`.
4. **Edit `gen.py`:** the pop-ups and captions use `at('word')` lookups, and a missing word stops the build.
5. **Render** in HyperFrames, then loudnorm.
6. **Cover:** `reels/postsocial-influencer/cover/cover.jpg`.

## Notes
- Turn on the AI-content label.
- Pop-ups are built in HyperFrames, not generated.
