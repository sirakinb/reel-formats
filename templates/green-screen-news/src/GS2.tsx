import React from 'react';
import {AbsoluteFill, Img, interpolate, useCurrentFrame} from 'remotion';
import {Swooshes, Take, Voice, activeIdx, at, beatIndex, chunkWords, clamp, clean, currentChunk, easeOut, media, usePop, useT} from './common';

// Green-screen news edit (the style Aki picked from the six-style test) for IMG_2891: 23-hour stock trading from Sunday 6 Dec.
// Aki cut out (Apple Vision) in front of real NYSE / Nasdaq pages and simple graphics that swap behind him; captions in white boxes.

const CUT_DROP = 470; // Aki's cutout keeps full width (shoulders run off the edges) and sits this far down
const CHUNKS = chunkWords(4, 22);
const SANS = '"Geist", system-ui, sans-serif';
const MONO = '"Geist Mono", ui-monospace, monospace';
const YEL = '#ffd60a';
const RED = '#ff3b30';
const GREEN = '#34c759';
const PURPLE = '#a855f7'; // Pentridge accent: the active word in the captions

type Mark = {x: number; y: number; w: number; h: number; at: number};
type Scene = {t: number; render: (start: number) => React.ReactNode};

// A real page behind Aki: a sharp crop on a blurred copy, slowly pushing in, with highlighter marks.
// zoomTo pushes in on a source point and lifts it to screen y 380, above Aki's head, so small print becomes readable.
type Zoom = {at: number; x: number; y: number; z: number};
const Page: React.FC<{start: number; src: string; srcW: number; x0?: number; cw?: number; top?: number; marks?: Mark[]; bg?: string; zooms?: Zoom[]}> = ({start, src, srcW, x0 = 0, cw, top = 70, marks = [], bg = '#0d0d10', zooms = []}) => {
  const t = useT();
  const width = cw ?? srcW - x0;
  const k = 1080 / width;
  const push = interpolate(t, [start, start + 8], [1, 1.04], clamp);
  const zi = zooms.filter((q) => t >= q.at - 0.01).pop();
  const zp = zi ? interpolate(t, [zi.at, zi.at + 0.6], [0, 1], {...clamp, easing: easeOut}) : 0;
  const prev = zi ? zooms[zooms.indexOf(zi) - 1] : undefined;
  const ox = zi ? (zi.x - x0) * k : 540, oy = zi ? zi.y * k : 300;
  const z = push * (prev && zi ? prev.z + (zi.z - prev.z) * zp : 1 + ((zi?.z ?? 1) - 1) * zp);
  const lift = zi ? (380 - (top + oy)) * (prev ? 1 : zp) : 0;
  return (
    <AbsoluteFill style={{background: bg}}>
      <Img src={media(src)} style={{position: 'absolute', width: 2600, left: -760, top: -200, filter: 'blur(40px) brightness(0.5)'}} />
      <div style={{position: 'absolute', left: 0, top, width: 1080, transform: `translate(${zi ? (540 - ox) * (prev ? 1 : zp) : 0}px, ${lift}px) scale(${z})`, transformOrigin: `${ox}px ${oy}px`}}>
        <div style={{position: 'relative', width: 1080, overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,0.6)'}}>
          <Img src={media(src)} style={{display: 'block', width: srcW * k, marginLeft: -x0 * k}} />
          {marks.map((m, i) => {
            const p = interpolate(t, [m.at, m.at + 0.4], [0, 1], {...clamp, easing: easeOut});
            return <div key={i} style={{position: 'absolute', left: (m.x - x0) * k - 6, top: m.y * k - 4, width: (m.w * k + 12) * p, height: m.h * k + 8, background: 'rgba(255, 214, 10, 0.3)', border: `4px solid ${YEL}`, borderRadius: 10, opacity: p > 0 ? 1 : 0}} />;
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Dark: React.FC<{children: React.ReactNode}> = ({children}) => (
  <AbsoluteFill style={{background: 'radial-gradient(ellipse 90% 60% at 50% 25%, #2a2a33, #0b0b0e 70%)'}}>
    <div style={{position: 'absolute', top: 60, left: 0, right: 0, height: 720, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{children}</div>
  </AbsoluteFill>
);

// Two big lines, each popping in on its word.
const Words: React.FC<{a: string; aAt: number; b?: string; bAt?: number; size?: number; bColor?: string}> = ({a, aAt, b, bAt = 0, size = 150, bColor = YEL}) => {
  const pa = usePop(aAt, 11, 220);
  const pb = usePop(bAt, 11, 220);
  const line = (txt: string, p: number, c: string) => (
    <div style={{fontFamily: SANS, fontWeight: 900, fontSize: size, color: c, letterSpacing: -size * 0.04, lineHeight: 1, textAlign: 'center', opacity: p, transform: `translateY(${(1 - p) * 60}px)`}}>{txt}</div>
  );
  return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 22, padding: '0 50px'}}>{line(a, pa, '#fff')}{b ? line(b, pb, bColor) : null}</div>;
};

// A 24-hour dial: 23 hours fill in, the 8–9 pm hour stays red.
const Clock: React.FC<{start: number}> = ({start}) => {
  const t = useT();
  const fill = interpolate(t, [start, start + 1.4], [0, 1], {...clamp, easing: easeOut});
  const brk = usePop(at('break'), 10, 240);
  const big = usePop(at('p.m.'), 11, 220);
  const R = 230, r = 160, cx = 300, cy = 300;
  const seg = (h: number) => {
    // 9 pm sits at the top; hours run clockwise.
    const a0 = ((h - 21) / 24) * 2 * Math.PI - Math.PI / 2 + 0.012, a1 = ((h - 20) / 24) * 2 * Math.PI - Math.PI / 2 - 0.012;
    const p = (a: number, rr: number) => `${cx + rr * Math.cos(a)} ${cy + rr * Math.sin(a)}`;
    return `M ${p(a0, R)} A ${R} ${R} 0 0 1 ${p(a1, R)} L ${p(a1, r)} A ${r} ${r} 0 0 0 ${p(a0, r)} Z`;
  };
  return (
    <div style={{display: 'flex', alignItems: 'center', gap: 30}}>
      <svg width={600} height={600}>
        {Array.from({length: 24}).map((_, k) => {
          const h = (21 + k) % 24;
          const isBreak = h === 20;
          const on = k / 24 < fill;
          return <path key={k} d={seg(h)} fill={isBreak ? RED : '#fff'} opacity={isBreak ? brk : on ? 0.92 : 0.12} />;
        })}
        <text x={cx} y={cy - 10} textAnchor="middle" style={{fontFamily: SANS, fontWeight: 900, fontSize: 120, fill: '#fff', opacity: big}}>23h</text>
        <text x={cx} y={cy + 50} textAnchor="middle" style={{fontFamily: MONO, fontSize: 30, fill: '#bbb', letterSpacing: 3, opacity: big}}>× 5 DAYS</text>
        <text x={cx} y={36} textAnchor="middle" style={{fontFamily: MONO, fontSize: 34, fill: '#fff', letterSpacing: 2}}>9 PM</text>
        <text x={cx - 150} y={64} textAnchor="middle" style={{fontFamily: MONO, fontWeight: 700, fontSize: 34, fill: RED, letterSpacing: 2, opacity: brk}}>8–9 PM</text>
      </svg>
    </div>
  );
};

// Buy and sell orders drift apart; the gap between them is the spread.
const Spread: React.FC<{start: number}> = ({start}) => {
  const t = useT();
  const p = usePop(start, 13, 200);
  const g = interpolate(t, [at('between') - 0.2, at('wider.') + 0.3], [40, 360], {...clamp, easing: easeOut});
  const block = (label: string, c: string) => (
    <div style={{width: 250, height: 170, borderRadius: 22, background: c, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontWeight: 900, fontSize: 64, color: '#000'}}>{label}</div>
  );
  return (
    <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 34, opacity: p}}>
      <div style={{fontFamily: SANS, fontWeight: 900, fontSize: 96, color: '#fff', letterSpacing: -3}}>OVERNIGHT</div>
      <div style={{display: 'flex', alignItems: 'center'}}>
        {block('BUY', GREEN)}
        <div style={{width: g, position: 'relative', height: 170}}>
          <div style={{position: 'absolute', left: 10, right: 10, top: 82, height: 6, background: YEL}} />
          <div style={{position: 'absolute', left: 0, right: 0, top: 104, textAlign: 'center', fontFamily: MONO, fontWeight: 700, fontSize: 30, color: YEL, letterSpacing: 3, opacity: g > 200 ? 1 : 0}}>GAP</div>
        </div>
        {block('SELL', RED)}
      </div>
    </div>
  );
};

const Checks: React.FC<{items: {text: string; at: number}[]}> = ({items}) => (
  <div style={{display: 'flex', flexDirection: 'column', gap: 34}}>
    {items.map((it) => <Check key={it.text} text={it.text} at={it.at} />)}
  </div>
);
const Check: React.FC<{text: string; at: number}> = ({text, at: a}) => {
  const p = usePop(a, 11, 230);
  return (
    <div style={{display: 'flex', alignItems: 'center', gap: 30, opacity: 0.25 + 0.75 * p, transform: `translateX(${(1 - p) * -40}px)`}}>
      <div style={{width: 110, height: 110, borderRadius: 26, background: p > 0.5 ? GREEN : '#333', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <svg width={70} height={70} viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth={3.4} strokeLinecap="round" strokeLinejoin="round" style={{transform: `scale(${p})`}}><path d="M4 12.5l5 5L20 6.5" /></svg>
      </div>
      <div style={{fontFamily: SANS, fontWeight: 900, fontSize: 96, color: '#fff', letterSpacing: -3}}>{text}</div>
    </div>
  );
};

// The hook, also the cover: number first, then Aki's own angle. Static on frame 0; a slow drift after.
const CoverHook: React.FC = () => {
  const t = useT();
  const z = 1 + 0.03 * Math.min(1, t / 6);
  const line = (txt: React.ReactNode, size: number, color = '#fff', weight = 900) => (
    <div style={{fontFamily: SANS, fontWeight: weight, fontSize: size, color, letterSpacing: -size * 0.04, lineHeight: 1, textAlign: 'center'}}>{txt}</div>
  );
  return (
    // Pushed down so Instagram's 3:4 grid crop (y 240–1680) keeps the whole headline.
    <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18, transform: `scale(${z})`, padding: '0 40px', marginTop: 300}}>
      {line(<><span style={{color: PURPLE}}>23-hour</span> trading</>, 146)}
      {line('starts Sunday', 146)}
      <div style={{marginTop: 28, background: '#fff', borderRadius: 18, padding: '14px 30px'}}>{line('It\'s not the win you think.', 58, '#000', 800)}</div>
    </div>
  );
};

const DateCard: React.FC<{start: number}> = ({start}) => {
  const p = usePop(start, 12, 200);
  const q = usePop(at('9', 1), 11, 230);
  return (
    <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 20}}>
      <div style={{width: 380, borderRadius: 40, overflow: 'hidden', background: '#fff', opacity: p, transform: `scale(${0.7 + 0.3 * p})`, boxShadow: '0 30px 80px rgba(0,0,0,0.5)'}}>
        <div style={{background: RED, color: '#fff', textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 46, padding: '14px 0'}}>SUNDAY</div>
        <div style={{textAlign: 'center', fontFamily: SANS, fontWeight: 900, fontSize: 200, lineHeight: 1.05, color: '#111', letterSpacing: -6}}>6</div>
        <div style={{textAlign: 'center', fontFamily: SANS, fontWeight: 700, fontSize: 40, color: '#666', paddingBottom: 18}}>DECEMBER</div>
      </div>
      <div style={{fontFamily: SANS, fontWeight: 900, fontSize: 90, color: YEL, letterSpacing: -2, opacity: q, transform: `translateY(${(1 - q) * 30}px)`}}>9:00 PM ET</div>
    </div>
  );
};

// Source pixel boxes (measured from pdftotext -bbox and the NYSE page).
const FAQ1 = {start: {x: 40, y: 762, w: 352, h: 35}, pause: {x: 223, y: 801, w: 394, h: 35}, h23: {x: 122, y: 879, w: 353, h: 34}};
const FAQ3 = {night: {x: 90, y: 267, w: 262, h: 36}, nextDay: {x: 727, y: 268, w: 345, h: 35}};

const SCENES: Scene[] = [
  // Frame 0 is the cover (YouTube and other places without a cover upload use it), so it is fully drawn from the first frame.
  {t: 0, render: () => <Dark><CoverHook /></Dark>},
  {t: at('Sunday', 2), render: (st) => <Dark><DateCard start={st} /></Dark>},
  {t: at('the', 3), render: (st) => <Page start={st} src="faq1.png" srcW={1580} top={40} bg="#fff" marks={[{...FAQ1.start, at: at('Nasdaq')}]} zooms={[{at: at('Nasdaq') - 0.3, x: 216, y: 780, z: 2.2}]} />},
  {t: at('Arca'), render: (st) => <Page start={st} src="nyse-hero.png" srcW={2400} x0={160} cw={1640} top={-300} />},
  {t: at('So', 2), render: (st) => (
    <Page start={st} src="nyse-hours.png" srcW={960} top={40} bg="#fff" marks={[{x: 70, y: 225, w: 800, h: 105, at: at('night')}, {x: 70, y: 475, w: 800, h: 235, at: at('afternoon.')}]} />
  )},
  {t: at('The', 6), render: (st) => <Dark><Clock start={st} /></Dark>},
  {t: at("That's"), render: (st) => <Page start={st} src="faq1.png" srcW={1580} top={40} bg="#fff" marks={[{...FAQ1.pause, at: st + 0.2}, {...FAQ1.h23, at: at('23')}]} zooms={[{at: st, x: 380, y: 857, z: 2.0}]} />},
  {t: at('You', 2), render: () => <Dark><Words a="FREEDOM?" aAt={at('freedom.')} size={170} /></Dark>},
  {t: at('Freedom', 2), render: () => <Dark><Words a="TRADE AFTER WORK" aAt={at('Freedom', 2)} b="EARNINGS AT MIDNIGHT" bAt={at('earnings')} size={110} /></Dark>},
  {t: at('Personally,'), render: () => <Dark><Words a="I TRADE FUTURES" aAt={at('futures.')} b="AROUND THE CLOCK" bAt={at('clock')} size={110} /></Dark>},
  {t: at('extra'), render: () => <Dark><Words a="+ EXTRA HOURS" aAt={at('extra')} b="≠ MORE PROFIT" bAt={at('never')} bColor={RED} size={120} /></Dark>},
  {t: at('What'), render: () => <Dark><Checks items={[{text: 'CONSISTENT', at: at('consistent', 1)}, {text: 'MANAGE RISK', at: at('risk', 1)}]} /></Dark>},
  {t: at('Overnight', 2), render: (st) => <Dark><Spread start={st} /></Dark>},
  {t: at('And', 7), render: (st) => <Page start={st} src="faq3.png" srcW={1580} top={120} bg="#fff" marks={[{...FAQ3.night, at: at('night', 2)}, {...FAQ3.nextDay, at: at('next', 2)}]} zooms={[{at: at('night', 2) - 0.4, x: 221, y: 285, z: 2.4}, {at: at('next', 2) - 0.4, x: 900, y: 285, z: 2.4}]} />},
  {t: at('So', 3), render: () => <Dark><Words a="MANAGE YOUR RISK" aAt={at('risk', 2)} b="STAY CONSISTENT" bAt={at('consistent', 2)} bColor={GREEN} size={110} /></Dark>},
];
SCENES.forEach((b, k) => {
  if (k && b.t <= SCENES[k - 1].t) throw new Error(`scene ${k} at ${b.t} is not after scene ${k - 1}`);
});

const Background: React.FC = () => {
  const t = useT();
  const i = beatIndex(SCENES, t);
  return <>{SCENES[i].render(SCENES[i].t)}</>;
};

const Cutout: React.FC = () => {
  const frame = useCurrentFrame();
  const bob = Math.sin(frame / 45) * 4;
  return (
    <div style={{position: 'absolute', left: 0, top: CUT_DROP + bob, width: 1080, height: 1920, filter: 'drop-shadow(0 0 30px rgba(0,0,0,0.55))'}}>
      <Take src="video/cutout.webm" transparent style={{filter: 'contrast(1.06) saturate(1.05)'}} />
    </div>
  );
};

const Captions: React.FC = () => {
  const t = useT();
  const cur = currentChunk(CHUNKS, t);
  if (!cur || t < 0.3) return null; // frame 0 doubles as the cover, so no caption box on it
  return (
    <div style={{position: 'absolute', top: 1690, left: 60, right: 60, display: 'flex', justifyContent: 'center'}}>
      <div style={{background: '#fff', borderRadius: 14, padding: '10px 24px', fontFamily: SANS, fontWeight: 800, fontSize: 64, color: '#000', letterSpacing: -1.5, boxShadow: '0 8px 24px rgba(0,0,0,0.35)', textAlign: 'center'}}>
        {cur.chunk.map((w, i) => (
          <span key={i} style={{color: i === activeIdx(cur.chunk, t) ? PURPLE : '#000'}}>{w.w === 'p.m.' ? 'p.m.' : clean(w.w).replace(/:$/, '')}{i < cur.chunk.length - 1 ? ' ' : ''}</span>
        ))}
      </div>
    </div>
  );
};

export const GS2: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    <Background />
    <Cutout />
    <Captions />
    <Voice />
    <Swooshes times={SCENES.slice(1).map((x) => x.t)} volume={0.2} />
  </AbsoluteFill>
);
