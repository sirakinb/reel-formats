# RPN talking head (Roberto / @rpn.tech style)

![RPN talking head frames](../examples/rpn-talking-head/frames.jpg)

**What it is:** a 50/50 stacked split. On top, real footage from official sources (launch films, product pages, US government video) hard-cuts every 1–3 s with a slow push on each clip. Below, Aki with a depth look (Apple Vision cutout over a blurred copy of the take). Tiny uppercase Departure Mono captions sit in a purple box on the seam. It opens on a photo-title card: a person or product photo with a Bebas Neue uppercase headline, one phrase in Pentridge purple. A quiet licensed music bed sits under the voice, and the reel fades into the Automation Hour card for 3 s at the end.

**Use it when:** news or a hot take from Aki, especially clips cut from a call (Automation Hour, Zoom) or a desk take. Since 3 Dec 2026 it's Aki's preferred talking-head look ("I want my video to be like Roberto's… down to the caption itself").

**Approved examples (5 Dec 2026, all on @sirakinb):**
- "Cursor is now Grok Build": Elon Musk open, `close.mp3` bed (24 s).
- "Your AI automations still run on a clock": `explain-bed.mp3` (66 s).
- "The best AI agent I've used": three Grok Bot agent cards as the open art, `origins.mp3` bed (87 s).

**Template:** `templates/rpn-talking-head/`. Its source project was `Otto/reels/zoom-1204`.
- `rpn.tsx`: the shared kit (Clip, Still, Doc, Logos, CreditMeter, makePhotoTitle, makeReel, Caption).
- `src/Main.tsx`: one clip's beats; the copy here is clip 3.
- `edit.py`: cuts the take, snaps to real pauses, fixes caption words.
- `clips.py`: cuts b-roll at shot boundaries to 1080x960.
- `depth.sh`: the depth look.
- `render.sh`: chunked render, loudness and phone copy.

## Steps
1. **Pick the stretch.** From a call, use only stretches where Aki's camera is on screen; the guest is never in frame. Note the take's start and end seconds.
2. **Transcribe** the take: `uv run --with faster-whisper --with numpy python ../tools/transcribe.py raw/take.mp4 raw/words.json`.
3. **Cut:** set `ranges` and `fix` for the clip in `edit.py`, then run `uv run --with numpy python -I edit.py c1`. It writes `src/edit.json`.
   - Range ends snap to the first real pause after the planned end. Pauses inside a range are trimmed, keeping 0.15 s of air after a word.
   - **Check every range end by ear or waveform.** Whisper ends words early, and words with a stop consonant have a silent gap mid-word ("com- -puters"). If the waveform shows sound restarting within 0.4 s of the cut, push the range end past it.
4. **Depth look:** `./depth.sh c1`, then copy it to `public/video/take.mp4`. `rpn.tsx` flips the camera for Zoom takes only (Aki's request); phone selfie takes stay unmirrored, so turn the flip off for them.
5. **B-roll:** download official films into `broll/src`, list the cuts in `clips.py`, then run `python3 clips.py`. Cut at shot boundaries so no stranger's face shows. Capture real pages with `cap2.mjs`.
6. **Beats** in `src/Main.tsx`: each beat starts on a spoken word, `at('word', nth)`.
   - **Hold no graphic longer than about 2.5 s.** Aki called a 9.6 s credit meter boring. Split long stretches into meter → logo → footage → meter, or page → page → page.
   - **Never let a beat outlast its clip.** A 1 s clip on a 4 s beat freezes. Check clip lengths with `ffprobe` and add clips until every beat is covered.
7. **Open:** `makePhotoTitle(lines, untilSeconds, photo | null, size, accentWords, Art?)`. Use a person photo (`{src, h, top}` for small photos) or custom art, such as the agent cards. Frame 0 is the cover (`shared/covers.md`).
8. **End card and tail:** put `{"tail": 3.6}` in `src/tail.json`. Root.tsx and render.sh add it to the duration. The `EndCard` in Main.tsx starts 0.15 s before the take ends and fades over 0.35 s.
9. **Render:** run `KEEP_FULL=1 ./render.sh Main`, then mix the music bed (`shared/music-and-end-card.md`).
10. **Check:** re-transcribe 6 s around every cut and the last line, and look at a contact sheet of the beats. Check the end-card fade frames too: it must not dip through black.

## What Aki approved and rejected
- Approved: the Bebas photo-title open (Elon, Buffett, agent cards), Grok Build in purple, the music bed, and the Automation Hour end card held 3 s.
- Rejected: Geist text over footage, called "our text is ugly, the design is ugly". Also rejected: a single graphic held for a long time, any cut-off word, kicker tags above the title, and sound effects other than swooshes on layout changes.
