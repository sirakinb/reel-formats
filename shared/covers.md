# Covers

Every finished reel gets a 1080x1920 cover. Examples of every kind are in `examples/*/cover-*.jpg`.

## Layout
- Key content inside the 3:4 grid crop: **y 240–1680**. Frame 0 of the video is the cover: platforms that can't take a cover image (TikTok scheduled posts, Threads, X) show it.
- The headline is exactly what Aki asks for. No eyebrow or kicker tags (Aki removed "PROMPT IN CAPTION" and "BACKEND MIGRATION").
- Older PostSocial graphic covers: a big Geist 800 headline, then an accent line in purple.
- One visual that proves the headline: platform icons with green ticks, agent tiles, a big number, a timeline, the hero vs a boss.
- `POSTSOCIAL.XYZ` in mono at the bottom of PostSocial covers.

## Kinds
| Kind | When | Example source |
|---|---|---|
| **Photo-title open** (current @sirakinb default) | RPN talking heads and green-screen news | `templates/photo-open/open.mjs` (any reel) or `makePhotoTitle` in `templates/rpn-talking-head/rpn.tsx`. A person or product photo in the top half over a blurred copy of itself, Bebas Neue uppercase headline in white, one phrase in Pentridge purple `#7c52ff`. Examples: Elon ("CURSOR IS NOW / GROK BUILD"), Buffett ("23-HOUR TRADING / STARTS TODAY"), Grok Bot agent cards ("THE BEST AI AGENT / I'VE USED") |
| Dark-panel cover | Before 5 Dec; still fine when there's no photo | `makeTitle` in `rpn.tsx`: a dark panel, Geist Black headline in white with the key word purple, one black line in a white pill underneath |
| Graphic cover | Animated reels (fighter, Adzo, playbook) | `reels/adzo-series/src/Cover1-3.tsx`, `reels/playbook/src/Covers.tsx` |
| Photo cover | AI video or footage reels | `PhotoCover` in `reels/playbook/src/Covers.tsx`: a frame from the source clip, a dark gradient and the reel's own title |
| Talking-head cover | Aki on camera | `reels/gpt-image-26/th/src/Cover.tsx` |
| HTML cover | HyperFrames reels | `reels/own-agent/cover/cover.html` |

## Steps (Remotion)
1. Add a `Still` (or a 1-frame `Composition`) to `src/Root.tsx`.
2. Reuse the reel's own kit components in their end state by passing negative start times.
3. Render: `npx remotion still src/index.ts CoverX out/coverX/coverX.png`, then convert to JPG with `sips -s format jpeg`.
4. Look at it. Check that no face sits under the headline. If it does, push the photo down (the `drop` prop) and fade its top edge into black.

## Lessons
- Take photo frames from the **raw** clip, not the final render, so the reel's title bar isn't baked in twice.
- Don't mirror Adzo poses.
- Headlines: the reel's hook or title, in sentence case, 3–9 words.

## Photo-title open: details
- **People:** only when Aki asks for that person (Elon for Grok Build, Buffett for trading). Use a public-domain or CC photo from Wikimedia Commons and check the licence through the API (`prop=imageinfo&iiprop=extmetadata`). Prefer US government photos, which are public domain. Note the credit in the reel's caption file. Never imply the person endorses anything.
- **Small photos:** show the photo at its own size over a blurred copy, with the sides feathered (`photo.h` / `--h`), so it stays sharp.
- **Grid crop:** keep the face below y 240.
- **Accent:** the product or number phrase ("GROK BUILD", "23-HOUR", "BEST"). Aki picked purple over white for it.
- **Timing:** hold the open until the next scene change (2–8 s) with a 4% push-in, then fade it over 0.12 s.
- **Day-of posts:** reword for the posting day ("STARTS TODAY", not "STARTS SUNDAY", when it goes out on Sunday).
- **Replacing a cover after render:** `finish.sh` puts a new open over a finished video without rebuilding the project.
