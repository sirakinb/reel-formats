# Voice and audio

## Voices (ElevenLabs, Eleven v4)

**Rule from 2026-11-15:** every AI-voiced video uses Adzo (`A7GyHQi8Axns1jhMLQDz`): faceless explainers, remakes, playbook, fighter, 3D explainers and any line Aki didn't record. Aki's voice appears only when Aki recorded it. The Aki clone below is retired for new work.

| Who | Voice ID | Use for |
|---|---|---|
| Aki (instant clone) | `utOhqvOLQRxk0KaBMpXi` | Personal-brand voiceovers and the reference remakes |
| Adzo (British, "postsocial reels") | `A7GyHQi8Axns1jhMLQDz` | Adzo series narration. Not "Adzo (Tonya)" |
| Liam (narrator) | `TX3LPaxmHKxFdv7VOQHJ` | Playbook reels (the default in `say.py`) |

- Generate: `python reels/playbook/vo/say.py script.txt out.mp3 <voice_id>`. The key is read from `.env`.
- Eleven v4 reads about 186 wpm. For a calmer 160 wpm set speed to about 0.87. The reference remakes used a faster cut (`vo-fast.wav`).
- The pro clone of Aki needs the Creator plan, and the HeyGen clone is canceled. Don't use either.
- For HyperFrames style-sampling films, voice through `reels/skills-explainer/skills-film/tools/eleven-tts.mjs` (route 3 of the kit's `voice.py`).

## Word timestamps
- `uv run --with faster-whisper --with numpy python tools/transcribe.py <audio-or-video> words.json` (faster-whisper; `tools/transcribe.py` ships with this skill). Every format keys its visuals to these word times. Don't time anything by hand.

## Sound design
- **Talking heads (rule since 2026-11-25): soft swooshes on layout changes and nothing else.** Aki rejected cut ticks ("didn't go well with the video") and a synthesized pack of snaps, pops, slams, typing and chimes ("only use swooshes"). Use `swoosh.wav` / `airy.wav` / `whoosh.wav`, rotated, at about 0.22 volume (0.3 on full-screen beats).
- **Security pack:** `reels/playbook/sfx-security/make.py` (blips, sonar, lock, alarm, sub drop, key clicks, stamp, scan sweep, dark bed).
- **Soft UI pack:** `reels/trial-reels/sfx.py` (thocks on landings, clicks, airy whooshes, glassy chimes) for cream, reference-style reels.
- **Rule:** one cue on every motion event. In HyperFrames, write the cues into one mixed SFX track from the same script that places the motion (see `reels/trial-reels/gen2.py`).
- **Matching a reference:** split its audio with demucs, then measure how far the background sits under the voice (about 10 dB for the Pozy reel) and how dense the onsets are.
- **Music:** @sirakinb reels get a quiet licensed bed and the Automation Hour end card (`shared/music-and-end-card.md`). PostSocial reels: no music by default; add a trending sound in the app.

## Loudness
Normalize every final render:
```bash
ffmpeg -i in.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k out.mp4
```

## Never clip a word
- Cut from the audio, not from Whisper's word times, which end early. Cut only in quiet runs (about 30 ms under -45 dB on clean audio), after a word that ends in punctuation.
- Words with a stop consonant have a silent gap inside them: "com- -puters" has 0.25 s of silence before "-puters". After any cut, check that sound doesn't restart within 0.4 s.
- Re-transcribe around every cut with `medium.en` and `condition_on_previous_text=False`. Don't use an `initial_prompt`; it makes Whisper repeat the prompt.
