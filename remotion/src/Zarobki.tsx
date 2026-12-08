import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import '@fontsource/anton/index.css';
import '@fontsource/inter/800.css';
import '@fontsource/inter/600.css';
import {continueRender, delayRender} from 'remotion';

// Seria YouTube „zarabianie na Vinted” (16:9, jasny styl). Każde zdanie lektora = jeden „beat”:
// zrzut ekranu w telefonie (zbliżenie na kwotę), duża liczba w pigułce, etykieta i podpis.
const fontHandle = delayRender('fonts');
Promise.all(['200px Anton', '800 40px Inter', '600 34px Inter'].map((f) => document.fonts.load(f, 'ŁŚŻĄĘĆŃÓŹ AZ 0123'))).then(() => continueRender(fontHandle));

export type Beat = {audio: string; start: number; end: number; text: string; shot?: string; focus?: number; fx?: number; big?: string; tag?: string; sub?: string; color?: string};
export type ZProps = {lines: Beat[]; total: number; music?: string; handle: string};
export const zarobkiDefaults: ZProps = {lines: [], total: 10, handle: '@vint3dziaarzz'};
export const zarobkiDuration = (p: ZProps) => Math.max(30, Math.round(p.total * 30));

const GREEN = '#16a34a', RED = '#e11d2e', YEL = '#ffd400', INK = '#111114';
const ez = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.bezier(0.2, 0.8, 0.2, 1)});

// ostatnia wartość pola ustawiona w beatach do i-tego włącznie
// nowy zrzut (shot) czyści lewy panel: etykieta/liczba/podpis z wcześniejszych beatów nie przechodzą dalej
const last = <K extends keyof Beat>(lines: Beat[], i: number, k: K): [Beat[K] | undefined, number] => {
  for (let j = i; j >= 0; j--) {
    if (lines[j][k] !== undefined) return [lines[j][k], j];
    if (lines[j].shot && k !== 'focus') break;
  }
  return [undefined, -1];
};
const sp = (t: number, t0: number, fps: number, cfg: object) => (t0 < 0.2 ? 1 : spring({frame: Math.round((t - t0) * fps), fps, config: cfg}));

const Phone: React.FC<{shot: string; focus: number; fx: number; t0: number; ft0: number; t: number}> = ({shot, focus, fx, t0, ft0, t}) => {
  const {fps} = useVideoConfig();
  const enter = t0 < 0 ? 1 : spring({frame: Math.round((t - t0) * fps), fps, config: {damping: 15, stiffness: 140}});
  const z = 1 + 0.38 * ez(t, ft0 + 0.15, ft0 + 0.75) + 0.04 * ez(t, ft0 + 0.75, ft0 + 6);
  const hl = ez(t, ft0 + 0.7, ft0 + 0.95);
  const W = 452, H = 980;
  return (
    <div style={{position: 'absolute', left: 1210, top: 40, width: W + 20, height: H + 20, borderRadius: 58, background: '#1d1d22', padding: 10,
      boxShadow: '0 40px 90px rgba(40,30,10,.28), 0 8px 20px rgba(0,0,0,.15)',
      transform: `translateX(${(1 - enter) * 160}px) rotate(${(1 - enter) * 6 + 2.5}deg)`, opacity: Math.min(1, enter * 1.5)}}>
      <div style={{width: W, height: H, borderRadius: 48, overflow: 'hidden', position: 'relative', background: 'white'}}>
        <Img src={staticFile(shot)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'top', transformOrigin: `${fx * 100}% ${focus * 100}%`, transform: `scale(${z})`}} />
        <div style={{position: 'absolute', left: 14, right: 14, top: focus * H - 62, height: 124, borderRadius: 20, border: `6px solid ${YEL}`,
          boxShadow: `0 0 0 ${4 + 6 * Math.abs(Math.sin(t * 4))}px rgba(255,212,0,.35)`, opacity: hl, transform: `scale(${0.9 + 0.1 * hl})`}} />
      </div>
    </div>
  );
};

const Big: React.FC<{text: string; color: string; t0: number; t: number}> = ({text, color, t0, t}) => {
  const {fps} = useVideoConfig();
  const p = sp(t, t0, fps, {damping: 9, stiffness: 180});
  const size = Math.min(210, 1500 / Math.max(3, text.length));
  const dark = color === YEL || color === 'white';
  return (
    <div style={{display: 'inline-block', background: color, color: dark ? INK : 'white', fontFamily: 'Anton', fontSize: size, lineHeight: 1.08,
      padding: '6px 46px 10px', borderRadius: 40, whiteSpace: 'nowrap', transform: `scale(${0.6 + 0.4 * p}) rotate(${-2 * (1 - p) - 1.5}deg)`, transformOrigin: 'left center',
      boxShadow: '0 18px 0 rgba(0,0,0,.18), 0 30px 60px rgba(0,0,0,.18)'}}>{text}</div>
  );
};

