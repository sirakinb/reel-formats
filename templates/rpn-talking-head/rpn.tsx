import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {END, Swooshes, Take, Voice, beatIndex, chunkWords, clamp, clean, currentChunk, easeOut, media, s, useT} from './common';

// Roberto (@rpn.tech) kit for Zoom-call clips. Study: reels/roberto/plan.md.
// 50/50 split: official footage / pages / graphics on top hard-cutting every 1–3 s with a slow push on each,
// Aki below with the depth-blur look (Zoom 1280x720, cut out and laid over a blurred copy), hard punch-in zooms on
// the bottom half for emphasis, Departure Mono captions in Pentridge purple on the seam, Geist purple-and-white title on frame 0.
// Shared by c1/c2/c3: edit here, then `cp rpn.tsx c*/src/`.

export const SEAM = 960;
export const PURPLE = 'linear-gradient(135deg, #7c52ff 0%, #6a43e4 100%)'; // the Pentridge logo violet
export const VIOLET = '#7c52ff';
export const MONO = '"Departure Mono", ui-monospace, monospace';
export const SERIF = '"Instrument Serif", Georgia, serif';
export const GEIST = '"Geist", system-ui, sans-serif';
const CHUNKS = chunkWords(2, 14);

export type Beat = {t: number; punch?: boolean; top: (start: number, end: number) => React.ReactNode};

