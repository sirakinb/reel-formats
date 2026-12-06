"""Transcribe a media file with word timestamps. Usage: transcribe.py media out.json"""
import json, sys, subprocess
import numpy as np
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
raw = subprocess.run(["ffmpeg","-loglevel","error","-i",src,"-f","f32le","-ac","1","-ar","16000","-"],check=True,capture_output=True).stdout
segs, info = WhisperModel("small", device="cpu", compute_type="int8").transcribe(np.frombuffer(raw, np.float32), word_timestamps=True)
words, lines = [], []
for s in segs:
    lines.append(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}")
    words += [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for w in s.words]
json.dump(words, open(out, "w"), indent=0)
print("\n".join(lines))
