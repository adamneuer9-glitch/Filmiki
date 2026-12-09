import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Loop, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, continueRender, delayRender} from 'remotion';
import '@fontsource/anton/index.css';
import '@fontsource/inter/800.css';
import '@fontsource/inter/600.css';

const fontHandle = delayRender('fonts-reel');
Promise.all(['104px Anton', '800 40px Inter', '600 34px Inter'].map((f) => document.fonts.load(f, 'ŁŚŻĄĘĆŃÓŹ AZ'))).then(() => continueRender(fontHandle));

type Word = [string, number, number];
type Card = {t0: number; t1: number; title: string; items: {t: number; text: string}[]};
export type ReelProps = {
  voice: string; music: string; words: Word[]; media: {src: string; dur: number}[];
  hook: [string, string]; hookEnd: number; accent: string; cards: Card[]; bioAt: number; bioText: [string, string];
  total: number; handle: string; hookTop?: number; pills?: {t0: number; t1: number; text: string}[]; footer?: {t: number; text: string}; cuts?: number[]; capTop?: number; bioTop?: number; bioScale?: number; ring?: {x: number; y: number; w: number; h: number; t1: number}; sfx: {src: string; t: number; vol: number}[];
};
export const reelDefaults: ReelProps = {voice: '', music: '', words: [], media: [], hook: ['', ''], hookEnd: 3, accent: '#EB323C', cards: [],
  bioAt: 99, bioText: ['', ''], total: 10, handle: '', sfx: []};
export const reelDuration = (p: ReelProps) => Math.ceil(p.total * 30);

const ANTON = 'Anton, sans-serif';
const STROKE = '0 0 14px rgba(0,0,0,.9), 0 6px 0 rgba(0,0,0,.85), 3px 3px 0 #000, -3px 3px 0 #000, 3px -3px 0 #000, -3px -3px 0 #000';

const chunks = (ws: Word[]) => {
  const out: Word[][] = []; let cur: Word[] = [];
  ws.forEach((w, i) => {
    cur.push(w);
    const next = ws[i + 1];
    const len = cur.reduce((a, x) => a + x[0].length, 0);
    if (!next || /[.?!,:]$/.test(w[0]) || cur.length >= 3 || len > 14 || next[1] - w[2] > 0.3) { out.push(cur); cur = []; }
  });
  return out;
};

const Bg: React.FC<{p: ReelProps; dim: number}> = ({p, dim}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const cuts = (p.cuts ?? []).map((c) => Math.round(c * fps));
  let per = 3.2 * fps; let idx = Math.floor(f / per) % p.media.length; let start = Math.floor(f / per) * per;
  if (cuts.length) { const k = cuts.filter((c) => f >= c).length; idx = k % p.media.length; start = k ? cuts[k - 1] : 0; per = (cuts[k] ?? start + 4 * fps) - start; }
  const m = p.media[idx]; const local = f - start;
  const zoom = interpolate(local, [0, per], idx % 2 ? [1.1, 1.02] : [1.02, 1.1]);
  const punch = interpolate(local, [0, 5], [1.06, 1], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <AbsoluteFill style={{transform: `scale(${zoom * punch})`, filter: `blur(${dim * 14}px) brightness(${1 - dim * 0.45})`}}>
        <Sequence from={start} layout="none">
          <Loop durationInFrames={Math.max(1, Math.floor(m.dur * fps) - 2)} layout="none">
            <OffthreadVideo src={staticFile(m.src)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
          </Loop>
        </Sequence>
        {p.ring && f < p.ring.t1 * fps ? <div style={{position: 'absolute', left: p.ring.x, top: p.ring.y, width: p.ring.w, height: p.ring.h, borderRadius: 40,
          border: `10px solid ${p.accent}`, boxShadow: `0 0 ${30 + Math.sin(f / 3) * 18}px ${p.accent}`, transform: `scale(${1 + Math.sin(f / 3) * 0.025})`}} /> : null}
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.72) 0%, rgba(0,0,0,0) 26%, rgba(0,0,0,0) 58%, rgba(0,0,0,.78) 100%)'}} />
      {local < 4 && f > 8 ? <AbsoluteFill style={{backgroundColor: '#fff', opacity: interpolate(local, [0, 4], [0.55, 0])}} /> : null}
    </AbsoluteFill>
  );
};

