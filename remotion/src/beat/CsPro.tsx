import React from 'react';
import '@fontsource/barlow-condensed/latin-ext-900.css';
import '@fontsource/barlow-condensed/latin-900.css';
import {AbsoluteFill, Audio, Easing, interpolate, OffthreadVideo, staticFile, useCurrentFrame} from 'remotion';
// Akcje pro graczy: pion, czarne tło, pełny kadr gry na szerokość, metaliczny nick na wejściu, błysk w klatce strzału. Dane cięć z tools/cs_pro.py
export type CsProProps = {id: string; nick: string; top: string; sub: string; len: number; drop: number; beat: number; cuts: number[]; hits: number[]};
const c1 = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const METAL = 'linear-gradient(180deg,#ffffff 0%,#dfe5ec 30%,#7f8a97 49%,#f7fafc 54%,#aab4bf 78%,#565f6a 100%)';
const metal = (size: number): React.CSSProperties => ({fontFamily: '"Barlow Condensed"', fontWeight: 900, fontSize: size, lineHeight: 1, whiteSpace: 'pre', backgroundImage: METAL, WebkitBackgroundClip: 'text', color: 'transparent'});
export const CsPro: React.FC<CsProProps> = ({id, nick, top, sub, len, drop, cuts, hits}) => {
  const f = useCurrentFrame();
  const past = hits.filter((h) => f >= h), lh = past.length ? f - past[past.length - 1] : 999;
  const cut = Math.max(...cuts.filter((x) => f >= x)), lc = f - cut, nx = cuts.find((x) => x > f) ?? 99999;
  const hit = Math.exp(-lh / 4), pre = Math.max(0, 1 - (nx - f) / 4), sw = cut > 0 ? Math.exp(-lc / 2.5) : 0;
  const out = drop - 8, ti = interpolate(f, [4, 20], [0, 1], {...c1, easing: Easing.out(Easing.cubic)}), to = interpolate(f, [out, drop - 1], [0, 1], c1);
  const size = Math.min(330, 1000 / (nick.length * 0.47));
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Audio src={staticFile(`cs/${id}.mp3`)} />
      <div style={{position: 'absolute', left: 0, top: 656, width: 1080, height: 608, overflow: 'hidden'}}>
        <div style={{width: '100%', height: '100%', transform: `translate(${Math.sin(f * 2.7) * 5 * hit}px,${Math.cos(f * 3.3) * 5 * hit}px) scale(${1.015 + 0.03 * hit})`, filter: `brightness(${(f < drop ? 0.72 : 1) + 0.6 * hit}) saturate(${1 + 0.3 * hit}) blur(${pre * 5 + sw * 4}px)`}}>
          <OffthreadVideo src={staticFile(`cs/${id}.mp4`)} muted style={{width: '100%', height: '100%'}} />
        </div>
        <AbsoluteFill style={{background: 'radial-gradient(circle, transparent 60%, rgba(0,0,0,.4) 100%)'}} />
        <AbsoluteFill style={{background: '#fff6e0', mixBlendMode: 'screen', opacity: 0.32 * Math.exp(-lh / 2.2)}} />
      </div>
      {f < drop && (
        <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', opacity: ti * (1 - to), transform: `scale(${1.25 - 0.25 * ti + 0.0006 * f + to * 0.5})`, filter: `blur(${(1 - ti) * 14 + to * 16}px) drop-shadow(0 6px 5px rgba(0,0,0,.8)) drop-shadow(0 0 30px rgba(200,225,255,.35))`}}>
          <div style={{...metal(74), letterSpacing: 10}}>{top}</div>
          <div style={{...metal(size), marginTop: -6}}>{nick}</div>
          <div style={{...metal(64), letterSpacing: 6}}>{sub}</div>
        </AbsoluteFill>
      )}
      <AbsoluteFill style={{background: '#000', opacity: interpolate(f, [len - 16, len - 2], [0, 1], c1)}} />
    </AbsoluteFill>
  );
};
