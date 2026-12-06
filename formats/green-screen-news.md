# Green-screen news

![Green-screen news frames](../examples/green-screen-news/frames.jpg)

**What it is:** Aki is cut out (Apple Vision person segmentation) and stands in the lower half of the frame. Behind and above him are the real source pages: an exchange's rules page or an FAQ, slowly pushing in on the highlighted line. Simple built graphics swap in between, such as a date card, a 24-hour dial, a spread diagram or a checklist. Captions are bold sans in white boxes, with the active word in Pentridge purple. It's the TikTok tech/finance-news look.

**Use it when:** a single news item with official documents to show (markets, regulation, a launch date) and a selfie take from Aki. Aki picked it from the six-style test.

**Approved example:** "23-hour trading starts today", scheduled 6 Dec 2026 on Instagram, TikTok, YouTube, Threads and X.
- Buffett photo open, `aftermath.mp3` bed, Automation Hour end card. 69 s.
- Files are in `Otto/reels/gs2/out/stock-23h-buffett-music.mp4`; the caption is in `caption-dec6.md`.

**Template:** `templates/green-screen-news/`, from `Otto/reels/gs2`.
- `src/GS2.tsx`: Page (a real capture with zooms and highlighter marks), Dark panel, Words, DateCard, the dial and checklist pieces, and the scene list.
- `tools/`:
  - `segment.swift`: the cutout tool.
  - `cuts_audio.py`: trims pauses using the audio, never inside a word.
  - `punct.py`: adds punctuation, since Whisper gave none.
  - `cap2.mjs`: captures pages.
  - `sheet.sh`: contact sheets.

## Steps
1. **Proxy the take** (iPhone HEVC crashes Remotion): `ffmpeg -i IMG.MOV -c:v libx264 -crf 18 -r 30 -c:a aac public/video/take.mp4`.
2. **Transcribe**, then `python3 tools/punct.py`, then `uv run --with numpy python -I tools/cuts_audio.py`.
3. **Cutout:** `swiftc -O tools/segment.swift -o tools/segment`, then pipe it into ffmpeg (the command is in the file header) to make `public/video/cutout.webm` (VP9 with alpha). Play it with `<Video>`, not `<OffthreadVideo>`, which drops the alpha.
4. **Capture the sources** at 2x with `tools/cap2.mjs`. Note the pixel position of each line you want to highlight.
5. **Scenes** in `GS2.tsx`: each starts on a word. Page zooms lift the highlighted line above Aki's head (screen y about 380).
6. **Render** with `KEEP_FULL=1 ./render.sh Main`.
7. **Finish** with `templates/photo-open/finish.sh`, which adds the photo open, the end card and the music in one pass without re-rendering (`shared/music-and-end-card.md`).

## Notes
- The working copies (take.mp4, cutout.webm) are large. If you delete them, the cover can still change: put a new open over the finished render with `finish.sh` instead of rebuilding.
- Trading topics need "Not financial advice." in the caption. Aki has traded for about 6 years, so never script him as a beginner.
- When it posts on the day of the event, rewrite the caption and the open for that day ("starts today", "from 9 pm ET tonight"). Re-check the date against the official source first.
