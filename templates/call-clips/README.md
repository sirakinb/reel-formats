# Call clips template

Cut vertical clips of the host from a long Zoom recording (speaker view, 1920x1080). Guests are never in frame. Guide: `formats/call-clips.md`.

| File | What it does |
|---|---|
| `pipeline.py` | `prep` (audio, transcript, thumbnails), `plan`, `env`, `cut`, `guard`, `fin`, `frame0` |
| `who.py` | Who Zoom shows every 0.5 s (nearest centroid on 64x36 thumbnails) -> `work/who.json`, `work/host_spans.json` |
| `clips_cfg.example.py` | Config shape: spans, layouts, cards, caption fixes, speaker references. Copy to `clips_cfg.py` |
| `card/card.py` | Topic card held for the first 5 s |
| `cover/make_full_cover.py` | Full 9:16 cover on a smiling frame, headline below the face |
| `fonts/` | Geist Bold, ExtraBold, Regular and Bebas Neue (SIL OFL, `fonts/OFL.txt`) |

## Commands
Run from this folder. Use Python 3.12 through uv.

    export CALL_SRC=/path/to/zoom-recording.mp4
    R() { uv run -q --python 3.12 --with numpy --with librosa --with fonttools --with faster-whisper python "$@"; }
    cp clips_cfg.example.py clips_cfg.py     # fill in WHO_REFS and the clips
    R pipeline.py prep                       # work/full.wav, words.json, transcript.txt, thumbs.rgb
    R who.py                                 # work/who.json, work/host_spans.json
    R pipeline.py plan  my-clip              # text of every span
    R pipeline.py env   my-clip              # loudness around every seam
    R pipeline.py cut   my-clip              # work/my-clip/cut.mov + cut_words.json
    R pipeline.py guard my-clip              # face pieces vs non-host runs
    uv run -q --python 3.12 --with pillow python card/card.py my-clip
    R pipeline.py fin   my-clip              # out/my-clip.mp4, out/phone/my-clip-phone.mp4
    python3 cover/make_full_cover.py 1200 532 "FIRST LINE|SECOND [ACCENT]" my-clip-cover
    R pipeline.py frame0 my-clip out/covers/my-clip-cover.jpg   # out/my-clip-cover0.mp4

Clean a file rendered elsewhere (a leftover Zoom data or chapter track made TikTok reject the upload):

    ffmpeg -i in.mp4 -map 0:v:0 -map 0:a:0 -c copy -dn -map_chapters -1 -map_metadata -1 out.mp4

## Requirements
ffmpeg with libass, uv, and Google Chrome for the cover (set `CHROME` if it isn't in /Applications). `cut.mov` is CRF 12 and large: leave a few GB free.

Tested end to end on 13 Dec 2026 on a 130 s slice of a real call: `prep` through `frame0` ran clean. `who.py` found the host and both guest moments, the 48.5 s clip matched the hand-made original, the outputs carry only one video and one audio stream, and `guard` flagged the one join that sits 0.09 s from a guest. Check those frames by eye. If a phrase isn't found, read `work/transcript.txt`: Whisper may hear it slightly differently each run ("as big" for "a big"), so match a shorter phrase.
