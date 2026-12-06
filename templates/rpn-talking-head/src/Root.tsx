import React from 'react';
import {Composition, continueRender, delayRender} from 'remotion';
import {END} from './timeline';
import {FPS, H, W} from './common';
import {DEPARTURE, SERIF, SERIF_IT} from './fontdata3';
import {GEIST} from './fontgeist';
import {BEBAS} from './fontbebas';
import {Main} from './Main';
import tail from './tail.json'; // extra seconds after the last word (end card)

const handle = delayRender('fonts');
const face = (family: string, b64: string, desc: FontFaceDescriptors = {}) => new FontFace(family, `url(data:font/woff2;base64,${b64}) format('woff2')`, desc).load();
Promise.all([face('Departure Mono', DEPARTURE), face('Instrument Serif', SERIF, {style: 'normal'}), face('Instrument Serif', SERIF_IT, {style: 'italic'}), face('Geist', GEIST, {weight: '100 900'}), new FontFace('Bebas Neue', `url(data:font/ttf;base64,${BEBAS}) format('truetype')`).load()])
  .then((faces) => {
    faces.forEach((f) => document.fonts.add(f));
    continueRender(handle);
  })
  .catch(() => continueRender(handle));

export const Root: React.FC = () => <Composition id="Main" component={Main} durationInFrames={Math.round((END + tail.tail) * FPS)} fps={FPS} width={W} height={H} />;
