# Call clips (Automation Hour)

![Call clip frames](../examples/call-clips/frames.jpg)

**What it is:** vertical 1080x1920 clips of Aki cut straight from the Zoom recording of the weekly Automation Hour call. One idea per clip, 25–60 s, ending on the payoff. Zoom's speaker view is cropped 9:16 around Aki's face, word-by-word captions sit in a black pill (spoken word in #c084fc), a white topic card shows for the first 5 s, voice is at -16 LUFS, and there's no music. Guests are never in frame.

**Use it when:** Aki hands over a call recording and names the topics, or asks for "all the high-value clips from when I was speaking". Don't pitch an idea list from the transcript. If the clip needs official footage on top, use the RPN talking head instead.

**Approved example (11 Dec 2026 call, 8 clips):** "Opus-level AI on your laptop" (48 s), posted 12 Dec on Instagram, Threads, X and TikTok with a full 9:16 smiling cover. Project folders: `reels/automation-hour-3/dec11/` (earlier run: `reels/automation-hour-2/nov20/`).

**Template:** `templates/call-clips/` (`pipeline.py`, `who.py`, `card/card.py`, `cover/make_full_cover.py`, `clips_cfg.example.py`). Exact commands are in its README.

## Steps
1. **Prep.** `export CALL_SRC=<recording>`, then `pipeline.py prep`. Run every script with `uv run -q --python 3.12 --with numpy --with librosa --with fonttools [--with faster-whisper] python ...`. Transcription is faster-whisper `small` through uv.
2. **Find Aki's stretches.** Put a few reference seconds per person in `WHO_REFS` (pick them from a contact sheet) and run `who.py`. Cut face clips only inside `work/host_spans.json`.
3. **Spans.** For each topic, write `(start phrase, end phrase, search-from second)` in `clips_cfg.py` and check the text with `plan`. Drop any setup that leans on a guest. When Aki asks to cut a line (for example a wrong claim), remove it as its own span break.
4. **Cut.** `env` shows loudness at each seam. `cut` splices only in real silence with 12 ms fades, trims pauses over 0.36 s, keeps each span to its true acoustic end, and re-transcribes the result. Never clip a word: pin a drifting seam with `override`.
5. **Guard.** `guard` checks every keep range against non-host speaker runs and saves frames every 0.1 s near any overlap. If a guest shows for a few frames at a join, add a face rule with a small video shift (`{"shift": 0.16}`) instead of cutting words.
6. **Caption fixes.** Key fixes on lowercased tokens from `cut_words.json`. Whisper splits versions ("4" ".8"), so rejoin them with a no-break space so a chunk never splits a name from its number. Values split on `" "` only, so the no-break space survives.
7. **Card and render.** Run `card/card.py` (topic plus subtext, no kicker tags), then `fin`. The voice chain is highpass 80 Hz, then loudnorm -16 LUFS / TP -6. Swooshes go on layout changes only, so a single-layout face clip gets none.
8. **Cover.** Pull a frame every few seconds from Aki's stretches and pick a warm smile. Then run `cover/make_full_cover.py`: a full 9:16 frame with the face smaller and higher, and a Bebas uppercase headline below the face with the accent phrase in #7c52ff. `frame0` puts the cover on frame 0 for TikTok.
9. **Check.** Watch every join for a guest, re-listen to every seam, and look at a contact sheet.
10. **Deliver.** Write all the post captions for Aki's review before scheduling any: short lines with a blank line between every part, then five hashtags. Send the full file and the 720p phone copy. Post only on Aki's yes.

## Notes
- TikTok failed twice with an internal error on a file that still had Zoom's data and chapter track. Every output is now video and audio only (`-dn -map_chapters -1 -map_metadata -1`). Remux older files the same way.
- The first cover put the headline over Aki's mouth, and Aki called it ugly. The approved cover is a full-frame smile with the headline under the face.
- Check the cover for reflections: glasses can mirror the Zoom grid.
- `who.py` works at 0.5 s resolution, so always look at the guard frames.
- If a product name is unclear or a word can't be trimmed cleanly, flag it in the caption notes for Aki instead of guessing or clipping.
- When a newer model version has launched since the call, update the caption, not the clip ("they've since released 6.3").