export const Zarobki: React.FC<ZProps> = ({lines, total, music, handle}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  let i = lines.findIndex((l, k) => t < (lines[k + 1]?.start ?? 1e9));
  if (i < 0) i = lines.length - 1;
  const cur = lines[i];
  const [shot, si] = last(lines, i, 'shot');
  const [focus, fi] = last(lines, i, 'focus');
  const [big, bi] = last(lines, i, 'big');
  const [tag, ti] = last(lines, i, 'tag');
  const [sub, ui] = last(lines, i, 'sub');
  const color = (bi >= 0 && lines[bi].color) || GREEN;
  const tagP = ti >= 0 ? sp(t, lines[ti].start, fps, {damping: 12}) : 0;
  const subP = ui >= 0 ? sp(t, lines[ui].start, fps, {damping: 12}) : 0;
  const shotT0 = si >= 0 ? (si === 0 ? -1 : lines[si].start) : 0;
  const focT0 = Math.max(shotT0, fi >= 0 ? (fi === 0 ? -1 : lines[fi].start) : 0);
  const cuts = lines.filter((l, k) => k > 0 && l.shot).map((l) => l.start);
  const pops = lines.filter((l, k) => k > 0 && l.big).map((l) => l.start);
  return (
    <AbsoluteFill style={{background: 'linear-gradient(135deg, #fff7e8 0%, #fdf2f4 45%, #eaf7f0 100%)', overflow: 'hidden'}}>
      <div style={{position: 'absolute', width: 900, height: 900, borderRadius: '50%', left: -250 + 60 * Math.sin(t * 0.3), top: -300, background: 'rgba(255,212,0,.22)', filter: 'blur(90px)'}} />
      <div style={{position: 'absolute', width: 800, height: 800, borderRadius: '50%', left: 1050, top: 500 + 50 * Math.cos(t * 0.25), background: 'rgba(22,163,74,.16)', filter: 'blur(90px)'}} />
      {shot ? <Phone shot={shot} focus={focus ?? 0.3} fx={(fi >= 0 && lines[fi].fx) || 0} t0={shotT0} ft0={focT0} t={t} /> : null}
      <div style={{position: 'absolute', left: 110, top: 150, width: 1060}}>
        {tag ? <div style={{display: 'inline-block', background: RED, color: 'white', fontFamily: 'Inter', fontWeight: 800, fontSize: 44, padding: '10px 28px', borderRadius: 14,
          transform: `translateY(${(1 - tagP) * -30}px) rotate(-2deg)`, opacity: tagP, boxShadow: '0 10px 24px rgba(225,29,46,.3)', textTransform: 'uppercase'}}>{tag}</div> : null}
        <div style={{marginTop: 34, minHeight: 250}}>{big ? <Big key={bi} text={big} color={color} t0={lines[bi].start} t={t} /> : null}</div>
        {sub ? <div style={{display: 'inline-block', marginTop: 34, background: 'white', color: INK, fontFamily: 'Anton', fontSize: 74, padding: '4px 30px 8px', borderRadius: 16,
          transform: `translateX(${(1 - subP) * -60}px) rotate(1deg)`, opacity: subP, boxShadow: '0 10px 30px rgba(0,0,0,.12)', textTransform: 'uppercase', whiteSpace: 'nowrap'}}>{sub}</div> : null}
      </div>
      {cur ? <div style={{position: 'absolute', left: 110, top: 800, width: 1000, fontFamily: 'Inter', fontWeight: 600, fontSize: 38, color: '#2a2a33', lineHeight: 1.32}}>{cur.text}</div> : null}
      <div style={{position: 'absolute', left: 110, right: 110, bottom: 34, height: 8, borderRadius: 4, background: 'rgba(0,0,0,.08)'}}>
        <div style={{width: `${Math.min(100, (t / total) * 100)}%`, height: '100%', borderRadius: 4, background: GREEN}} />
      </div>
      <div style={{position: 'absolute', left: 110, bottom: 56, fontFamily: 'Inter', fontWeight: 800, fontSize: 28, color: '#8a8a94'}}>{handle}</div>
      {lines.map((l, k) => <Sequence key={k} from={Math.round(l.start * fps)}><Audio src={staticFile(l.audio)} /></Sequence>)}
      {cuts.map((c, k) => <Sequence key={'w' + k} from={Math.max(0, Math.round((c - 0.05) * fps))}><Audio src={staticFile('vt3d/whoosh.wav')} volume={0.25} /></Sequence>)}
      {pops.map((c, k) => <Sequence key={'p' + k} from={Math.round(c * fps)}><Audio src={staticFile('vt3d/pop.wav')} volume={0.3} /></Sequence>)}
      <Sequence from={Math.round(0.9 * fps)}><Audio src={staticFile('vt3d/ding.wav')} volume={0.35} /></Sequence>
      {music ? <Audio src={staticFile(music)} volume={0.07} loop /> : null}
    </AbsoluteFill>
  );
};
