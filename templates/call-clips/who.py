"""Who is on Zoom's speaker view, every 0.5 s, by nearest centroid on 64x36 thumbnails.

Needs work/thumbs.rgb from `pipeline.py prep` (2 fps, 64x36, rgb24) and WHO_REFS in clips_cfg.py: for each person,
a handful of source seconds where Zoom clearly shows them (pick them from a contact sheet). The host's key is "host".
Writes work/who.json ([name, start, end] runs, in source video seconds) and work/host_spans.json (host stretches of
at least MIN_STRETCH seconds, merging blips of up to 1.5 s). Only cut face clips from inside those stretches.
Run: uv run -q --python 3.12 --with numpy python who.py"""
import json, os
from collections import Counter
import numpy as np
from clips_cfg import WHO_REFS

os.chdir(os.path.dirname(os.path.abspath(__file__)))
FPS, MIN_STRETCH, BLIP = 2, 15, 1.5
a = np.fromfile("work/thumbs.rgb", np.uint8).reshape(-1, 36, 64, 3).astype(np.float32)
if "host" not in WHO_REFS: raise SystemExit('WHO_REFS needs a "host" entry')
R = {k: np.stack([a[int(t * FPS)] for t in v]).mean(0) for k, v in WHO_REFS.items()}
names = list(R)
d = np.stack([np.abs(a - R[k]).mean((1, 2, 3)) for k in names], 1)
srt = np.sort(d, 1); margin = srt[:, 1] - srt[:, 0]
lab = [names[i] for i in d.argmin(1)]
runs = []; cur = lab[0]; s = 0
for j, l in enumerate(lab + ["END"]):
    if l != cur: runs.append((cur, s / FPS, j / FPS)); cur = l; s = j
json.dump(runs, open("work/who.json", "w"))
c = Counter()
for r in runs: c.update({r[0]: r[2] - r[1]})
print("minutes on screen:", {k: round(v / 60, 1) for k, v in c.items()},
      "| low-margin frames (check these by eye):", int((margin < 8).sum()))
m = []
for s, e in [list(r[1:]) for r in runs if r[0] == "host"]:
    if m and s - m[-1][1] <= BLIP: m[-1][1] = e
    else: m.append([s, e])
m = [x for x in m if x[1] - x[0] >= MIN_STRETCH]
json.dump(m, open("work/host_spans.json", "w"))
print(len(m), f"host stretches >= {MIN_STRETCH}s, total", round(sum(e - s for s, e in m) / 60, 1), "min")
print(" ".join(f"{s:.0f}-{e:.0f}" for s, e in m))
