import React from 'react';
import '@fontsource/barlow-condensed/latin-ext-900.css';
import '@fontsource/barlow-condensed/latin-900.css';
import {AbsoluteFill, Audio, Easing, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
// Próbka stylu CS2: wstęp z wielkimi słowami piosenki, drop, 18 fragów w bit. 60 kl./s, 150 BPM (bit = 24 kl.)
export const CS_LEN = 1510;
const FPS = 60, D = 646, SHOT = 48;
const W: [string, number, number?][] = [['MIAŁEM', 0], ['IŚĆ', .3], ['SPAĆ', .56], ['ALE', 1.1], ['WPADŁ MI', 1.4], ['MECZ', 1.88], ['JESZCZE', 2.34], ['JEDEN', 3.06], ['MÓWIĘ', 3.6], ['JESZCZE', 4.0], ['JEDEN', 4.62], ['WIESZ', 5.14], ['CZTERECH', 5.7], ['NA MNIE', 6.34], ['A JA', 6.8], ['MAM', 7.06], ['TEN', 7.26], ['FLOW', 7.46], ['CISZA', 8.03], ['NA', 8.48], ['SAJCIE', 8.68], ['NO I', 9.12], ['TERAZ', 9.48], ['GO!', 9.9, 10.37]];
const SHOUT: [string, number][] = [['RAZ!', 12.37], ['DWA!', 15.57], ['TRZY!', 18.77], ['CZTERY!', 21.97], ['JESZCZE', 24.1], ['JEDEN', 24.66]];
const CUTS = [2.3, 3.6, 5.45, 6.9, 8.0];
const ST = [
  {fill: 'linear-gradient(180deg,#ffd9ff 0%,#ff6bf0 45%,#c414d6 100%)', glow: '#ff3df0'},
  {fill: 'linear-gradient(180deg,#e8ffff 0%,#47f2ff 45%,#0a86c9 100%)', glow: '#22dcff'},
  {fill: 'linear-gradient(180deg,#ffe0d6 0%,#ff4a3d 45%,#a80014 100%)', glow: '#ff2a2a'},
];
const c1 = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const Word: React.FC<{t: string; l: number; dur: number; s: number; big?: boolean}> = ({t, l, dur, s, big}) => {
  const size = Math.min(big ? 620 : 470, 3100 / Math.max(3.2, t.length)), S = ST[s % 3], out = dur - 7;
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', perspective: 1100}}>
      <div style={{display: 'flex', fontFamily: '"Barlow Condensed"', fontWeight: 900, fontSize: size, lineHeight: 1, transform: `scale(${interpolate(l, [0, 6, dur], [1.55, 1, 1.09], {...c1, easing: Easing.out(Easing.cubic)})}) rotateY(${(s % 2 ? 1 : -1) * interpolate(l, [0, dur], [13, 4], c1)}deg)`, filter: `drop-shadow(0 0 10px ${S.glow}) drop-shadow(0 0 46px ${S.glow}) drop-shadow(0 12px 6px rgba(0,0,0,.55))`}}>
        {t.split('').map((c, i) => {
          const a = interpolate(l - i * 0.8, [0, 4], [0, 1], c1), z = Math.max(0, l - out - i * 0.5);
          return <span key={i} style={{whiteSpace: 'pre', padding: '0 .02em', backgroundImage: S.fill, WebkitBackgroundClip: 'text', color: 'transparent', WebkitTextStroke: '3px rgba(255,255,255,.75)', opacity: a * (dur > 12 ? Math.max(0, 1 - z / 6) : 1), transform: `translateY(${(1 - a) * 90 + (dur > 12 ? z * z * 5 : 0)}px) rotate(${dur > 12 ? z * (i % 2 ? 3 : -3) : 0}deg)`}}>{c}</span>;
        })}
      </div>
    </AbsoluteFill>
  );
};
export const Cs: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS, drop = f >= D, k = drop ? Math.floor((f - D) / SHOT) : -1, l = drop ? (f - D) % SHOT : 0, h = l - 24;
  const cut = drop ? D + k * SHOT : Math.max(0, ...CUTS.filter((x) => t >= x).map((x) => Math.round(x * FPS))), lc = f - cut;
  const hit = drop && h >= 0 ? Math.exp(-h / 5) : 0, sw = Math.exp(-lc / 4), beat = Math.exp(-((f - 22.2) % 24) / 6);
  const scale = 1.05 + (drop ? 0.2 * sw + 0.13 * hit : 0.1 * sw + 0.02 * beat), sh = 34 * hit;
  const wi = W.filter((x) => t >= x[1]).length - 1, we = wi >= 0 ? (W[wi][2] ?? W[wi + 1]?.[1] ?? 10.37) : 0;
  const dark = f >= 622 && f < D;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Audio src={staticFile('cs/mix.mp3')} />
      <AbsoluteFill style={{transform: `translate(${Math.sin(f * 2.7) * sh}px,${Math.cos(f * 3.3) * sh}px) rotate(${(k % 2 ? 1 : -1) * (hit * 1.6 + (drop ? sw * 3 : 0))}deg) scale(${scale})`, filter: sw > 0.35 && lc < 5 ? `blur(${sw * 9}px)` : undefined}}>
        <OffthreadVideo src={staticFile('cs/base.mp4')} muted />
        {drop && k % 3 === 1 && h >= 0 && h < 12 && <Sequence from={D}><AbsoluteFill style={{mixBlendMode: 'screen', opacity: 1 - h / 12}}><OffthreadVideo src={staticFile('cs/neon.mp4')} muted /></AbsoluteFill></Sequence>}
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'radial-gradient(circle, transparent 50%, rgba(0,0,0,.62) 100%)'}} />
      {drop && h >= 0 && h < 13 && [45, 135, 225, 315].map((a) => <div key={a} style={{position: 'absolute', left: 960, top: 540, width: 46, height: 8, background: '#fff', boxShadow: '0 0 16px #ff2a55', transformOrigin: '0 50%', transform: `rotate(${a}deg) translate(${24 + h * 2}px,-4px)`, opacity: 1 - h / 13}} />)}
      {!drop && wi >= 0 && t < we && <Word key={wi} t={W[wi][0]} l={f - W[wi][1] * FPS} dur={(we - W[wi][1]) * FPS} s={wi} big={W[wi][0].length < 5} />}
      {dark && <AbsoluteFill style={{background: '#000'}} />}
      {drop && SHOUT.map(([w, a], i) => { const x = f - a * FPS, du = i < 4 ? 38 : i === 4 ? 33 : 26; return x >= 0 && x < du ? <Word key={i} t={w} l={x} dur={du} s={i + 2} big /> : null; })}
      <AbsoluteFill style={{background: k % 4 === 2 ? '#ff3df0' : '#fff', mixBlendMode: 'screen', opacity: f >= D && f < D + 20 ? Math.exp(-(f - D) / 6) : cut > 0 ? 0.55 * Math.exp(-lc / 2.5) : 0}} />
      <AbsoluteFill style={{background: '#000', opacity: interpolate(f, [CS_LEN - 14, CS_LEN - 2], [0, 1], c1)}} />
    </AbsoluteFill>
  );
};
