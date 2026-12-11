import React from 'react';
import {Composition} from 'remotion';
import {Reel, ReelProps} from './Reel';
import {ReelA, ReelAProps} from './ReelA';

export const Root: React.FC = () => (
  <>
  <Composition
    id="Reel"
    component={Reel as any}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={300}
    defaultProps={{voice: 'v26.wav', words: [], scenes: [{t: 'photo', f: 0, src: 'img_polka.png'}], sfx: [], head: ['TEST'], durationInFrames: 300} as ReelProps}
    calculateMetadata={({props}) => ({durationInFrames: (props as ReelProps).durationInFrames})}
  />
  <Composition
    id="ReelA"
    component={ReelA as any}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={300}
    defaultProps={{voice: 'v26b.wav', words: [], scenes: [{t: 'hook', f: 0}], sfx: [], durationInFrames: 300, hookEnd: 60, capStart: 60} as ReelAProps}
    calculateMetadata={({props}) => ({durationInFrames: (props as ReelAProps).durationInFrames})}
  />
  </>
);
