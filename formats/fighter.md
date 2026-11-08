# Fighter (fighting game)

![Fighter reel 1 frames](../examples/fighter/fighter1.jpg)
![Fighter 2 frames](../examples/fighter/fighter2.jpg)

**What it is:** a fighting-game parody. The PostSocial app icon, with stroke-drawn limbs, fights a chore. Real platform icons walk in on legs and get KO'd, and each hit stamps them POSTED. A health-bar HUD, a combo counter, "FIGHT!" and "K.O." slams, all in Pentridge black and purple. About 30–40 s.

**Use it when:** PostSocial vs a pain (8 apps, the content calendar, captions, resizing). Aki's favorite format.

**Examples:** `reels/postsocial-fighter/out/postsocial-fighter.mp4` (reel 1, "Claude vs 8 apps") and `reels/postsocial-fighter/out/fighter2.mp4`. Script: `reels/postsocial-fighter/SCRIPT.md`.

**Template to copy:** `reels/postsocial-fighter` (Remotion). Timing lives in `src/timeline.ts`, the characters in `src/parts.tsx` (Hero, Opponent, Burst, PostedBadge), and covers in `src/Cover.tsx` and `src/Cover2.tsx`.

## Steps
1. **Pick the enemy** and the finishing move (one message to Claude posts everywhere).
2. **Script** the beats (intro, fight, combo hits, KO, CTA) in `SCRIPT.md`.
3. **Voice:** any approved voice, then whisper word times into `src/words*.json`.
4. **Timeline:** put every hit on a word in `src/timeline.ts`. Opponents use their real icons from `public/icons`.
5. **Render:** `npm run render`, then loudnorm.
6. **Cover:** the HUD bar (POST SOCIAL vs the enemy), a big title and the hero hitting an opponent.

## Notes
- Sound effects are synthesized (`public/sfx`). No music; add a trending sound in the app.
- The new CTA wording applies (free web app, 2 social accounts, postsocial.xyz).
