# Covers

Every finished reel gets a 1080x1920 cover. Examples of every kind are in `examples/*/cover-*.jpg`.

## Layout
- Key content inside the 3:4 grid crop: **y 240–1680**.
- An eyebrow label in Geist Mono (purple soft, wide letter-spacing), a big Geist 800 headline, then an accent line in purple.
- One visual that proves the headline: platform icons with green ticks, agent tiles, a big number, a timeline, the hero vs a boss.
- `POSTSOCIAL.XYZ` in mono at the bottom of PostSocial covers.

## Kinds
| Kind | When | Example source |
|---|---|---|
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
