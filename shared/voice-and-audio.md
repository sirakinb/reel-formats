# Voice and audio

## Voices (ElevenLabs, Eleven v4)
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
- `python research/transcribe.py <audio-or-video> words.json` (faster-whisper). Every format keys its visuals to these word times. Don't time anything by hand.

## Sound design
- **Cut ticks:** `reels/playbook/sfx-tech/tick1-3.wav`, rotated, at about 0.13 volume under the voice, on every talking-head cut. `glitch-hit.wav` goes on full-screen slams. Aki rated them "decent, not quite Nick's".
- **Security pack:** `reels/playbook/sfx-security/make.py` (blips, sonar, lock, alarm, sub drop, key clicks, stamp, scan sweep, dark bed).
- **Soft UI pack:** `reels/trial-reels/sfx.py` (thocks on landings, clicks, airy whooshes, glassy chimes) for cream, reference-style reels.
- **Rule:** one cue on every motion event. In HyperFrames, write the cues into one mixed SFX track from the same script that places the motion (see `reels/trial-reels/gen2.py`).
- **Matching a reference:** split its audio with demucs, then measure how far the background sits under the voice (about 10 dB for the Pozy reel) and how dense the onsets are.
- No music by default. Add a trending sound in the app when posting.

## Loudness
Normalize every final render:
```bash
ffmpeg -i in.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k out.mp4
```
