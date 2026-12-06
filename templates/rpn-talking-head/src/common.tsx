import React from 'react';
import {Audio, Img, OffthreadVideo, Sequence, Video, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {END, SEGMENTS, WORDS, Word} from './timeline';

// Shared pieces for the five style tests. Every style plays the same cut of the same take.

export const FPS = 30;
export const W = 1080;
export const H = 1920;
export const s = (sec: number) => Math.round(sec * FPS);
export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const easeOut = (x: number) => 1 - Math.pow(1 - x, 3);
export const useT = () => useCurrentFrame() / FPS;
export const LAST_WORD = WORDS[WORDS.length - 1].e;
export {END, WORDS};

export const usePop = (at: number, damping = 13, stiffness = 200) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  return spring({frame: frame - s(at), fps, config: {damping, stiffness}});
};

// The take, cut to the edit. Muted: the voice plays once from <Voice/>.
export const Take: React.FC<{style?: React.CSSProperties; src?: string; transparent?: boolean}> = ({style, src = 'video/take.mp4', transparent}) => (
  <>
    {SEGMENTS.map((seg, k) => (
      <Sequence key={k} from={s(seg.at)} durationInFrames={Math.max(1, s(seg.to - seg.from))} layout="none">
        {transparent ? (
          // Chrome decodes VP9 alpha natively; OffthreadVideo dropped the alpha channel here.
          <Video src={staticFile(src)} startFrom={s(seg.from)} endAt={s(seg.to) + 1} muted
            style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', ...style}} />
        ) : (
          <OffthreadVideo src={staticFile(src)} startFrom={s(seg.from)} endAt={s(seg.to) + 1} muted
            style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', ...style}} />
        )}
      </Sequence>
    ))}
  </>
);

export const Voice: React.FC = () => (
  <>
    {SEGMENTS.map((seg, k) => (
      <Sequence key={k} from={s(seg.at)} durationInFrames={Math.max(1, s(seg.to - seg.from))} layout="none">
        <Audio src={staticFile('video/take.mp4')} startFrom={s(seg.from)} endAt={s(seg.to) + 1} />
      </Sequence>
    ))}
  </>
);

// Swooshes only (Aki's rule for talking heads): one per layout change.
export const Swooshes: React.FC<{times: number[]; volume?: number}> = ({times, volume = 0.22}) => (
  <>
    {times.map((t, k) => (
      <Sequence key={k} from={Math.max(0, s(t) - 2)} durationInFrames={s(1)} layout="none">
        <Audio src={staticFile(`sfx/swoosh${(k % 3) + 1}.wav`)} volume={volume} />
      </Sequence>
    ))}
  </>
);

// Caption chunks: up to `maxW` words or `maxC` characters, breaking after punctuation.
export const chunkWords = (maxW: number, maxC: number): Word[][] => {
  const out: Word[][] = [[]];
  for (const w of WORDS) {
    const cur = out[out.length - 1];
    cur.push(w);
    const chars = cur.reduce((n, x) => n + x.w.length + 1, 0);
    if (cur.length >= maxW || chars > maxC || /[.,?!]$/.test(w.w)) out.push([]);
  }
  return out.filter((c) => c.length);
};

export const currentChunk = (chunks: Word[][], t: number) => {
  if (t > LAST_WORD + 0.3) return null;
  const i = chunks.findIndex((c, k) => t >= c[0].s - 0.05 && t < (chunks[k + 1]?.[0].s ?? END) - 0.05);
  return i < 0 ? null : {chunk: chunks[i], i};
};

export const activeIdx = (chunk: Word[], t: number) => {
  let k = -1;
  chunk.forEach((w, i) => { if (t >= w.s - 0.03) k = i; });
  return k;
};

export const clean = (w: string) => w.replace(/[,.]$/, '');

// Sentence starts, used for jump zooms.
export const SENTENCES: number[] = [WORDS[0].s, ...WORDS.filter((w, i) => i > 0 && /[.]$/.test(WORDS[i - 1].w)).map((w) => w.s)];

// Brand marks. Simple Icons are one colour, so they are tinted with a mask; full-colour logos are plain images.
const TINTED: Record<string, string> = {zapier: '#FF4F00', make: '#6D00CC', claude: '#D97757', openai: '#000000', google: '#4285F4', anthropic: '#191919', codex: '#000000', cursor: '#000000', claudecode: '#D97757'};
export const Logo: React.FC<{name: string; size: number; color?: string}> = ({name, size, color}) => {
  if (name in TINTED) {
    const url = `url(${staticFile(`icons/${name}.svg`)})`;
    return <div style={{width: size, height: size, background: color ?? TINTED[name], WebkitMaskImage: url, maskImage: url, WebkitMaskSize: 'contain', maskSize: 'contain', WebkitMaskRepeat: 'no-repeat', maskRepeat: 'no-repeat', WebkitMaskPosition: 'center', maskPosition: 'center'}} />;
  }
  const file = name === 'chatgpt' ? 'chatgpt.png' : `${name}.svg`;
  return <Img src={staticFile(`icons/${file}`)} style={{width: size, height: size, objectFit: 'contain'}} />;
};

export const media = (f: string) => staticFile(`media/${f}`);

// Film grain: a fresh turbulence seed every frame.
export const Grain: React.FC<{opacity?: number; blend?: React.CSSProperties['mixBlendMode']; freq?: number}> = ({opacity = 0.12, blend = 'overlay', freq = 0.9}) => {
  const frame = useCurrentFrame();
  return (
    <svg width={W} height={H} style={{position: 'absolute', inset: 0, opacity, mixBlendMode: blend, pointerEvents: 'none'}}>
      <filter id={`g${frame}`}>
        <feTurbulence type="fractalNoise" baseFrequency={freq} numOctaves={2} seed={frame % 24} stitchTiles="stitch" />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width="100%" height="100%" filter={`url(#g${frame})`} />
    </svg>
  );
};

export const at = (word: string, nth = 1): number => {
  const norm = (x: string) => x.toLowerCase().replace(/[^a-z0-9.\-]/g, '').replace(/\.$/, '');
  const hits = WORDS.filter((w) => norm(w.w) === norm(word));
  const hit = hits[nth - 1];
  if (!hit) throw new Error(`"${word}" #${nth} not found`);
  return hit.s;
};

// Which beat is active at time t, from a list sorted by `t`.
export const beatIndex = <B extends {t: number}>(beats: B[], t: number) => {
  let i = 0;
  for (let k = 0; k < beats.length; k++) if (t >= beats[k].t) i = k;
  return i;
};

export const fade = (t: number, a: number, b: number, d = 0.25) => interpolate(t, [a, a + d, b - d, b], [0, 1, 1, 0], clamp);
