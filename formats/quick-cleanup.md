# Quick cleanup edit (someone else's clip)

**What it is:** a fast fix of a finished selfie video that someone sends over: a client, a community member or a testimonial. Make it louder, remove the stumbles at the timestamps they list, smooth the jump cuts, grade the colour, and strip tool intros. Keep their look; don't restyle it.

**Example:** a community member's selfie video (5 Dec 2026).
- Volume went from -35 to -14 LUFS.
- Cuts: 8, from her timestamps.
- An 8% punch-in on every other segment.
- Auphonic intro and outro removed.
- A colour grade that removes a magenta cast.

**Template:** `templates/quick-cleanup/cut.py`, a list of `(from, to)` seconds to remove. It writes an ffmpeg filter with 8 ms audio fades on each seam and an optional punch-in on alternate segments.

## Steps
1. **Get the file.** macOS blocks reading `~/Library/Messages/Attachments`, so ask the sender to save it to Downloads or drag it into the chat. A file saved from Messages keeps its original date, so look at the newest *creation* time with `stat -f %SB`, not `ls -t`.
2. **Transcribe** with word times (`tools/transcribe.py`), then re-transcribe each listed spot with `medium.en`, `condition_on_previous_text=False`. The larger model keeps "um", "a- a-" and restarts that `small` hides.
3. **Find exact boundaries** from a 10 ms loudness envelope, not from Whisper times. Cut in dips at least 20 dB below speech. Whisper often gives a neighbouring word's time; this edit once cut "now" instead of "but".
4. **Look for jump cuts already in the source.** Detect them with `ffmpeg -vf "select='gt(scene,0.08)',metadata=print"`. A "rough spot" the sender points to is often their own earlier cut. Remove the phrase around it.
5. **Cut and level:** run `python3 cut.py`, render, then do a two-pass `loudnorm` to I=-14, TP=-1.5. Use `highpass=f=70` for phone audio.
6. **Smooth the jumps:** scale alternate segments up 8% (`scale=614:346,crop=568:320:23:8` for 568x320). Each cut then reads as a camera change.
7. **Verify every seam:** re-transcribe 8 s around each cut and check that no word is missing or doubled. Don't use an `initial_prompt` for this; it makes Whisper hallucinate the prompt.
8. **Tool intros and outros** (Auphonic and similar): `blackdetect` finds the logo cards. Cross-correlate the audio against your own edit to get the exact offset, then trim video and audio separately so lip sync stays exact.
9. **Colour grade:** try three grades on one still and compare face crops side by side. The one that worked for warm or magenta room light was:
   `colorbalance=rs=-0.03:gs=0.01:bs=0.02:rm=-0.06:gm=0.025:bm=0.01:rh=-0.04:gh=0.01:bh=0.02,curves=master='0/0.015 0.2/0.18 0.5/0.53 0.8/0.84 1/0.98',eq=saturation=0.95,unsharp=5:5:0.5`.
   Send a before/after still with the video.

## Notes
- SendUserFile refuses files over 30 MB for phone viewers, so send a 720p copy.
- Name a repeated phrase you didn't cut ("rather than you hustling" said twice) and ask about it. Don't cut beyond the sender's list without asking.
