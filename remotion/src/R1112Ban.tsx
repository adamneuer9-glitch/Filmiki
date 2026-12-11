import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, staticFile, useCurrentFrame, interpolate, spring, useVideoConfig} from 'remotion';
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
    <div style={{position: 'absolute', left: 110, width: 750, top: 1020, textAlign: 'center', transform: `scale(${0.85 + 0.15 * pop})`}}>
      {g.map((w, i) => {
        const on = t >= w.s - 0.03;
        const hl = KEY.test(w.w.replace(/[.,„"]/g, ''));
        return (
          <span key={i} style={{fontFamily: ANTON, fontSize: 92, lineHeight: 1.08, textTransform: 'uppercase', margin: '0 12px', display: 'inline-block',
            color: on ? (hl ? YEL : 'white') : 'rgba(255,255,255,.45)', textShadow: EXTRUDE('#000', 7)}}>{w.w.replace(/[„"]/g, '')}</span>
        );
      })}
    </div>
  );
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
        {t < 3.3 ? <div style={{fontFamily: ANTON, fontSize: 104, lineHeight: 1.02, color: 'white', marginTop: 26, textShadow: EXTRUDE('#000', 8)}}>
          VINTED BLOKUJE<br /><span style={{color: YEL}}>MASĘ KONT</span></div> : null}
      </div>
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
