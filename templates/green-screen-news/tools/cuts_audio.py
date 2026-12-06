"""Cut dead air using the audio itself, so no word tail is clipped. Writes src/edit.json.
Only removes the middle of quiet runs (>= MIN_SIL below -31 dB), keeping TAIL after speech and HEAD before it.
The final segment runs on through Aki's CapCut end card (CARD_SRC -> END_SRC)."""
import json, numpy as np
SR, HOP = 16000, 160
MIN_SIL, TAIL, HEAD = 0.30, 0.12, 0.12
END_SRC = 67.0; CARD_SRC = END_SRC  # no end card in this take
a = np.fromfile('raw/audio16k.f32', np.float32)
db = 20 * np.log10(np.sqrt(np.convolve(a ** 2, np.ones(400) / 400, 'same')[::HOP]) + 1e-9)
TH = -36.0  # indoor take, floor about -48 dB
quiet = db < TH
words = json.load(open('raw/words.json'))
first = max(0.0, words[0]['s'] - 0.15)
lo, hi = int(first * 100), int(words[-1]['e'] * 100) + 30  # don't cut after the last word: it runs into the card
removes = []
i = lo
while i < hi:
    if quiet[i]:
        j = i
        while j < hi and quiet[j]: j += 1
        a0, b0 = i / 100, j / 100
        if b0 - a0 >= MIN_SIL:
            prev = [w for w in words if w['e'] <= b0]
            nxt = [w for w in words if w['s'] >= a0 - 0.05]
            # Only at a sentence or clause end, and never inside either word's Whisper span.
            if prev and nxt and prev[-1]['w'][-1:] in '.,?!':
                ra = max(a0 + TAIL, prev[-1]['e'] + 0.15)
                rb = min(b0 - HEAD, nxt[0]['s'] - 0.06)
                inside = any(w['s'] < rb and w['e'] > ra for w in words)
                if rb - ra >= 0.15 and not inside: removes.append((round(ra, 3), round(rb, 3)))
        i = j
    else:
        i += 1
segs, t, cur = [], 0.0, first
for ra, rb in removes:
    segs.append({'from': round(cur, 3), 'to': ra, 'at': round(t, 3)}); t += ra - cur; cur = rb
segs.append({'from': round(cur, 3), 'to': END_SRC, 'at': round(t, 3)}); t += END_SRC - cur
def out_t(x):
    for s in segs:
        if s['from'] - 1e-6 <= x <= s['to'] + 1e-6: return s['at'] + x - s['from']
    for s in segs:  # inside a removed gap: snap to the next segment
        if x < s['from']: return s['at']
    return t
out_words = []
for w in words:
    if out_words and w['w'][:1] in '.-' and len(w['w']) > 1:
        out_words[-1]['w'] += w['w']; out_words[-1]['e'] = round(out_t(w['e']), 3); continue
    out_words.append({'w': w['w'], 's': round(out_t(w['s']), 3), 'e': round(out_t(w['e']), 3)})
card_at = round(out_t(CARD_SRC), 3)
json.dump({'duration': round(t, 3), 'cardAt': card_at, 'segments': segs, 'words': out_words}, open('src/edit.json', 'w'), indent=1)
print(f"{len(removes)} silences removed, {sum(b - a for a, b in removes):.2f}s cut; duration {t:.2f}s, card at {card_at:.2f}s")
for a_, b_ in removes: print(f"  cut {a_:.2f}-{b_:.2f} ({b_ - a_:.2f}s)")
