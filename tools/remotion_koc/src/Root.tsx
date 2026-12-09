import React from 'react';
import {Composition} from 'remotion';
import {Reel, ReelProps} from './Reel';

export const Root: React.FC = () => (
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
);
