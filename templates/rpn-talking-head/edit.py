"""Cut a Zoom clip: keep ranges (take seconds), drop the quiet gaps inside them, fix misheard words, write <clip>/src/edit.json.
Usage: uv run --with numpy python -I edit.py c1   (ranges and fixes are below, per clip)

Keep ranges are snapped to the real pauses; quiet gaps (30 ms RMS below TH dB for MIN_GAP s) are shortened, keeping TAIL/HEAD of air,
so no word tail is clipped. Words come from <clip>/raw/words.json (faster-whisper on the take)."""
import json, sys
import numpy as np

CLIPS = {
    # Cursor is now Grok Build (news, ~21 s). Starts after the "but" (silent gap at 3.21-3.36 s).
    'c1': {'ranges': [(3.30, 19.95), (24.29, 28.50)],
           'fix': {'but they': 'They', 'GROC': 'Grok', 'build': 'Build', 'XAI': 'xAI', 'cursor': 'Cursor', 'veteran': 'better', 'know,': ''}},
    # Time-based vs event-based automations (~65 s).
    'c2': {'ranges': [(5.06, 23.32), (23.36, 32.40), (33.50, 51.20), (55.15, 66.62),
                      (69.66, 74.12), (79.36, 84.86), (89.08, 94.58)],
           'fix': {'do when': 'When', 'cloud': 'Claude', 'grokbot': 'Grok Bot', 'N8n': 'n8n', 'make': 'Make', 'chats': 'ChatGPT', 'platform': 'platform.',
                   'it be': "it'd be", 'whatever but': 'whatever.', 'yet which': 'yet.', 'p.m.': 'p.m.,', 'a.m.': 'a.m.', 'event based': 'event-based', 'time based': 'time-based'}},
    # Grok Bot is the best agent platform; Manor fixes the credits problem (~70 s).
    'c3': {'ranges': [(3.60, 15.02), (15.40, 30.62), (36.00, 63.32), (77.00, 79.95), (80.08, 91.15),
                      (96.85, 111.95), (114.30, 117.15)],
           'fix': {'Grockbot': 'Grok Bot', 'Grockbot,': 'Grok Bot,', 'Grockbot.': 'Grok Bot.', 'Grock.': 'Grok.', 'cloud': 'Claude',
                   'every purpose': 'repurposed', "you don't": "You don't", 'chat to': 'ChatGPT', 'BT': '', 'BT.': '', 'closed source': 'closed-source',
                   'open source': 'open-source', 'computer,': 'computers,'}},
}
TH, MIN_GAP = -45.0, 0.35
TAIL, HEAD = 0.15, 0.08  # air kept after a word ends / before the next starts, when a pause is trimmed

c = sys.argv[1]
cfg = CLIPS[c]
a = np.fromfile(f'{c}/raw/audio16k.f32', np.float32)
db = 20 * np.log10(np.sqrt(np.convolve(a ** 2, np.ones(480) / 480, 'same')[::160]) + 1e-9)  # 30 ms window, 10 ms hop
quiet = db < TH
W0 = json.load(open(f'{c}/raw/words.json'))
# A gap may only be cut if it misses the middle 20% of every short word Whisper heard (guards against dips inside words).
cores = [(w['s'] + 0.4 * (w['e'] - w['s']), w['e'] - 0.4 * (w['e'] - w['s'])) for w in W0 if w['e'] - w['s'] < 0.9]  # Whisper stretches words across pauses; only trust short spans

# Snap each keep range to the real pauses in the audio, so no word is clipped (Whisper ends words early).
# End: the deepest dip between the planned end and just after the next word starts (or +0.6 s); start: the deepest dip just before.
starts = sorted(w['s'] for w in W0)
def quiet_run(k, n=3, th=-45.0):
    return all(db[min(len(db) - 1, k + j)] < th for j in range(n))
def snap_end(r1):
    # the first real pause (30 ms under -45 dB) after the planned end; else the deepest dip within 0.6 s
    lo, hi = int((r1 - 0.05) * 100), min(len(db) - 4, int((r1 + 0.6) * 100))
    for k in range(lo, hi):
        if quiet_run(k): return round(k / 100 + 0.08, 2)
    return round((lo + int(np.argmin(db[lo:hi + 1]))) / 100, 2)