const Hook: React.FC<{p: ReelProps}> = ({p}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const small = f / fps > p.hookEnd;
  const s1 = spring({frame: f, fps, config: {damping: 11, stiffness: 190}});
  const s2 = spring({frame: f - 7, fps, config: {damping: 12, stiffness: 170}});
  const k = spring({frame: f - p.hookEnd * fps, fps, config: {damping: 200}});
  const scale = interpolate(k, [0, 1], [1, 0.62]); const top = interpolate(k, [0, 1], [p.hookTop ?? 300, 170]);
  const shake = f > 1 && f < 12 ? Math.sin(f * 2.4) * (12 - f) * 0.7 : 0;
  return (
    <div style={{position: 'absolute', top, left: 0, right: 0, textAlign: 'center', transform: `translateX(${shake}px) scale(${scale})`, transformOrigin: 'top center'}}>
      <div style={{fontFamily: ANTON, fontSize: 118, lineHeight: 1.05, color: '#fff', textShadow: STROKE, transform: `scale(${interpolate(s1, [0, 1], [1.16, 1])})`}}>{p.hook[0]}</div>
      <div style={{display: 'inline-block', marginTop: 14, padding: '6px 30px 12px', background: p.accent, borderRadius: 18, fontFamily: ANTON, fontSize: 96, lineHeight: 1.1, color: '#fff',
        transform: `scale(${interpolate(s2, [0, 1], [1.12, 1])})`, boxShadow: '0 12px 30px rgba(0,0,0,.5)'}}>{p.hook[1]}</div>
      {small ? null : null}
    </div>
  );
};

const Captions: React.FC<{p: ReelProps}> = ({p}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const t = f / fps;
  const cs = React.useMemo(() => chunks(p.words), [p.words]);
  const c = cs.find((x, i) => t >= x[0][1] - 0.05 && t < (cs[i + 1] ? cs[i + 1][0][1] - 0.05 : x[x.length - 1][2] + 0.4));
  if (!c) return null;
  const s = spring({frame: f - (c[0][1] - 0.05) * fps, fps, config: {damping: 13, stiffness: 240}});
  return (
    <div style={{position: 'absolute', top: p.capTop ?? 1270, left: 60, right: 60, textAlign: 'center', transform: `scale(${interpolate(s, [0, 1], [0.7, 1])})`}}>
      {c.map((w, i) => {
        const on = t >= w[1] - 0.03;
        const cur = on && (i === c.length - 1 || t < c[i + 1][1] - 0.03);
        return <span key={i} style={{display: 'inline-block', margin: '0 24px', fontFamily: ANTON, fontSize: 88, lineHeight: 1.15, textTransform: 'uppercase',
          color: cur ? '#FFD600' : '#fff', opacity: on ? 1 : 0.45, textShadow: STROKE, transform: `scale(${cur ? 1.06 : 1})`}}>{w[0].replace(/[„”]/g, '')}</span>;
      })}
    </div>
  );
};

const CardView: React.FC<{c: Card; accent: string}> = ({c, accent}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const t = f / fps;
  const a = spring({frame: f - c.t0 * fps, fps, config: {damping: 14}});
  const out = interpolate(t, [c.t1 - 0.2, c.t1], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', top: 520, left: 70, right: 70, opacity: out, transform: `translateY(${interpolate(a, [0, 1], [60, 0])}px)`}}>
      <div style={{fontFamily: 'Inter', fontWeight: 800, fontSize: 40, letterSpacing: 3, color: accent, textAlign: 'center', marginBottom: 22, opacity: a, textShadow: '0 3px 10px #000'}}>{c.title}</div>
      {c.items.map((it, i) => {
        const s = spring({frame: f - it.t * fps, fps, config: {damping: 12, stiffness: 200}});
        if (t < it.t) return <div key={i} style={{height: 132}} />;
        return (
          <div key={i} style={{height: 112, marginBottom: 20, borderRadius: 26, background: 'rgba(255,255,255,.97)', display: 'flex', alignItems: 'center', padding: '0 30px',
            transform: `translateX(${interpolate(s, [0, 1], [-900, 0])}px) rotate(${interpolate(s, [0, 1], [-6, 0])}deg)`, boxShadow: '0 14px 36px rgba(0,0,0,.55)'}}>
            <div style={{width: 68, height: 68, borderRadius: 34, background: accent, color: '#fff', fontFamily: ANTON, fontSize: 44, display: 'flex', alignItems: 'center', justifyContent: 'center', marginRight: 26,
              transform: `scale(${spring({frame: f - it.t * fps - 6, fps, config: {damping: 8}})})`}}>✓</div>
            <div style={{fontFamily: ANTON, fontSize: 62, color: '#111', letterSpacing: 1}}>{it.text}</div>
          </div>
        );
      })}
    </div>
  );
};

