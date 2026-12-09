import React from 'react';
import {
  AbsoluteFill,
  OffthreadVideo,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
  Easing,
} from 'remotion';
import '@fontsource/inter/200.css';
import '@fontsource/inter/300.css';
import '@fontsource/inter/300-italic.css';
import '@fontsource/inter/400.css';
import '@fontsource/inter/400-italic.css';
import '@fontsource/inter/500.css';
import '@fontsource/inter/700.css';
import '@fontsource/inter/800.css';

export const FONT = 'Inter, "Inter Display", system-ui, sans-serif';
export const asset = (p: string) => staticFile(p);
export const vid = (n: string) => staticFile(`ASSETS/video/${n}.mp4`);

export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const easeOut = Easing.bezier(0.16, 1, 0.3, 1);
export const easeInOut = Easing.bezier(0.65, 0, 0.35, 1);

/** Film grain – animated turbulence, very subtle. */
export const Grain: React.FC<{opacity?: number}> = ({opacity = 0.09}) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{mixBlendMode: 'overlay', opacity, pointerEvents: 'none'}}>
      <svg width="100%" height="100%">
        <filter id="grain">
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={frame % 97} />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width="100%" height="100%" filter="url(#grain)" />
      </svg>
    </AbsoluteFill>
  );
};

export const Vignette: React.FC<{strength?: number}> = ({strength = 0.7}) => (
  <AbsoluteFill
    style={{
      background: `radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 38%, rgba(0,0,0,${strength}) 100%)`,
      pointerEvents: 'none',
    }}
  />
);

/**
 * One shot of footage. Lives between `from` and `to` (frames, absolute),
 * fades/zooms in over `inF` frames. Later shots are stacked above earlier ones,
 * so an incoming shot dissolves over the outgoing one.
 */
export const Shot: React.FC<{
  src: string;
  from: number;
  to: number;
  startAt?: number; // seconds into the source
  rate?: number;
  zoom?: [number, number];
  pos?: string; // object-position
  filter?: string;
  inF?: number;
  hard?: boolean; // hard cut, no dissolve
  shiftX?: [number, number];
  children?: React.ReactNode;
}> = ({src, from, to, startAt = 0, rate = 1, zoom = [1.06, 1.14], pos = '50% 50%', filter = '', inF = 7, hard, shiftX = [0, 0], children}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (frame < from || frame >= to) return null;
  const local = frame - from;
  const p = interpolate(frame, [from, to], [0, 1], clamp);
  const inP = hard ? 1 : interpolate(local, [0, inF], [0, 1], {...clamp, easing: easeOut});
  const scale = interpolate(p, [0, 1], zoom) * (1 + (1 - inP) * 0.12);
  const blur = (1 - inP) * 14;
  const tx = interpolate(p, [0, 1], shiftX);
  return (
    <AbsoluteFill style={{opacity: inP}}>
      <AbsoluteFill style={{transform: `translateX(${tx}px) scale(${scale})`, filter: `${filter} blur(${blur}px)`}}>
        <OffthreadVideo
          src={src}
          muted
          startFrom={Math.round(startAt * fps)}
          playbackRate={rate}
          style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos}}
        />
      </AbsoluteFill>
      {children}
    </AbsoluteFill>
  );
};

/** Soft warm light sweep across the frame, peaks at `at`. */
export const LightLeak: React.FC<{at: number; len?: number; color?: string}> = ({at, len = 14, color = '255,170,90'}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [at - len, at, at + len], [0, 1, 0], clamp);
  if (p <= 0) return null;
  const x = interpolate(frame, [at - len, at + len], [-30, 130], clamp);
  return (
    <AbsoluteFill
      style={{
        mixBlendMode: 'screen',
        opacity: p * 0.85,
        background: `radial-gradient(ellipse 60% 90% at ${x}% 40%, rgba(${color},0.9), rgba(${color},0) 70%)`,
        pointerEvents: 'none',
      }}
    />
  );
};

/** White flash that decays – for hits on the beat. */
export const Flash: React.FC<{at: number; len?: number; strength?: number}> = ({at, len = 8, strength = 0.6}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [at, at + len], [strength, 0], clamp);
  if (frame < at || p <= 0) return null;
  return <AbsoluteFill style={{background: '#fff', opacity: p, mixBlendMode: 'screen', pointerEvents: 'none'}} />;
};