def snap_start(r0):
    # the last real pause before the planned start (so the first word's onset is kept); else the deepest dip
    lo, hi = max(0, int((r0 - 0.3) * 100)), int((r0 + 0.05) * 100)
    for k in range(hi, lo, -1):
        if quiet_run(k): return round(max(0, (k + 2) / 100 - 0.02), 2)
    return round((lo + int(np.argmin(db[lo:hi + 1]))) / 100, 2)
snapped = []
for r0, r1 in cfg['ranges']:
    a0, a1 = snap_start(r0), snap_end(r1)
    if snapped and a0 < snapped[-1][1]: a0 = snapped[-1][1]
    snapped.append((a0, a1))
cfg['ranges'] = snapped

pieces = []  # source (from, to) after removing quiet gaps
for r0, r1 in cfg['ranges']:
    i = int(r0 * 100)
    end = min(len(quiet) - 1, int(r1 * 100))
    cur = r0
    while i < end:
        if quiet[i]:
            j = i
            while j < end and quiet[j]: j += 1
            g0, g1 = i / 100, j / 100
            c0, c1 = g0 + TAIL, g1 - HEAD
            hits_word = any(a0 < c1 and b0 > c0 for a0, b0 in cores)
            if g1 - g0 >= MIN_GAP and g0 > r0 + 0.05 and g1 < r1 - 0.05 and not hits_word:
                pieces.append((cur, c0)); cur = c1
            i = j
        else:
            i += 1
    pieces.append((cur, r1))
pieces = [(round(p0, 3), round(p1, 3)) for p0, p1 in pieces if p1 - p0 > 0.04]

segs, t = [], 0.0
for p0, p1 in pieces:
    segs.append({'from': p0, 'to': p1, 'at': round(t, 3)}); t += p1 - p0

def out_t(x):
    for s in segs:
        if s['from'] - 1e-6 <= x <= s['to'] + 1e-6: return s['at'] + x - s['from']
    return None

merged = []
for w in W0:  # Whisper splits "p" ".m." and "agent" "-to" "-agent"
    if merged and w['w'][:1] in '.-' and len(w['w']) > 1:
        merged[-1]['w'] += w['w']; merged[-1]['e'] = w['e']; continue
    merged.append(dict(w))
fix = cfg['fix']
words = []
lo, hi = cfg['ranges'][0][0], cfg['ranges'][-1][1]
def piece_of(x):  # the piece containing x, else the nearest one
    for k, (p0, p1) in enumerate(pieces):
        if p0 <= x <= p1: return k
    return min(range(len(pieces)), key=lambda k: min(abs(x - pieces[k][0]), abs(x - pieces[k][1])))
skip = set()
for k, w in enumerate(merged):
    mid = (w['s'] + w['e']) / 2
    # keep a word if its middle falls inside one of the keep ranges (pause trims never drop words)
    # in a range if it starts inside it, or if Whisper started it early and it runs well into the range
    if not any(r0 - 0.12 <= w['s'] + 0.06 <= r1 or (w['s'] < r0 and w['e'] > r0 + 0.3) for r0, r1 in cfg['ranges']): continue
    if k in skip: continue
    txt = w['w']
    nxt = merged[k + 1]['w'] if k + 1 < len(merged) else ''
    if f'{txt} {nxt}' in fix: txt = fix[f'{txt} {nxt}']; skip.add(k + 1)
    elif txt in fix: txt = fix[txt]
    if txt == '': continue
    pk = piece_of(mid); p0, p1 = pieces[pk]
    s0 = out_t(min(max(w['s'], p0), p1)); e0 = out_t(min(max(w['e'], p0), p1))
    if e0 <= s0: e0 = s0 + 0.08
    words.append({'w': txt, 's': round(s0, 3), 'e': round(e0, 3)})
# capitalise the first word of the clip
if words: words[0]['w'] = words[0]['w'][:1].upper() + words[0]['w'][1:]

import os
os.makedirs(f'{c}/src', exist_ok=True)
json.dump({'duration': round(t, 3), 'cardAt': round(t, 3), 'segments': segs, 'words': words}, open(f'{c}/src/edit.json', 'w'), indent=1)
print(f'{c}: {len(pieces)} pieces, {t:.2f}s')
print(' '.join(f"{w['w']}@{w['s']:.1f}" for w in words))
