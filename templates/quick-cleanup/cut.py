"""Remove stretches from a finished clip, with click-free seams and optional punch-ins on alternate segments.
Usage: python3 cut.py src.mov out.mp4 [--punch 1.08]
Edit CUTS below: (from, to) source seconds to remove, each boundary in a real dip of the loudness envelope (see formats/quick-cleanup.md).
Writes filter.txt and keep.json (source ranges kept, for mapping output times back to the source), renders out.mp4 at -14 LUFS."""
import json, subprocess, sys

CUTS = [  # example cut list (5 Dec 2026)
    (4.42, 4.97),     # "but"
    (36.04, 37.52),   # first "what I did"
    (44.42, 45.78),   # first "it's hard for me to keep those"
    (74.00, 75.29),   # "a- a- a nine to-" stutter
    (110.20, 111.10), # long pause
]

src, out = sys.argv[1], sys.argv[2]
punch = float(sys.argv[sys.argv.index('--punch') + 1]) if '--punch' in sys.argv else 1.0
probe = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration', '-of', 'json', src], capture_output=True, text=True, check=True).stdout)
W, H, DUR = probe['streams'][0]['width'], probe['streams'][0]['height'], float(probe['format']['duration'])

keep, t = [], 0.0
for a, b in sorted(CUTS):
    keep.append((t, a)); t = b
keep.append((t, DUR))
f = []
for i, (a, b) in enumerate(keep):
    sw, sh = (round(W * punch / 2) * 2, round(H * punch / 2) * 2)
    z = '' if i % 2 == 0 or punch == 1.0 else f',scale={sw}:{sh},crop={W}:{H}:{(sw - W) // 2}:{(sh - H) // 4}'  # slight upward bias keeps the face in frame
    f.append(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS{z}[v{i}]')
    f.append(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={b - a - 0.008:.3f}:d=0.008[a{i}]')
f.append(''.join(f'[v{i}][a{i}]' for i in range(len(keep))) + f'concat=n={len(keep)}:v=1:a=1[v][a]')
open('filter.txt', 'w').write(';\n'.join(f))
json.dump(keep, open('keep.json', 'w'))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-filter_complex_script', 'filter.txt', '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', 'cut.mov'], check=True)
# two-pass loudness to -14 LUFS
m = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'cut.mov', '-af', 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
j = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
af = f"highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'cut.mov', '-c:v', 'copy', '-af', af, '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
print(len(keep), 'segments, output', round(sum(b - a for a, b in keep), 2), 's ->', out)
