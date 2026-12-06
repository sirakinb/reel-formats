import React from 'react';
import {AbsoluteFill, Img, interpolate} from 'remotion';
import {END, at, clamp, media, useT} from './common';
import {Beat, Clip, CreditMeter, Doc, GEIST, Logos, Still, makePhotoTitle, makeReel} from './rpn';

// Clip 3: "The best agent platform I've used, and the fix for its one flaw" (Automation Hour, 3 Dec 2026, ~52:45).
// Footage: Grok's "Introducing Grok Bot". Pages: manor.pentridgemedia.com, github.com/sirakinb/manor.
const BEATS: Beat[] = [
  {t: 0, top: (a, b) => <Clip name="bot-meet" start={a} end={b} />},
  {t: at('Grok Bot', 1), top: (a, b) => <Clip name="bot-logo" start={a} end={b} />},
  {t: at('probably'), top: (a, b) => <Clip name="bot-dock" start={a} end={b} />},
  {t: at('best'), top: (a, b) => <Clip name="bot-ui" start={a} end={b} />},
  {t: at('from'), top: (a, b) => <Clip name="bot-ui2" start={a} end={b} />},
  {t: at('agents', 1), top: (a, b) => <Clip name="bot-dash" start={a} end={b} />},
  {t: at('gripe'), punch: true, top: (a, b) => <Clip name="bot-phone" start={a} end={b} />},
  {t: at('gripe') + 1.0, top: (a, b) => <Clip name="bot-phone2" start={a} end={b} />},
  {t: at('that', 1), top: (a, b) => <Clip name="bot-demo" start={a} end={b} />},
  // Credits section, re-cut 5 Dec (Aki: the meter sat too long): meter drains, Opus, Grok Bot footage, meter hits the limit.
  {t: at('expensive'), top: (a, b) => <CreditMeter start={a} end={b} drainAt={a + 0.1} />},
  {t: at("they're"), top: (a, b) => <Logos start={a} end={b} items={[{name: 'claude', color: '#D97757', at: at('Opus') - 0.1, label: 'OPUS'}]} />},
  {t: at('and', 2), top: (a, b) => <Clip name="bot-email" start={a} end={b} />},
  {t: at('credits', 1), punch: true, top: (a, b) => <CreditMeter start={a} end={b} drainAt={a - 1.0} />},
  {t: at('but', 1), top: (a, b) => <Clip name="bot-teach" start={a} end={b} />},
  {t: at('agent-to-agent'), top: (a, b) => <Clip name="bot-team" start={a} end={b} />},
  {t: at('communicate'), top: (a, b) => <Clip name="bot-notes" start={a} end={b} />},
  {t: at('spin'), top: (a, b) => <Clip name="bot-skill" start={a} end={b} />},
  {t: at('And', 4), top: (a, b) => <Clip name="bot-web" start={a} end={b} />},
  {t: at('platforms', 2), top: (a, b) => <Clip name="bot-nav" start={a} end={b} />},
  {t: at('virtual'), top: (a, b) => <Clip name="bot-draft" start={a} end={b} from={1.0} />},
  {t: at('So', 1), top: (a, b) => <Clip name="bot-end" start={a} end={b} from={0.6} pull />},
  {t: at('Some'), punch: true, top: (a, b) => <Still src="manor.png" start={a} end={b} pos="50% 35%" z={[1.0, 1.1]} />},
  {t: at('Manor.'), top: (a, b) => <Still src="manor.png" start={a} end={b} pos="50% 30%" z={[1.35, 1.5]} origin="50% 30%" />},
  {t: at("It's", 2), top: (a, b) => <Still src="github.png" start={a} end={b} pos="0% 0%" z={[1.25, 1.35]} origin="20% 25%" />},
  {t: at('If'), top: (a, b) => <CreditMeter start={a} end={b} drainAt={a} />},
  {t: at('issue', 1), top: (a, b) => <Still src="manor-m.png" start={a} end={b} pos="50% 30%" z={[1.04, 1.12]} />},
  {t: at('worth'), top: (a, b) => <Still src="github.png" start={a} end={b} pos="50% 0%" z={[1.3, 1.4]} origin="55% 20%" />},
  {t: at('because', 3), top: (a, b) => <Still src="manor.png" start={a} end={b} pos="50% 40%" z={[1.15, 1.3]} origin="50% 55%" />},
  {t: at('connect'), top: (a, b) => <Still src="manor-m.png" start={a} end={b} pos="50% 50%" z={[1.45, 1.6]} origin="50% 57%" />},
  {t: at('ChatGPT') - 0.3, top: (a, b) => <Logos start={a} end={b} items={[{name: 'openai', color: '#111', at: at('ChatGPT') - 0.2, label: 'CHATGPT'}, {name: 'claude', color: '#D97757', at: at('Claude'), label: 'CLAUDE'}]} />},
  {t: at("You don't"), punch: true, top: (a, b) => <ManorEnd start={a} end={b} />},
];

