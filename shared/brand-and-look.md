# Brand and look

## Pentridge (the default)
- **Colors:** black `#000000` background, card `#0a0a0a`, border `#262626`, ink `#fafafa`, accent purple `#a855f7` (strong `#9333ea`, soft `#c084fc`), success green `#3dbb72`, red `#ef4444`.
- **Type:** Geist for headlines (weight 800, tight negative letter-spacing) and Geist Mono for labels (all caps, wide letter-spacing). The fonts are in each project's `public/fonts`.
- **One accent:** purple is the only color besides black and white. Green is only for "posted" or "done" ticks.
- **Source of truth:** the values are copied into each Remotion project's `src/theme.ts`. Copy that file; never retype a hex value.

## When to break from Pentridge
For a **reference remake**, match the reference's palette, motion density and sound, and swap PostSocial purple in for its accent. Aki rejected a black Pentridge version of the trial-reels reel as "ugly" next to the cream reference. The approved v3 used cream paper, clay tiles and odometer numbers.

## Safe zones (9:16, 1080x1920)
- Nothing important above **y 240** (the TikTok and Instagram top bar) or below **y 1680** (captions and buttons). For HyperFrames captions, keep them between y 260 and y 1520.
- Covers: key content inside the 3:4 grid crop, **y 240–1680**.

## Real assets only
- Brand logos come from `brand/logos` (Simple Icons, LobeHub). Never redraw one.
- Product UI comes from real screenshots (postsocial.xyz/landing/*, the demo video, headless Chrome captures at 2x) or simplified UI cards built to look like the real screen.
- Agent logos: only apps listed on postsocial.xyz/docs/connect (Claude, ChatGPT, Claude Code, Codex, Cursor, Grok, Meta Muse, Hermes, OpenClaw).

## Characters
- **Pixel Adzo** (hoodie with a purple P): animated PostSocial reels only. Never in talking heads. Don't mirror the image, or the P turns into a q.
- **Human Adzo** (look B): the avatar influencer only.
- **Aki:** talking heads and the AI-video recasts. Keep Aki's face and Adzo off the cards inside reference remakes.
- **Never** the likeness of a real person other than Aki.
