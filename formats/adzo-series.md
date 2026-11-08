# Adzo series (pixel mascot episodes)

![Ep1 Round 2](../examples/adzo-series/ep1-round2.jpg)
![Ep2 Ask Adzo](../examples/adzo-series/ep2-ask-adzo.jpg)
![Ep3 Day in the Life](../examples/adzo-series/ep3-day-in-life.jpg)

**What it is:** repeatable episodes starring pixel Adzo (hoodie with a purple P), narrated in Adzo's British voice. The PostSocial icon fighter does the action. There are three formats so far:
- **Round N:** Adzo is the ring announcer. PostSocial fights a chore boss (Ep1: the content calendar).
- **Ask Adzo:** a question card, Adzo answers, then an animated proof plays.
- **Day in the life:** clock-stamp chapters (7 AM to 9 PM) while Adzo works and you do nothing.

**Use it when:** a PostSocial feature fits a character bit, or to answer a question from the comments.

**Examples:** `reels/adzo-series/out/Ep1-Round2.mp4`, `Ep2-AskAdzo.mp4`, `Ep3-DayInLife.mp4`. Scripts: `reels/adzo-series/SCRIPTS.md`.

**Template to copy:** `reels/adzo-series` (Remotion). `src/kit.tsx` holds Adzo (pose timeline), Captions, Label, Slam, ClockStamp, PlatformGrid, WeekStrip, ApproveCard, Chat, EndCard, CommentCTA, Boss and Hud. Covers: `src/Cover1-3.tsx`.

## Steps
1. **Pick the episode type** and write the table (Adzo line, then what's on screen) in `SCRIPTS.md`. Every claim comes from postsocial.xyz.
2. **Voice:** Adzo `A7GyHQi8Axns1jhMLQDz` via `say.py`. Transcribe to `src/words-*.json`.
3. **Build** a new `EpN.tsx` from the kit. Pick poses from `public/adzo/` (25 poses: mic, think, point, laugh, laptop, coffee…).
4. **Register** it in `src/Root.tsx` and render it, then loudnorm.
5. **Cover:** `CoverN.tsx`, with an eyebrow ("ADZO · EPISODE N"), a headline, one proof visual and Adzo in the corner.

## Notes
- Turn on the AI-content label.
- Never flip Adzo images (the P turns into a q).
- Adzo isn't used in talking heads or on reference-remake cards.
- New poses were made with fal nano-banana (`brand/adzo/gen_pose.py`). That's paused with the fal budget.
