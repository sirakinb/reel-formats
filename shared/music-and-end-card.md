# Music bed and end card

Every @sirakinb reel since 4 Dec 2026 gets a quiet licensed music bed and ends on the Automation Hour card. Aki asks for both when they're missing.

## One command (any finished reel)
`templates/photo-open/finish.sh IN.mp4 OUT.mp4 OPEN.png OPEN_UNTIL CARD.png CARD_AT MUSIC.mp3`
- Pass `-` to skip the open, the card or the music.
- It writes `OUT.mp4` at -14 LUFS, `OUT-phone.mp4` (720p) and `OUT-cover.jpg` (frame 0).
- **CARD_AT** is when the last word's sound has died. Read it from a 10 ms loudness envelope: the drop to the room-tone floor, about 0.05 s after Whisper's end time.
- The card fades over 0.35 s and holds 3 s.
- In Remotion projects (the RPN kit) the end card is the `EndCard` component plus `src/tail.json` `{"tail": 3.6}`. Start the fade 0.15 s before the take ends, so it never dips through black.

## Music
- **Library:** the HeyGen audio library cues, licensed with no credit needed. They live in `Otto/reels/skills-explainer/templates/animated-science-explainer/series/science-explainer/kit/sound-licensed/music/`; that folder's README lists each cue's mood.
- **Use a different cue per reel in a series:**

| Cue | Mood | Used on |
|---|---|---|
| `close.mp3` | pulsing pluck arpeggio, pads | Cursor is now Grok Build |
| `explain-bed.mp3` | marimba-like pluck, warm pad | Automations still run on a clock |
| `origins.mp3` | clean guitar arpeggio, light shaker (65 s, loop it with a crossfade) | The best AI agent I've used |
| `aftermath.mp3` | sparse reflective piano | 23-hour trading starts today |
| `cold-open.mp3`, `cosmic.mp3`, `build-strike.mp3`, `title-swell.mp3` | dark pads, vast pads, a build to a peak, one swell | not used yet |

- **Level:** bed `loudnorm=I=-31:TP=-9:LRA=5`. Mix with `amix=normalize=0`, then `loudnorm=I=-14:TP=-1.5:LRA=11`. That puts the bed about 14–17 dB under the voice. Fade in 0.4–0.6 s, and fade out over the last 2.2 s, so it dies on the end card.
- **Looping a short cue:**
  `[0]atrim=0:56[a];[1]atrim=4:44[b];[a][b]acrossfade=d=3:c1=tri:c2=tri`
  `finish.sh` uses `-stream_loop -1`, which is fine for cues that loop cleanly.
- **TikTok drafts:** the bed is baked in, so it survives every platform. A trending sound can still be added in the app.

## End card
- **Image:** `templates/photo-open/automation-hour.jpg`, the Automation Hour promo (Thursday 7 pm EST).
- **Build:** `node templates/photo-open/endcard.mjs --img automation-hour.jpg --out endcard.png` lays it out full width over a blurred, darkened copy of itself.
- **No extra text.** Aki removed a "Free Automation Hour every Thursday… Link in bio" line, because the card already says it.
- **Aki's own CapCut end card:** if it's already in the take, keep it untouched instead.
