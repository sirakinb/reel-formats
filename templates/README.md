# Templates

Working code for the newest formats, so the skill works in any project. Copy a folder into your project, then follow its format guide.

| Folder | Format guide | What's in it |
|---|---|---|
| `rpn-talking-head/` | `formats/rpn-talking-head.md` | Remotion project. `rpn.tsx` kit (Clip, Still, Doc, Logos, CreditMeter, makePhotoTitle, Caption, makeReel). `edit.py` cuts the take on real pauses. `clips.py` cuts b-roll. `depth.sh` + `tools/segment.swift` make the depth look. `render.sh` does chunked renders. `src/Main.tsx` is a full example clip |
| `green-screen-news/` | `formats/green-screen-news.md` | Remotion project. `src/GS2.tsx` (Page with zooms and highlighter marks, Dark panel, Words, DateCard, dial, checklist). `tools/` has the cutout, audio-based pause cuts, punctuation and page capture |
| `photo-open/` | `shared/covers.md`, `shared/music-and-end-card.md` | `open.mjs` makes the photo-title open, `endcard.mjs` the end card. `finish.sh` puts the open, end card and music bed on any finished reel in one pass. Includes Bebas Neue (OFL) and the Automation Hour image |
| `quick-cleanup/` | `formats/quick-cleanup.md` | `cut.py`: remove listed stretches with click-free seams, optional punch-ins, two-pass loudness to -14 LUFS |
| `call-clips/` | `formats/call-clips.md` | `pipeline.py` (prep, plan, cut, guard, fin, frame0), `who.py` speaker detection, topic card, 9:16 smiling cover |

## Requirements
- **Tools:** Node 18+, ffmpeg, Python 3, and `uv` (Python deps run as `uv run --with faster-whisper --with numpy ...`).
- **Remotion projects:** run `npm install`. `render.sh` bundles once and renders in 300-frame chunks.
- **Page capture and the photo-open scripts:** these use Playwright with Chrome. Either `npm i -D playwright` in the project, or set `PLAYWRIGHT_NODE_MODULES` to a folder that has it.
- **Cutout (`segment.swift`):** macOS only (Apple Vision). Build it with `swiftc -O segment.swift -o segment`.
- **Not included:** source footage, b-roll from official films, and the licensed music library. Download footage per project. The music cues are in the Otto workspace (`shared/music-and-end-card.md`).

## Fonts
All fonts are under the SIL Open Font License; they're embedded as base64 in `src/font*.ts`:
- Geist and Geist Mono (Vercel)
- Departure Mono (Helena Zhang)
- Instrument Serif
- Bebas Neue (Dharma Type)

The licence text is in `photo-open/OFL.txt`.
