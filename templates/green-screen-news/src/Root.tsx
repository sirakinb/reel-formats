import React from 'react';
import {Composition, continueRender, delayRender} from 'remotion';
import {GEIST, GEIST_MONO} from './fontdata';
import {END} from './timeline';
import {FPS, H, W} from './common';
import {GS2} from './GS2';

const handle = delayRender('fonts');
Promise.all([
  new FontFace('Geist', `url(data:font/woff2;base64,${GEIST}) format('woff2')`, {weight: '100 900'}).load(),
  new FontFace('Geist Mono', `url(data:font/woff2;base64,${GEIST_MONO}) format('woff2')`, {weight: '100 900'}).load(),
])
  .then((faces) => {
    faces.forEach((f) => document.fonts.add(f));
    continueRender(handle);
  })
  .catch(() => continueRender(handle));

export const Root: React.FC = () => <Composition id="Main" component={GS2} durationInFrames={Math.round(END * FPS)} fps={FPS} width={W} height={H} />;
