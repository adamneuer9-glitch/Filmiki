import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, staticFile, useCurrentFrame, interpolate, spring, useVideoConfig} from 'remotion';
import {ANTON, INTER, YEL, EXTRUDE} from './VT3D';
import WORDS from '../public/r1112/words.json';

type W = {w: string; s: number; e: number};
const words = WORDS as W[];
export const R1112_FPS = 30;
export const R1112_FRAMES = Math.ceil((words[words.length - 1].e + 0.9) * R1112_FPS);

// grupy po 2–3 słowa, łamane na kropkach/przecinkach
const groups: W[][] = [];
{
  let g: W[] = [];
  for (const w of words) {
    g.push(w);
    const end = /[.,!?]$/.test(w.w);
    const len = g.map((x) => x.w).join(' ').length;
    if (end || g.length >= 3 || len > 16) { groups.push(g); g = []; }
  }
  if (g.length) groups.push(g);
}
const KEY = /^(ban|bana|blokuje|blokad|zbanowany|oryginalne|podróbki|Pro|nie|poradnik|odblokowane|BAN,|support|firm)/i;

const Captions: React.FC<{t: number}> = ({t}) => {
  const {fps} = useVideoConfig();
  let gi = groups.findIndex((g, i) => t >= g[0].s - 0.05 && (i === groups.length - 1 || t < groups[i + 1][0].s - 0.05));
  if (gi < 0) return null;
  const g = groups[gi];
  const pop = spring({frame: Math.round((t - g[0].s + 0.05) * fps), fps, config: {damping: 14, stiffness: 220}});
  return (
    <div style={{position: 'absolute', left: 110, width: 750, top: 1235, textAlign: 'center', transform: `scale(${0.85 + 0.15 * pop})`}}>
      {g.map((w, i) => {
        const on = t >= w.s - 0.03;
        const hl = KEY.test(w.w.replace(/[.,„"]/g, ''));
        return (
          <span key={i} style={{fontFamily: ANTON, fontSize: 80, lineHeight: 1.05, textTransform: 'uppercase', margin: '0 12px', display: 'inline-block',
            color: on ? (hl ? YEL : 'white') : 'rgba(255,255,255,.45)', textShadow: EXTRUDE('#000', 7)}}>{w.w.replace(/[„"]/g, '')}</span>
        );
      })}
    </div>
  );
};


const SRC = 'portalspozywczy.pl • 23.10.2026';
type Sc = {a: number; b: number; img: string; w?: number; label?: string; tilt?: number};
const SCENES: Sc[] = [
  {a: 3.7, b: 6.65, img: 'a_head.png', label: SRC, tilt: -2},
  {a: 6.65, b: 7.8, img: 'a_podrobka.png', label: SRC, tilt: 2},
  {a: 10.75, b: 15.3, img: 'a_podrobka.png', label: SRC, tilt: -1.5},
  {a: 17.6, b: 22.6, img: 'a_pro.png', label: SRC, tilt: 1.5},
  {a: 22.6, b: 26.5, img: 'a_skargi.png', label: SRC, tilt: -1.5},
  {a: 26.5, b: 29.3, img: 'poradnik.png', label: 'mój poradnik', tilt: 1.5},
  {a: 29.3, b: 32.6, img: 'linktree.jpg', w: 560, label: 'link w bio', tilt: -1.5},
];
const Card: React.FC<{t: number; s: Sc}> = ({t, s}) => {
  const {fps} = useVideoConfig();
  if (t < s.a - 0.02 || t >= s.b) return null;
  const k = spring({frame: Math.round((t - s.a) * fps), fps, config: {damping: 13, stiffness: 170}});
  const out = interpolate(t, [s.b - 0.15, s.b], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const w = s.w ?? 750;
  const z = 1 + 0.03 * (t - s.a);
  return (
    <div style={{position: 'absolute', left: 110 + (750 - w) / 2, width: w, top: 400, opacity: out, height: 800, display: 'flex', flexDirection: 'column', justifyContent: 'center',
      transform: `perspective(1400px) translateY(${(1 - k) * 260}px) rotateX(${(1 - k) * 25}deg) rotate(${(s.tilt ?? 0) * k}deg) scale(${(0.8 + 0.2 * k) * Math.min(z, 1.08)})`}}>
      <Img src={staticFile('r1112/' + s.img)} style={{width: w, maxHeight: 740, objectFit: 'contain', borderRadius: 22, boxShadow: '0 24px 60px rgba(0,0,0,.6), 0 0 0 6px rgba(255,255,255,.9)'}} />
      {s.label ? <div style={{alignSelf: 'center', marginTop: 18, background: 'rgba(0,0,0,.75)', color: 'white', fontFamily: INTER, fontWeight: 700, fontSize: 30, padding: '6px 18px', borderRadius: 14}}>{s.label}</div> : null}
    </div>
  );
};
const Chip: React.FC<{t: number; a: number; b: number; y: number; bg: string; text: string; size?: number}> = ({t, a, b, y, bg, text, size = 66}) => {
  const {fps} = useVideoConfig();
  if (t < a || t >= b) return null;
  const k = spring({frame: Math.round((t - a) * fps), fps, config: {damping: 9, stiffness: 200}});
  return <div style={{position: 'absolute', left: 110, width: 750, top: y, textAlign: 'center', transform: `scale(${k}) rotate(${(1 - k) * -8 - 2}deg)`}}>
    <span style={{display: 'inline-block', background: bg, color: bg === YEL ? '#111' : 'white', fontFamily: ANTON, fontSize: size, padding: '8px 30px', borderRadius: 20, boxShadow: '0 10px 0 rgba(0,0,0,.4)', whiteSpace: 'nowrap'}}>{text}</span></div>;
};

export const R1112Ban: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / R1112_FPS;
  const hookIn = spring({frame: f, fps: R1112_FPS, config: {damping: 12}});
  const zoom = interpolate(t, [0, 40], [1.0, 1.08]);
  const endT = words[words.length - 7].s; // "Napiszcie BAN"
  const cta = spring({frame: Math.max(0, f - Math.round(endT * R1112_FPS)), fps: R1112_FPS, config: {damping: 10}});
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{transform: `scale(${zoom})`}}>
        <OffthreadVideo src={staticFile('r1112/ekran.mp4')} muted style={{width: 1080, height: 1920, objectFit: 'cover', filter: 'brightness(.62) saturate(1.05)'}} />
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 45%, rgba(0,0,0,.55) 75%, rgba(0,0,0,.25) 100%)'}} />
      {/* stały nagłówek */}
      <div style={{position: 'absolute', top: 270, left: 110, width: 750, textAlign: 'center', transform: `scale(${hookIn})`}}>
        <div style={{display: 'inline-block', background: '#e11d48', color: 'white', fontFamily: ANTON, fontSize: 64, padding: '6px 30px', borderRadius: 18,
          transform: 'rotate(-2deg)', boxShadow: '0 8px 0 rgba(0,0,0,.35)'}}>🚫 BAN NA VINTED?</div>
        {t < 3.65 ? <div style={{fontFamily: ANTON, fontSize: 104, lineHeight: 1.02, color: 'white', marginTop: 26, textShadow: EXTRUDE('#000', 8)}}>
          VINTED BLOKUJE<br /><span style={{color: YEL}}>MASĘ KONT</span></div> : null}
      </div>
      {SCENES.map((s, i) => <Card key={i} t={t} s={s} />)}
      <Chip t={t} a={7.8} b={10.75} y={560} bg={'#e11d48'} text="POWÓD BANA:" size={60} />
      <Chip t={t} a={9.3} b={10.75} y={700} bg={YEL} text="① SPRZEDAŻ KOMERCYJNA" size={64} />
      <Chip t={t} a={10.75} b={15.3} y={415} bg={YEL} text="② PODEJRZENIE PODRÓBKI" size={60} />
      <Chip t={t} a={15.3} b={17.6} y={560} bg={'#e11d48'} text="ZBANOWANY" size={110} />
      <Chip t={t} a={15.9} b={17.6} y={740} bg={YEL} text="ZA ORYGINAŁY ❌" size={90} />
      <Chip t={t} a={19.1} b={22.6} y={415} bg={'#e11d48'} text="VINTED PRO W POLSCE: BRAK ❌" size={52} />
      <Chip t={t} a={24.85} b={26.5} y={415} bg={'#e11d48'} text="BAN ZA WŁASNĄ SZAFĘ 😡" size={56} />
      {t < endT - 0.05 ? <Captions t={t} /> : (
        <div style={{position: 'absolute', left: 110, width: 750, top: 900, textAlign: 'center', transform: `scale(${cta})`}}>
          <div style={{fontFamily: ANTON, fontSize: 80, color: 'white', textShadow: EXTRUDE('#000', 7)}}>NAPISZ W KOMENTARZU</div>
          <div style={{display: 'inline-block', marginTop: 20, background: YEL, color: '#111', fontFamily: ANTON, fontSize: 190, padding: '0 60px', borderRadius: 30,
            transform: `rotate(-3deg) scale(${1 + 0.04 * Math.sin(t * 8)})`, boxShadow: '0 12px 0 rgba(0,0,0,.4)'}}>BAN</div>
          <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 46, color: 'white', marginTop: 34, textShadow: EXTRUDE('#000', 4)}}>a podeślę Ci poradnik 📩</div>
        </div>
      )}
      <Audio src={staticFile('r1112/glos.wav')} />
    </AbsoluteFill>
  );
};
