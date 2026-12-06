# Talking head (Nick Saraev style)

![GPT Image 2.6 frames](../examples/talking-head/gif26.jpg)
![Cloudflare frames](../examples/talking-head/cloudflare.jpg)

**What it is:** Aki on camera with a dense edit. The layout switches beat by beat between full face, split screen (graphic on top, face below) and full-screen graphic. Real logos and real product UI, a new visual every 1–2 s, word captions with one purple word, and soft swooshes on layout changes (no cut ticks since Nov 2026).

**Use it when:** a tool review or product demo where Aki wants face / split / full-screen switching. For news and hot takes, Aki's current preference is the RPN talking head (`formats/rpn-talking-head.md`).

**Examples:** `reels/gpt-image-26/th/out/gif26-final.mp4`, `reels/cloudflare-security/th/out/cf-final.mp4`, `reels/upsy/th/out/upsy-final.mp4`. The original template demo is `reels/talking-head/out/split-screen-final.mp4`.

**Template to copy:** `reels/gpt-image-26/th` (the newest: face, split and full layouts, BigWord, WordStack, speed and frame demos; swap its cut ticks for swooshes). The step-by-step original is `reels/talking-head/README.md`.

## Steps
1. **Script** with the content-system skill. Aki films it on the teleprompter, one take per line.
2. **Proxy the take.** iPhone HEVC crashes Remotion, so transcode first and brighten dark footage:
   `ffmpeg -i raw/take.mov -vf "eq=gamma=1.35:contrast=1.08,format=yuv420p" -c:v libx264 -crf 18 -r 30 -c:a aac public/video/take.mp4`
3. **Transcribe:** `python ../../../research/transcribe.py raw/take.mov raw/words.json`.
4. **Cut the silences:** `python3 cuts.py` (default keeps pauses up to 0.5 s). This writes `src/edit.json`.
5. **Capture visuals:** real screenshots with headless Chrome at 2x into `public/shots/`, real logos into `public/logos/`, and launch clips into `public/clips/`. Capture live UI too (typing into Claude, the model picker) when you can; Aki does any sign-in.
6. **Write the beats** in the main `.tsx` (for example `src/Gif26.tsx`). Each beat starts on a spoken word, `at('word', nth)`, and picks a mode (face, split or full) and a graphic. A wrong word match stops the render with an error, which is what you want.
7. **Sound:** soft swooshes on layout changes and nothing else (`shared/voice-and-audio.md`); a music bed and end card for @sirakinb (`shared/music-and-end-card.md`).
8. **Render** in chunks for long takes: `npm run render -- --concurrency=4 --timeout=120000`, then loudnorm to -14 LUFS.
9. **Cover:** `src/Cover.tsx`, with Aki's face and the hook.

## What Aki approved and rejected
- Approved: dense rebuilds with a new visual every 1–2 s, real logos, real screenshots, highlighter marks and camera moves.
- Rejected: sparse, card-based versions ("not the quality I want"), "VIA" source tags, "TELL ME BELOW" cards, and the Adzo mascot in a talking head.
- Give every animation about 2 s. An orbit at 0.7 s was too short.
- Keep labels off the top edge.
- The breakdown of Nick's format is in `research/nick/TEARDOWN.md`.
