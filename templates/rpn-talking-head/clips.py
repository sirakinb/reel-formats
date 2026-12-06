"""Cut B-roll for the three Automation Hour clips to the top-half size (1080x960, 30 fps, silent): python3 clips.py
Sources are official films (see README). Clips are cut at shot boundaries so no stranger's face is shown."""
import subprocess, os

GB, C3, BOT, CW, CWL, ZAP2 = 'Yu6zWJ-xh9E', 'UxbULt_hCdA', 'F1_0Lkp16Rc', 'b-ntWZqHF78', 'tYOI-WoLS_o', '7F2pZVXC7cY'
CLIPS = {
  'c1': {  # Grok Build: "Cursor is now Grok Build" (Grok Build), "Introducing Cursor 3" (Grok Build)
    'cursorlogo': (GB, 39.15, 1.05), 'gblogo': (GB, 40.55, 3.2), 'starship': (GB, 23.25, 1.8), 'space': (GB, 25.15, 1.6),
    'gbcli': (GB, 30.25, 2.7, 90), 'modelpick': (GB, 77.85, 5.5), 'gbui': (GB, 52.65, 3.9), 'spacewalk': (GB, 155.05, 1.9),
    'cursor3ui': (C3, 14.85, 7.1), 'cursor3models': (C3, 68.25, 2.8), 'cursor3logo': (C3, 86.35, 2.9),
  },
  'c2': {  # Claude "Scheduled Tasks in Cowork", Claude "Delegate and schedule tasks", Grok "Introducing Grok Bot", Zapier
    'cw-list': (CW, 0.1, 2.8), 'cw-pile': (CW, 3.0, 2.9), 'cw-dialog': (CW, 6.0, 5.9), 'cw-sorts': (CW, 12.0, 2.9),
    'cw-done': (CW, 18.0, 2.9), 'cw-logo': (CW, 21.0, 4.0), 'cwl-cal': (CWL, 8.0, 4.0), 'cwl-sched': (CWL, 207.0, 6.0),
    'zap-logo': (ZAP2, 201.0, 1.7), 'bot-dock': (BOT, 6.35, 1.6), 'bot-meet': (BOT, 18.35, 1.9), 'bot-email': (BOT, 28.05, 2.2),
    'bot-phone': (BOT, 87.05, 1.0), 'bot-logo': (BOT, 82.25, 1.2), 'bot-screen': (BOT, 100.45, 1.0),
  },
  'c3': {  # Grok "Introducing Grok Bot"
    'bot-dock': (BOT, 6.35, 1.6), 'bot-meet': (BOT, 18.35, 1.9), 'bot-ui': (BOT, 21.15, 1.7), 'bot-ui2': (BOT, 22.95, 1.4),
    'bot-email': (BOT, 28.05, 2.2), 'bot-teach': (BOT, 30.35, 2.1), 'bot-demo': (BOT, 32.55, 1.6), 'bot-skill': (BOT, 34.25, 2.3),
    'bot-dash': (BOT, 38.15, 3.2), 'bot-nav': (BOT, 48.65, 1.4), 'bot-web': (BOT, 50.15, 4.6), 'bot-draft': (BOT, 57.35, 2.8),
    'bot-notes': (BOT, 71.85, 2.0), 'bot-team': (BOT, 77.05, 1.8), 'bot-logo': (BOT, 82.25, 1.2), 'bot-phone': (BOT, 87.05, 1.0),
    'bot-phone2': (BOT, 88.95, 1.2), 'bot-end': (BOT, 103.25, 2.7),
  },
}
for clip, cuts in CLIPS.items():
    os.makedirs(f'{clip}/public/broll', exist_ok=True)
    for name, (src, ss, dur, *xo) in cuts.items():
        x = xo[0] if xo else 352
        r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(ss), '-t', str(dur), '-i', f'broll/src/{src}.mp4', '-an',
            '-vf', f'crop=1215:1080:{x}:0,scale=1080:960,fps=30,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
            '-movflags', '+faststart', f'{clip}/public/broll/{name}.mp4'])
        print(clip, name, 'ok' if r.returncode == 0 else 'FAIL')