// ---------- top-half pieces ----------
export const Clip: React.FC<{name: string; start: number; end: number; from?: number; pull?: boolean; amount?: number}> = ({name, start, end, from = 0, pull, amount = 0.08}) => {
  const t = useT();
  const p = interpolate(t, [start, Math.max(end, start + 0.5)], [0, 1], clamp);
  const z = pull ? 1 + amount * (1 - p) : 1 + amount * p;
  return (
    <Sequence from={s(start)} durationInFrames={Math.max(1, s(end - start) + 2)} layout="none">
      <OffthreadVideo src={staticFile(`broll/${name}.mp4`)} startFrom={s(from)} muted
        style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})`}} />
    </Sequence>
  );
};

export const Still: React.FC<{src: string; start: number; end: number; pos?: string; z?: [number, number]; origin?: string}> = ({src, start, end, pos = 'center', z = [1.04, 1.14], origin = 'center'}) => {
  const t = useT();
  const k = interpolate(t, [start, end], z, clamp);
  return <Img src={media(src)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, transform: `scale(${k})`, transformOrigin: origin}} />;
};

// A real page capture (srcW px wide). It lands on source line `y`, centred on column `cx`, and marks sweep in.
export type Mark = {x0: number; x1: number; y0: number; y1: number; at: number};
export const Doc: React.FC<{src: string; srcW: number; start: number; end: number; y: number; cx: number; zoom?: number; marks?: Mark[]; bg?: string}> = ({src, srcW, start, end, y, cx, zoom = 1, marks = [], bg = '#fff'}) => {
  const t = useT();
  const k = zoom;
  const drift = interpolate(t, [start, end], [0, 1], clamp);
  const land = interpolate(t, [start, start + 0.5], [60, 0], {...clamp, easing: easeOut});
  return (
    <AbsoluteFill style={{background: bg}}>
      <div style={{position: 'absolute', left: 540 - cx * k, top: 430 - y * k + land - drift * 14, width: srcW * k, transform: `scale(${1 + 0.03 * drift})`, transformOrigin: `${cx * k}px ${y * k}px`}}>
        <Img src={media(src)} style={{width: '100%', display: 'block'}} />
        {marks.map((m, i) => {
          const p = interpolate(t, [m.at, m.at + 0.35], [0, 1], {...clamp, easing: easeOut});
          return <div key={i} style={{position: 'absolute', left: m.x0 * k - 6, top: (m.y0 - 6) * k, width: ((m.x1 - m.x0) * k + 12) * p, height: (m.y1 - m.y0 + 12) * k, background: 'rgba(124, 82, 255, 0.30)', mixBlendMode: 'multiply', borderRadius: 6}} />;
        })}
      </div>
    </AbsoluteFill>
  );
};

const FULL_COLOUR = new Set(['google', 'microsoft']);
export const Mark1: React.FC<{name: string; size: number; color?: string}> = ({name, size, color = '#111'}) => {
  if (FULL_COLOUR.has(name)) return <Img src={staticFile(`icons/${name}-color.svg`)} style={{width: size * 0.92, height: size * 0.92}} />;
  const url = `url(${staticFile(`icons/${name}.svg`)})`;
  return <div style={{width: size, height: size, background: color, WebkitMaskImage: url, maskImage: url, WebkitMaskSize: 'contain', maskSize: 'contain', WebkitMaskRepeat: 'no-repeat', maskRepeat: 'no-repeat', WebkitMaskPosition: 'center', maskPosition: 'center'}} />;
};

// One or more brand marks on a soft card, each landing on its own word time.
export const Logos: React.FC<{items: {name: string; color: string; at: number; label?: string}[]; start: number; end: number; bg?: string; ink?: string}> = ({items, start, end, bg = '#f4f2ee', ink = '#555'}) => {
  const t = useT();
  const z = interpolate(t, [start, end], [1, 1.06], clamp);
  const size = items.length === 1 ? 330 : items.length === 2 ? 230 : 170;
  return (
    <AbsoluteFill style={{background: bg, alignItems: 'center', justifyContent: 'center'}}>
      <div style={{display: 'flex', gap: items.length > 2 ? 60 : 110, transform: `scale(${z})`}}>
        {items.map((it) => {
          const p = interpolate(t, [it.at, it.at + 0.2], [0, 1], {...clamp, easing: easeOut});
          return (
            <div key={it.name} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 26, opacity: p, transform: `scale(${0.7 + 0.3 * p})`}}>
              <Mark1 name={it.name} size={size} color={it.color} />
              {it.label ? <div style={{fontFamily: MONO, fontSize: 36, letterSpacing: 3, color: ink, WebkitTextStroke: `0.6px ${ink}`}}>{it.label}</div> : null}
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------- the talking head (Zoom 1280x720 in a 1080x960 half) ----------
export const makeHead = (beats: Beat[], facePos = '45% center'): React.FC => () => {
  const frame = useCurrentFrame();
  const t = frame / 30;
  const i = beatIndex(beats, t);
  const since = t - beats[i].t;
  const push = 1 + 0.03 * Math.min(1, since / 3);
  const punch = beats[i].punch ? 1.24 : 1;
  const sway = Math.sin(frame / 80) * 3;
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: SEAM, bottom: 0, overflow: 'hidden', background: '#000'}}>
      {/* Mirrored (scaleX -1): Aki asked for the camera flipped so it shows his better side. */}
      <div style={{position: 'absolute', inset: 0, transform: `translateX(${sway}px) scale(${push * punch}) scaleX(-1)`, transformOrigin: '50% 40%'}}>
        <Take style={{objectPosition: facePos}} />
        {/* Frame 0 is the cover: show Aki's best frame of the clip (media/cover-face.jpg) for that one frame. */}
        {frame === 0 ? <Img src={media('cover-face.jpg')} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', objectPosition: facePos}} /> : null}
      </div>
    </div>
  );
};

export const makeTop = (beats: Beat[]): React.FC => () => {
  const t = useT();
  const i = beatIndex(beats, t);
  const b = beats[i];
  const end = beats[i + 1]?.t ?? END;
  return <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: SEAM, overflow: 'hidden', background: '#000'}}>{b.top(b.t, end)}</div>;
};

// Frame 0 doubles as the cover. Same look as the earlier Pentridge covers (reels/gs2): Geist Black, white words with
// the key word in Pentridge purple, and a white pill with one black line under it, on the same dark panel.
// Parts: plain strings are white, {p: 'word'} is purple.
type Part = string | {p: string};
// photo: an image (public/media) filling the top half behind the title, which then sits at the bottom of the half.
export const makeTitle = (lines: Part[][], until: number, size = 118, sub?: string, photo?: {src: string; h?: number; top?: number}): React.FC => () => {
  const t = useT();
  if (t >= until) return null;
  const out = interpolate(t, [until - 0.25, until], [1, 0], clamp);
  const z = 1 + 0.03 * (t / until);
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: SEAM, opacity: out}}>
      {photo ? <>
        <div style={{position: 'absolute', inset: 0, background: '#08080a'}} />
        {/* Sized so the face sits above the headline; edges fade into the panel. */}
        <Img src={media(photo.src)} style={{position: 'absolute', top: photo.top ?? -20, left: '50%', height: photo.h ?? 760, transform: `translateX(-50%) scale(${1 + 0.04 * (t / until)})`, transformOrigin: '50% 30%',
          WebkitMaskImage: 'radial-gradient(ellipse 58% 62% at 50% 36%, #000 60%, transparent 100%)', maskImage: 'radial-gradient(ellipse 58% 62% at 50% 36%, #000 60%, transparent 100%)'}} />
        <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg, rgba(8,8,10,0) 45%, rgba(8,8,10,0.9) 66%, #08080a 80%)'}} />
      </> : <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 35%, #23242c 0%, #0b0b0e 78%)'}} />}
      {/* Low in the top half so Instagram's 3:4 grid crop (y 240-1680) keeps all of it; at the bottom when a photo is behind. */}
      <div style={{position: 'absolute', left: 30, right: 30, top: 250, bottom: photo ? 34 : 40, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: photo ? 'flex-end' : 'center', gap: 14, transform: `scale(${z})`, transformOrigin: '50% 100%'}}>
        {lines.map((ln, k) => (
          <div key={k} style={{fontFamily: GEIST, fontWeight: 900, fontSize: size, lineHeight: 1, letterSpacing: -size * 0.04, color: '#fff', textAlign: 'center', whiteSpace: 'nowrap'}}>
            {ln.map((p, j) => typeof p === 'string' ? <span key={j}>{p}</span> : <span key={j} style={{color: VIOLET}}>{p.p}</span>)}
          </div>
        ))}
        {sub ? <div style={{marginTop: 26, background: '#fff', borderRadius: 18, padding: '14px 30px', fontFamily: GEIST, fontWeight: 800, fontSize: 56, letterSpacing: -2.2, color: '#000', lineHeight: 1}}>{sub}</div> : null}
      </div>
    </div>
  );
};

// RPN-style open (his Bezos reel): a full-bleed photo fills the top half, tall condensed white caps (Bebas Neue) sit low
// over it with a soft shadow. No panel, no pill. Frame 0 is the cover. accent: words drawn in Pentridge purple.
export const BEBAS = '"Bebas Neue", "Anton", sans-serif';
// Art: a component drawn in place of the photo (it gets t and until), e.g. built cards over footage.
export const makePhotoTitle = (lines: string[], until: number, photo: {src: string; pos?: string; zoom?: number; h?: number; top?: number} | null, size = 150, accent: string[] = [], Art?: React.FC<{t: number; until: number}>): React.FC => () => {
  const t = useT();
  if (t >= until) return null;
  const out = interpolate(t, [until - 0.12, until], [1, 0], clamp);
  const z = (photo?.zoom ?? 1) * (1 + 0.05 * (t / until));
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: SEAM, overflow: 'hidden', opacity: out}}>
      {Art ? <Art t={t} until={until} /> : !photo ? null : photo.h ? <>
        {/* A small source photo: show it at its own scale over a blurred copy, so it stays sharp and the frame stays full. */}
        <Img src={media(photo.src)} style={{position: 'absolute', inset: -40, width: 'calc(100% + 80px)', height: 'calc(100% + 80px)', objectFit: 'cover', filter: 'blur(28px) brightness(0.8)'}} />
        <Img src={media(photo.src)} style={{position: 'absolute', top: photo.top ?? 0, left: '50%', height: photo.h, transform: `translateX(-50%) scale(${z})`, transformOrigin: '50% 30%',
          WebkitMaskImage: 'linear-gradient(90deg, transparent 0%, #000 12%, #000 88%, transparent 100%)', maskImage: 'linear-gradient(90deg, transparent 0%, #000 12%, #000 88%, transparent 100%)'}} />
      </> : <Img src={media(photo.src)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', objectPosition: photo.pos ?? 'center 20%', transform: `scale(${z})`, transformOrigin: '50% 35%'}} />}
      <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg, rgba(0,0,0,0) 55%, rgba(0,0,0,0.38) 100%)'}} />
      <div style={{position: 'absolute', left: 20, right: 20, bottom: 46, textAlign: 'center', fontFamily: BEBAS, color: '#fff', textTransform: 'uppercase', textShadow: '0 4px 18px rgba(0,0,0,0.55), 0 2px 4px rgba(0,0,0,0.4)'}}>
        {lines.map((ln, k) => (
          <div key={k} style={{fontSize: size, lineHeight: 0.92, letterSpacing: size * 0.01}}>
            {ln.split(' ').map((w, j) => <span key={j} style={{color: accent.includes(w.toUpperCase()) ? VIOLET : '#fff'}}>{j ? ' ' : ''}{w}</span>)}
          </div>
        ))}
      </div>
    </div>
  );
};

export const Caption: React.FC = () => {
  const t = useT();
  const cur = currentChunk(CHUNKS, t);
  if (!cur || t < 0.25) return null; // frame 0 is the cover
  const text = cur.chunk.map((w) => clean(w.w).replace(/[?:]$/, '')).join(' ').toUpperCase();
  return (
    <div style={{position: 'absolute', top: SEAM - 36, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
      <div style={{background: PURPLE, color: '#fff', fontFamily: MONO, fontSize: 40, lineHeight: 1, letterSpacing: 1, padding: '16px 20px 14px', borderRadius: 12, WebkitTextStroke: '1.1px #fff', boxShadow: '0 6px 18px rgba(0,0,0,0.35)', whiteSpace: 'nowrap'}}>{text}</div>
    </div>
  );
};

export const makeReel = (beats: Beat[], Title: React.FC, facePos?: string): React.FC => {
  beats.forEach((b, k) => {
    if (k && b.t <= beats[k - 1].t) throw new Error(`beat ${k} at ${b.t.toFixed(2)} is not after beat ${k - 1}`);
  });
  const Head = makeHead(beats, facePos);
  const Top = makeTop(beats);
  // Swooshes only when the bottom half punches in or out (the layout change); top-half cuts are hard and silent.
  const swoosh = beats.filter((b, k) => k && !!b.punch !== !!beats[k - 1].punch).map((b) => b.t);
  return () => (
    <AbsoluteFill style={{background: '#000'}}>
      <Head />
      <Top />
      <Title />
      <Caption />
      <Voice />
      <Swooshes times={swoosh} volume={0.12} />
    </AbsoluteFill>
  );
};

// ---------- built graphics ----------
// A clock that lands on a time, with what fires at that time underneath.
export const ClockCard: React.FC<{start: number; end: number; times: {at: number; label: string; hour: number; min?: number}[]}> = ({start, end, times}) => {
  const t = useT();
  const cur = [...times].reverse().find((x) => t >= x.at) ?? times[0];
  const prev = times[Math.max(0, times.indexOf(cur) - 1)];
  const p = interpolate(t, [cur.at, cur.at + 0.6], [0, 1], {...clamp, easing: easeOut});
  const ang = (h: number, m = 0) => ((h % 12) + m / 60) * 30;
  const a0 = ang(prev.hour, prev.min), a1 = ang(cur.hour, cur.min) + (cur === prev ? 0 : 360);
  const hourA = a0 + (a1 - a0) * p;
  const minA = (cur === prev ? 0 : 720 * p) + (cur.min ?? 0) * 6;
  const z = interpolate(t, [start, end], [1, 1.05], clamp);
  return (
    <AbsoluteFill style={{background: '#0b0a10', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 34, transform: `scale(${z})`}}>
        <svg width={420} height={420} viewBox="-210 -210 420 420">
          <circle r={196} fill="#16141f" stroke="#2a2638" strokeWidth={6} />
          {Array.from({length: 12}).map((_, k) => <line key={k} x1={0} y1={-172} x2={0} y2={k % 3 ? -158 : -146} stroke="#8f88a8" strokeWidth={k % 3 ? 4 : 8} strokeLinecap="round" transform={`rotate(${k * 30})`} />)}
          <line x1={0} y1={18} x2={0} y2={-104} stroke="#fff" strokeWidth={14} strokeLinecap="round" transform={`rotate(${hourA})`} />
          <line x1={0} y1={22} x2={0} y2={-150} stroke={VIOLET} strokeWidth={8} strokeLinecap="round" transform={`rotate(${minA})`} />
          <circle r={14} fill="#fff" />
        </svg>
        <div style={{fontFamily: MONO, fontSize: 64, color: '#fff', letterSpacing: 2, WebkitTextStroke: '1px #fff'}}>{cur.label}</div>
        <div style={{fontFamily: MONO, fontSize: 30, color: '#8f88a8', letterSpacing: 4}}>SCHEDULED RECAP</div>
      </div>
    </AbsoluteFill>
  );
};

// An event chain: TRIGGER → ⚡ → ACTION, lighting up in order.
export const EventCard: React.FC<{start: number; end: number; trigger: string; action: string; fireAt: number; doneAt: number}> = ({start, end, trigger, action, fireAt, doneAt}) => {
  const t = useT();
  const a = interpolate(t, [start, start + 0.3], [0, 1], clamp);
  const f = interpolate(t, [fireAt, fireAt + 0.35], [0, 1], {...clamp, easing: easeOut});
  const d = interpolate(t, [doneAt, doneAt + 0.3], [0, 1], {...clamp, easing: easeOut});
  const z = interpolate(t, [start, end], [1, 1.05], clamp);
  const box = (txt: string, on: number, color: string) => (
    <div style={{width: 820, padding: '34px 0', borderRadius: 26, border: `4px solid ${on > 0.5 ? color : '#2a2638'}`, background: on > 0.5 ? 'rgba(124, 82, 255, 0.14)' : '#16141f', textAlign: 'center', fontFamily: MONO, fontSize: 52, color: '#fff', letterSpacing: 2, WebkitTextStroke: '1px #fff', opacity: 0.35 + 0.65 * on}}>{txt}</div>
  );
  return (
    <AbsoluteFill style={{background: '#0b0a10', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 28, transform: `scale(${z})`}}>
        {box(trigger, a, VIOLET)}
        <svg width={110} height={140} viewBox="0 0 24 30" style={{opacity: 0.25 + 0.75 * f, transform: `scale(${0.8 + 0.3 * f})`, filter: f > 0.5 ? 'drop-shadow(0 0 18px rgba(124,82,255,0.9))' : undefined}}>
          <path d="M14 1 L3 17 H11 L9 29 L21 12 H13 Z" fill={f > 0.5 ? VIOLET : '#3a3550'} />
        </svg>
        {box(action, d, VIOLET)}
        <div style={{fontFamily: MONO, fontSize: 30, color: '#8f88a8', letterSpacing: 4, marginTop: 6}}>EVENT-BASED · RUNS THE MOMENT IT HAPPENS</div>
      </div>
    </AbsoluteFill>
  );
};

// A credits bar that drains, for "credits get used up very quickly".
export const CreditMeter: React.FC<{start: number; end: number; drainAt: number}> = ({start, end, drainAt}) => {
  const t = useT();
  const v = interpolate(t, [drainAt, drainAt + 2.2], [100, 6], {...clamp, easing: (x) => 1 - Math.pow(1 - x, 2)});
  const z = interpolate(t, [start, end], [1, 1.05], clamp);
  const low = v < 25;
  return (
    <AbsoluteFill style={{background: '#0b0a10', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{width: 840, transform: `scale(${z})`}}>
        <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: MONO, fontSize: 40, color: '#fff', letterSpacing: 3, WebkitTextStroke: '0.8px #fff', marginBottom: 22}}>
          <span>CREDITS</span><span style={{color: low ? '#ff5c5c' : '#fff'}}>{Math.round(v)}%</span>
        </div>
        <div style={{height: 70, borderRadius: 18, background: '#1d1a28', overflow: 'hidden', border: '3px solid #2a2638'}}>
          <div style={{width: `${v}%`, height: '100%', background: low ? 'linear-gradient(90deg, #ff3b3b, #ff7a59)' : PURPLE}} />
        </div>
        <div style={{fontFamily: MONO, fontSize: 30, color: '#8f88a8', letterSpacing: 3, marginTop: 26}}>{low ? 'LIMIT REACHED' : 'USING CREDITS…'}</div>
      </div>
    </AbsoluteFill>
  );
};