// Last shot: the Manor site with its address, so viewers know where to get it.
const ManorEnd: React.FC<{start: number; end: number}> = ({start, end}) => (
  <>
    <Still src="manor.png" start={start} end={end} pos="50% 35%" z={[1.05, 1.12]} />
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 44, display: 'flex', justifyContent: 'center'}}>
      <div style={{background: 'rgba(10, 8, 18, 0.82)', border: '2px solid #7c52ff', borderRadius: 16, padding: '18px 28px', fontFamily: '"Departure Mono", monospace', fontSize: 42, color: '#fff', letterSpacing: 1, WebkitTextStroke: '0.8px #fff'}}>manor.pentridgemedia.com</div>
    </div>
  </>
);

// Cover / open (Aki, 5 Dec): same style as clip 1's Elon open. Top half: three Grok Bot agents as cards (names and jobs
// exactly as the "Introducing Grok Bot" film labels them; avatar = the real Grok Bot mark cut from the film's end frame, one colour per bot)
// over a blurred shot from the film, then the Bebas title with "best" in Pentridge purple.
const AGENTS = [
  {name: 'Yodo', job: 'Triages thousands of emails per day', x: 70, color: '#7c52ff'},
  {name: 'Louie', job: 'Learns and replicates tricky workflows', x: 250, color: '#2dd4bf'},
  {name: 'Bobby', job: 'Works in the cloud on its own', x: 150, color: '#ff8a4c'},
];
const AgentCards: React.FC<{t: number; until: number}> = ({t, until}) => {
  const p = t / until;
  return (
    <>
      <Img src={media('bot-bg.png')} style={{position: 'absolute', inset: -50, width: 'calc(100% + 100px)', height: 'calc(100% + 100px)', objectFit: 'cover', filter: 'blur(22px) brightness(0.5) saturate(1.1)', transform: `scale(${1 + 0.04 * p})`}} />
      {AGENTS.map((a, k) => (
        <div key={a.name} style={{position: 'absolute', left: a.x + (k % 2 ? -8 : 8) * p, top: 250 + k * 122, width: 760, height: 108, borderRadius: 28,
          background: 'rgba(14,16,20,0.74)', border: '1px solid rgba(255,255,255,0.13)', boxShadow: '0 18px 40px rgba(0,0,0,0.45)',
          display: 'flex', alignItems: 'center', gap: 22, padding: '0 28px', boxSizing: 'border-box'}}>
          {/* The Grok Bot mark, tinted per agent (Aki: each bot a different colour); the eyes stay cut out. */}
          <div style={{width: 66, height: 66, flexShrink: 0, background: a.color, WebkitMaskImage: `url(${media('grokbot-mark.png')})`, maskImage: `url(${media('grokbot-mark.png')})`, WebkitMaskSize: 'contain', maskSize: 'contain'}} />
          <div style={{display: 'flex', flexDirection: 'column', gap: 4}}>
            <div style={{fontFamily: GEIST, fontWeight: 600, fontSize: 40, color: '#fff', lineHeight: 1}}>{a.name}</div>
            <div style={{fontFamily: GEIST, fontWeight: 400, fontSize: 28, color: 'rgba(255,255,255,0.7)', lineHeight: 1.1, whiteSpace: 'nowrap'}}>{a.job}</div>
          </div>
        </div>
      ))}
    </>
  );
};
const Title = makePhotoTitle(['The best AI agent', "I've used"], at('Grok Bot', 1), null, 150, ['BEST'], AgentCards);
const Reel = makeReel(BEATS, Title);

// End card: Aki's Automation Hour promo (3:4 image), faded in right after the last word and held 3 s.
// Shown full width over a blurred, darkened copy of itself so the 9:16 frame stays full.
const FADE_AT = END - 0.15, FADE = 0.35; // starts as the last word ends; the take ends at END
const EndCard: React.FC = () => {
  const t = useT();
  if (t < FADE_AT) return null;
  const o = interpolate(t, [FADE_AT, FADE_AT + FADE], [0, 1], clamp);
  return (
    <AbsoluteFill style={{opacity: o, background: '#000'}}>
      <Img src={media('automation-hour.jpg')} style={{position: 'absolute', inset: -60, width: 'calc(100% + 120px)', height: 'calc(100% + 120px)', objectFit: 'cover', filter: 'blur(40px) brightness(0.55)'}} />
      <Img src={media('automation-hour.jpg')} style={{position: 'absolute', left: 0, top: (1920 - 1080 * 1447 / 1087) / 2, width: 1080,
        WebkitMaskImage: 'linear-gradient(180deg, transparent 0%, #000 6%, #000 94%, transparent 100%)', maskImage: 'linear-gradient(180deg, transparent 0%, #000 6%, #000 94%, transparent 100%)'}} />
    </AbsoluteFill>
  );
};
export const Main: React.FC = () => <><Reel /><EndCard /></>;
