"""IMG_2891: Whisper returned no punctuation. Add sentence ends and fix spellings in raw/words.json (before cuts_audio.py)."""
import json
W0 = json.load(open('raw/words-whisper.json'))  # untouched Whisper output
W = []
for w in W0:  # merge split tokens like 'p' + '.m.' (same as cuts_audio does)
    if W and w['w'][:1] in '.-' and len(w['w']) > 1:
        W[-1]['w'] += w['w']; W[-1]['e'] = w['e']; continue
    W.append(dict(w))
# (index, expected word, new text). Indices are into the raw Whisper list and checked, so a re-transcribe fails loudly.
FIX = [(14, 'day', 'day.'), (26, 'is', 'is.'), (29, 'this', 'this:'), (40, 'NASDAQ', 'Nasdaq'), (43, 'ARCA', 'Arca'),
       (47, 'session', 'session.'), (63, 'afternoon', 'afternoon.'), (72, 'p.m', 'p.m.'), (81, 'week', 'week.'),
       (88, 'freedom', 'freedom.'), (98, 'midnight', 'midnight.'), (99, 'Personally', 'Personally,'), (102, 'futures', 'futures.'),
       (103, 'futures', 'Futures'), (110, 'years', 'years,'), (119, 'profitable', 'profitable.'), (131, 'appropriately', 'appropriately.'),
       (132, 'overnight', 'Overnight'), (133, 'trades', 'trades:'), (134, 'Prices', 'prices'), (145, 'wider', 'wider.'), (162, 'day', 'day.'), (185, 'trade', 'trade.')]
for i, old, new in FIX:
    assert W[i]['w'].rstrip('.') == old.rstrip('.'), (i, W[i]['w'], old)
    W[i]['w'] = new
# "o" + "'clock" -> "o'clock" (twice)
k = 0
while k < len(W) - 1:
    if W[k]['w'] == 'o' and W[k + 1]['w'] == "'clock":
        W[k]['w'] = "o'clock"; W[k]['e'] = W[k + 1]['e']; del W[k + 1]
    k += 1
json.dump(W, open('raw/words.json', 'w'), indent=0)
print(' '.join(w['w'] for w in W))