const Bio: React.FC<{p: ReelProps}> = ({p}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - p.bioAt * fps, fps, config: {damping: 10, stiffness: 160}});
  if (f < p.bioAt * fps) return null;
  const bounce = Math.sin((f - p.bioAt * fps) / 4.5) * 16;
  return (
    <div style={{position: 'absolute', top: p.bioTop ?? 560, left: 0, right: 0, textAlign: 'center', transform: `scale(${s * (p.bioScale ?? 1)})`, transformOrigin: 'top center'}}>
      <div style={{fontFamily: ANTON, fontSize: 150, lineHeight: 1, color: '#FFD600', textShadow: STROKE, transform: `translateY(${-bounce}px)`}}>↑</div>
      <div style={{display: 'inline-block', marginTop: 20, padding: '14px 46px 22px', borderRadius: 30, background: '#FFD600', boxShadow: '0 18px 44px rgba(0,0,0,.6)'}}>
        <div style={{fontFamily: ANTON, fontSize: 60, color: '#111'}}>{p.bioText[0]}</div>
        <div style={{fontFamily: ANTON, fontSize: 124, lineHeight: 1.02, color: '#111'}}>{p.bioText[1]}</div>
      </div>
    </div>
  );
};

const Pills: React.FC<{p: ReelProps}> = ({p}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const t = f / fps;
  const x = (p.pills ?? []).find((q) => t >= q.t0 && t < q.t1);
  if (!x) return null;
  const s = spring({frame: f - x.t0 * fps, fps, config: {damping: 11, stiffness: 220}});
  return (
    <div style={{position: 'absolute', top: 880, left: 50, right: 50, textAlign: 'center', transform: `scale(${interpolate(s, [0, 1], [0.5, 1])})`}}>
      <div style={{display: 'inline-block', padding: '10px 36px 18px', borderRadius: 24, background: p.accent, color: '#fff', fontFamily: ANTON, fontSize: 84, lineHeight: 1.12, boxShadow: '0 14px 36px rgba(0,0,0,.6)'}}>{x.text}</div>
    </div>
  );
};

export const Reel: React.FC<ReelProps> = (p) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig(); const t = f / fps;
  const inCard = p.cards.some((c) => t >= c.t0 && t < c.t1) || t >= p.bioAt;
  const dimS = spring({frame: f - (inCard ? 0 : 9999), fps, config: {damping: 200}});
  const dim = inCard ? Math.min(1, dimS + 0.6) : 0;
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <Bg p={p} dim={dim} />
      {f > 0 && f < 6 ? <AbsoluteFill style={{backgroundColor: p.accent, opacity: interpolate(f, [1, 6], [0.4, 0])}} /> : null}
      <Hook p={p} />
      {p.cards.map((c, i) => (t >= c.t0 && t < c.t1 ? <CardView key={i} c={c} accent={p.accent} /> : null))}
      <Bio p={p} />
      <Pills p={p} />
      {p.footer && t >= p.footer.t ? <div style={{position: 'absolute', top: 1440, left: 0, right: 0, textAlign: 'center'}}>
        <span style={{display: 'inline-block', padding: '8px 30px 12px', borderRadius: 20, background: '#FFD600', color: '#111', fontFamily: ANTON, fontSize: 50,
          transform: `scale(${spring({frame: f - p.footer.t * fps, fps, config: {damping: 10}})})`}}>{p.footer.text}</span></div> : null}
      <Captions p={p} />
      <div style={{position: 'absolute', top: 120, left: 60, right: 60, height: 10, borderRadius: 5, background: 'rgba(255,255,255,.22)'}}>
        <div style={{width: `${(f / durationInFrames) * 100}%`, height: '100%', borderRadius: 5, background: p.accent}} />
      </div>
      <div style={{position: 'absolute', top: 1530, left: 0, right: 0, textAlign: 'center', fontFamily: 'Inter', fontWeight: 600, fontSize: 30, color: 'rgba(255,255,255,.75)', textShadow: '0 2px 8px #000'}}>{p.handle}</div>
      <Audio src={staticFile(p.voice)} />
      <Audio src={staticFile(p.music)} volume={0.09} loop />
      {p.sfx.map((s, i) => <Sequence key={i} from={Math.max(0, Math.round(s.t * fps))}><Audio src={staticFile(s.src)} volume={s.vol} /></Sequence>)}
    </AbsoluteFill>
  );
};
