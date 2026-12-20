# AI skit

**What it is:** a short, phone-filmed comedy bit about using AI, with Aki playing the person, the AI, or both. A POV line on screen at frame 0 states the whole premise ("How people who ask ChatGPT everything sound to me:"). The bit then repeats the joke in new settings, with a punchline every 5–8 s. It can also be a 5–10 s loop with one line of text. No b-roll, no music bed unless the bit uses a sound.

**Use it when:** Aki has a real joke about AI habits that builders recognise: token limits, the context window, "make it shorter", agents asking for permission, waiting for Claude to finish. About one a week, as the reach post.

**Why it works:** in the Dec 2026 study, humor about AI had the highest reach per follower of any topic (a median of about 200 views per follower), because people tag friends. Skits and talk-to-the-AI bits from accounts with under 50K followers reached 6–22M views. See `research/viral-ai-2026-12/REPORT.md` in the Otto workspace.

**Approved example:** none yet. Add frames to `examples/ai-skit/` after the first one Aki approves.

**Template:** no Remotion needed. Captions and cuts use the talk-to-Claude build (`reels/inbox-assistant/build.py` makes ASS captions from `words.json`), and `templates/quick-cleanup/cut.py` makes the cuts and loudness.

## Steps
1. **Premise in one line.** If it doesn't land as text alone, it won't land as a video. Write three versions and pick the one Aki laughs at.
2. **Beats:** a list of 4–8 situations, each one line of dialogue and a punchline. The same joke escalates; don't change the premise halfway.
3. **Aki films** on the phone, unmirrored. Change location or outfit between beats if Aki plays two roles. Each beat is one take.
4. **Cut** with `cut.py`. Remove the dead air between beats; keep the reaction pauses.
5. **Text:** the POV line at frame 0, inside the 3:4 crop, for the whole video. Word captions only if the dialogue is hard to hear.
6. **Sound:** Aki's voice. A licensed sound only if the bit needs it. No music bed, no end card. This is a reach post.
7. **Cover:** frame 0 (the POV line on the first beat). No photo-title open.
8. **Caption:** one line, or the POV line again, plus five hashtags. No CTA: skits travel without one.

## Notes
- **Jokes about habits, not about people.** No real person's likeness besides Aki. No slurs or bait to make an AI say something offensive. Strangers and coworkers appear only with their consent.
- **Aki is never the hand-coder or the beginner trader in the bit.** The joke can be on the AI or on a type of user.
- **Keep it to about one skit in five posts.** Skits bring reach; news and lists bring trust.
