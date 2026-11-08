# Reference intake

Most new pieces start the same way: Aki sends a reel or carousel that works, and we make a PostSocial or personal-brand version inspired by it. This is the fixed process.

## What Aki sends (one message)
```
Reference: <link>
Angle: <what excites me about this, or the PostSocial feature to show>
Platform: TikTok carousel | Instagram reel | both
Talking head: <path to my take, or none>
```
If one of these is missing, ask for it in one line, except the talking head (default: none).

## What Claude does
1. **Save the reference** to `skills/reel-formats/references/<slug>/` and log it in `references/INDEX.md` (link, creator, why Aki liked it, stats if visible).
   - TikTok: open it in the built-in browser (Aki is signed in) and read the stats and slide images from the page's rehydration JSON.
   - Instagram: download with Apify (check the credit first) or have Aki send the file.
2. **Break it down** in `<project>/plan.md`:
   - a frame strip at about 8 fps (reels) or a contact sheet (carousels)
   - for reels, audio split with demucs: background level under the voice, sound on every motion
   - hook, structure beat by beat, caption style, pace, palette, type
3. **Check the claims.** Swap any feature PostSocial doesn't have (it posts, schedules, edits and reads stats; it doesn't reply to comments).
4. **Pick the format** from `SKILL.md`:
   - carousel → `formats/launch-carousel.md`
   - reel that should feel like the reference → `formats/reference-remake.md`
   - Aki's talking head attached → `formats/talking-head.md`
5. **Script or slide list**, led by Aki's angle. Get a one-line OK on the hook before building if the angle was unclear.
6. **Build, review, deliver** as in the format guide, then add it to `ready-to-post`.
7. **Test and log.**
   - Instagram reels: make 2–3 versions that differ in the first 3 seconds and the cover, post them as trial reels, and promote the winner after 48–72 hours.
   - TikTok carousels: post, then record plays, likes, saves and shares in `reels/stats/` after 48 hours.

## The reference library
`references/INDEX.md` lists every reference Aki has liked, so a quiet week can start from the backlog instead of a blank page.
