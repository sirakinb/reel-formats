import edit from './edit.json';

// The edited take: which source seconds to keep, and every word retimed to the edited video.
export type Segment = {from: number; to: number; at: number};
export type Word = {w: string; s: number; e: number};
export const SEGMENTS: Segment[] = edit.segments;
export const WORDS: Word[] = edit.words;
export const END = edit.duration;
// Aki's own CapCut end card (Automation Hour + CapCut logo) plays untouched from here.
export const CARD_AT: number = (edit as any).cardAt;

const norm = (x: string) => x.toLowerCase().replace(/[^a-z0-9.]/g, '').replace(/\.$/, '');

// Output time (seconds) of the nth time a word is spoken. Beats key off words, so re-cutting the take keeps them in sync.
export const at = (word: string, nth = 1): number => {
  const hits = WORDS.filter((w) => norm(w.w) === norm(word));
  const hit = hits[nth - 1];
  if (!hit) throw new Error(`timeline: "${word}" #${nth} not found in edit.json`);
  return hit.s;
};


// Caption chunks: up to 3 words or about 17 characters, breaking after punctuation.
export const CHUNKS: Word[][] = (() => {
  const out: Word[][] = [[]];
  for (const w of WORDS) {
    const cur = out[out.length - 1];
    cur.push(w);
    const chars = cur.reduce((n, x) => n + x.w.length + 1, 0);
    if (cur.length >= 3 || chars > 17 || /[.,?!]$/.test(w.w)) out.push([]);
  }
  return out.filter((c) => c.length);
})();
