# Playbook (animated, no mascot)

![Team](../examples/playbook/team.jpg)
![Counter](../examples/playbook/counter.jpg)
![News](../examples/playbook/news.jpg)
![Listicle](../examples/playbook/listicle.jpg)

**What it is:** four animated PostSocial formats in the fighter's look (black, one purple accent, Geist, a new beat every 1–2 s), mixing real screenshots and clips from postsocial.xyz with animated parts, narrated by Liam:
- **Team:** "I gave Claude a social media team": 8 platform staff badges flip from HIRED to SCHEDULED.
- **Counter:** "One message, eight platforms": a big counter ticks while platform cards slam into a stack.
- **News:** a news reaction (Meta Muse): the real headline, an orbit of icons, the docs page.
- **Listicle:** "5 things before Claude writes another post": a giant numeral per step with a real UI crop.

**Use it when:** explaining a PostSocial feature, a number, a news hook or a checklist, without Adzo.

**Examples:** `reels/playbook/out/Team.mp4`, `Counter.mp4`, `News.mp4`, `Listicle.mp4`. Scripts: `reels/playbook/SCRIPTS.md`.

**Template to copy:** `reels/playbook` (Remotion). `src/pb.tsx` holds Panel, Shot (screenshot with a camera move and highlight marks), Clip, AgentTile, StaffBadge, BigNumber, Orbit, StepHeader and StepDots. Covers: `src/Covers.tsx`.

## Steps
1. **Pick the format** and write the voiceover and on-screen table in `SCRIPTS.md`. Every claim comes from the site or docs.
2. **Voice:** `python vo/say.py vo/<name>.txt vo/<name>.mp3` (Liam by default). Transcribe to `src/words-<name>.json`.
3. **Real material:** screenshots in `public/shots`, product clips in `public/clips`, agent logos in `public/agents`.
4. **Build** `src/<Name>.tsx` from `pb.tsx` and `kit.tsx`, register it in `src/Root.tsx`, render it, then loudnorm.
5. **Cover:** add a `Cover<Name>` to `src/Covers.tsx`.

## Notes
- Agent logos only for apps on postsocial.xyz/docs/connect.
- The older CTAs say "comment TEAM/POST/MUSE/FIVE". Use the new CTA wording for new reels.
- `Carousel.tsx` in the same project renders carousel slides (`HF-1…`).
