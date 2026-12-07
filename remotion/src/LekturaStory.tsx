import React from 'react';
import {AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, continueRender, delayRender} from 'remotion';
import '@fontsource/inter/800.css';
import '@fontsource/inter/900.css';

// Lektury "opowieść" (7.12) — format wzorowany na kanałach animowanych historii (np. @olekzcs):
// hook "Jeśli X… dopóki nie Y" od 1. klatki, historia z czasem i eskalacją zamiast streszczenia,
// postać z minami + rekwizyty UI (karta, czat, data, licznik), nowy obraz co 2–3 s,
// napisy 2 linie pod obrazem: wypowiedziane słowa białe, reszta szara, słowo-klucz w kolorze.
const fh = delayRender('fonts-ls');
Promise.all(['900 60px Inter', '800 40px Inter'].map((f) => document.fonts.load(f, 'ŁŚŻĄĘĆŃÓŹ AZ'))).then(() => continueRender(fh));

type W = [string, number, number, number]; // słowo, start, koniec, kolor 0/1(żółty)/2(czerwony)
export type Chunk = {t: number; end: number; words: W[]};
export type Char = {name?: string; emo?: string; shirt?: string; hair?: string; acc?: string; skin?: string; female?: boolean};
export type Scene = {t: number; kind: string; [k: string]: any};
export type LSProps = {audio: string; total: number; series: string; chunks: Chunk[]; scenes: Scene[]};
export const lsDefaults: LSProps = {audio: '', total: 5, series: 'LEKTURA · CZĘŚĆ 1', chunks: [], scenes: []};
export const lsDuration = (p: LSProps) => Math.ceil(p.total * 30);

const INTER = 'Inter, sans-serif';
const YEL = '#FFD233';
const RED = '#FF4757';
const GREEN = '#2ED573';
const CX = 500;
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const useT = () => {const f = useCurrentFrame(); const {fps} = useVideoConfig(); return {f, fps, s: f / fps};};
const pop = (f: number, fps: number, t0: number, d = 0) => t0 < 0.05 ? 1 : spring({frame: f - (t0 + d) * fps, fps, config: {damping: 13, stiffness: 170}});

// ---------- postać (płaska, duże oczy, miny) ----------
export const Person: React.FC<{c: Char; size?: number; t0?: number}> = ({c, size = 360, t0 = 0}) => {
  const {f, s} = useT();
  const emo = c.emo || 'neutral';
  const skin = c.skin || '#F2C9A0';
  const hair = c.hair || '#3B2A20';
  const shirt = c.shirt || '#3B4A6B';
  const blink = (Math.floor((s + t0 * 0.7) * 10) % 37) === 0;
  const bob = Math.sin(f / 9) * 3;
  const eyeR = emo === 'shock' ? 30 : 26;
  const pup = emo === 'shock' ? 9 : 12;
  const look = emo === 'side' ? 7 : 0;
  const brow = {neutral: [0, 0], happy: [-6, -6], sad: [10, -10], angry: [-12, 12], shock: [-14, -14], side: [0, 0], smug: [-8, 4]}[emo] || [0, 0];
  const mouth: Record<string, React.ReactNode> = {
    neutral: <path d="M-22 70 Q0 78 22 70" stroke="#5a2b1c" strokeWidth={7} fill="none" strokeLinecap="round" />,
    side: <path d="M-18 72 L18 70" stroke="#5a2b1c" strokeWidth={7} fill="none" strokeLinecap="round" />,
    happy: <path d="M-30 62 Q0 98 30 62 Z" fill="#7a2e22" />,
    smug: <path d="M-24 72 Q8 82 28 62" stroke="#5a2b1c" strokeWidth={7} fill="none" strokeLinecap="round" />,
    sad: <path d="M-24 80 Q0 62 24 80" stroke="#5a2b1c" strokeWidth={7} fill="none" strokeLinecap="round" />,
    angry: <path d="M-24 78 Q0 66 24 78" stroke="#5a2b1c" strokeWidth={8} fill="none" strokeLinecap="round" />,
    shock: <ellipse cx={0} cy={76} rx={16} ry={20} fill="#7a2e22" />,
  };
  const eye = (x: number, side: number) => (
    <g>
      <ellipse cx={x} cy={8} rx={eyeR} ry={blink ? 3 : eyeR} fill="#fff" stroke="#1d1d1d" strokeWidth={5} />
      {!blink && <circle cx={x + look} cy={10} r={pup} fill="#1d1d1d" />}
      <path d={`M${x - 26} ${-34 + brow[side === -1 ? 0 : 1]} L${x + 26} ${-34 + brow[side === -1 ? 1 : 0]}`} stroke={hair} strokeWidth={9} strokeLinecap="round" />
    </g>
  );
  return (
    <svg width={size} height={size * 1.25} viewBox="-200 -230 400 500" style={{overflow: 'visible', transform: `translateY(${bob}px)`}}>
      {/* tułów */}
      <path d="M-150 270 Q-150 150 -60 128 L60 128 Q150 150 150 270 Z" fill={shirt} />
      <path d="M-34 128 L0 168 L34 128" fill={c.acc === 'suit' ? '#fff' : 'rgba(0,0,0,.18)'} />
      {c.acc === 'suit' && <path d="M-8 150 L0 200 L8 150 Z" fill={RED} />}
      <rect x={-26} y={96} width={52} height={40} fill={skin} />
      {/* włosy z tyłu (kobieta) */}
      {c.female && <path d="M-118 -40 Q-130 120 -80 150 L80 150 Q130 120 118 -40 Z" fill={hair} />}
      {/* głowa */}
      <ellipse cx={0} cy={0} rx={112} ry={124} fill={skin} />
      <ellipse cx={-112} cy={14} rx={16} ry={24} fill={skin} />
      <ellipse cx={112} cy={14} rx={16} ry={24} fill={skin} />
      {/* włosy */}
      <path d={c.female ? 'M-116 -10 Q-120 -130 0 -132 Q120 -130 116 -10 Q60 -90 -20 -70 Q-80 -60 -116 -10 Z' : 'M-110 -30 Q-118 -128 0 -130 Q118 -128 110 -30 Q90 -86 30 -80 Q-40 -96 -110 -30 Z'} fill={hair} />
      {eye(-44, -1)}
      {eye(44, 1)}
      {(emo === 'sad' || emo === 'shock') && <ellipse cx={-62} cy={48} rx={14} ry={7} fill="rgba(255,120,120,.35)" />}
      {mouth[emo] || mouth.neutral}
      {c.acc === 'glasses' && <g stroke="#1d1d1d" strokeWidth={6} fill="none"><circle cx={-44} cy={8} r={38} /><circle cx={44} cy={8} r={38} /><path d="M-6 8 L6 8" /></g>}
      {c.acc === 'beard' && <path d="M-80 50 Q0 170 80 50 Q60 110 0 112 Q-60 110 -80 50 Z" fill={hair} />}
      {c.acc === 'tophat' && <g><rect x={-80} y={-250} width={160} height={130} rx={10} fill="#1b1b22" /><rect x={-120} y={-132} width={240} height={22} rx={10} fill="#1b1b22" /><rect x={-80} y={-160} width={160} height={18} fill={RED} /></g>}
      {c.acc === 'crown' && <path d="M-80 -112 L-80 -190 L-40 -150 L0 -205 L40 -150 L80 -190 L80 -112 Z" fill={YEL} stroke="#b8860b" strokeWidth={5} />}
      {c.acc === 'cap' && <g><path d="M-112 -60 Q-110 -150 0 -150 Q110 -150 112 -60 Z" fill="#2f3e2c" /><rect x={-40} y={-150} width={80} height={14} fill="#2f3e2c" /></g>}
      {c.acc === 'hood' && <path d="M-150 60 Q-160 -170 0 -170 Q160 -170 150 60 Q130 -100 0 -120 Q-130 -100 -150 60 Z" fill="#5b4636" />}
    </svg>
  );
};

const Name: React.FC<{text: string; color?: string}> = ({text, color = YEL}) => (
  <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 38, color: '#0b1020', background: color, padding: '8px 22px', borderRadius: 12, whiteSpace: 'nowrap'}}>{text}</div>
);

const Panel: React.FC<{children: React.ReactNode; red?: boolean; w?: number}> = ({children, red, w = 700}) => (
  <div style={{width: w, background: red ? 'rgba(120,20,36,.92)' : 'rgba(22,30,52,.95)', border: `3px solid ${red ? RED : 'rgba(120,150,220,.35)'}`,
    borderRadius: 26, padding: 32, boxShadow: '0 30px 80px rgba(0,0,0,.5)', boxSizing: 'border-box'}}>{children}</div>
);

// ---------- sceny ----------
const SceneView: React.FC<{sc: Scene; next: number}> = ({sc, next}) => {
  const {f, fps, s} = useT();
  const k = pop(f, fps, sc.t);
  const style: React.CSSProperties = {position: 'absolute', left: CX, top: 700, transform: `translate(-50%,-50%) scale(${0.85 + 0.15 * k})`, opacity: Math.min(1, k * 1.4),
    display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 22};
  const local = s - sc.t + (sc.t < 0.05 ? 2 : 0); // hook: pierwsza scena pełna od 1. klatki
  const span = Math.max(0.5, next - sc.t);
  switch (sc.kind) {
    case 'char':
      return <div style={style}>{sc.label && <Name text={sc.label} color={sc.labelColor || YEL} />}<Person c={sc.c} size={sc.size || 400} t0={sc.t} />{sc.c.name && <Name text={sc.c.name} color="#fff" />}</div>;
    case 'duo':
      return (
        <div style={style}>
          {sc.label && <Name text={sc.label} color={sc.labelColor || YEL} />}
          <div style={{display: 'flex', alignItems: 'center', gap: 6}}>
            {[sc.a, sc.b].map((c: Char, i: number) => (
              <div key={i} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10, transform: `scale(${pop(f, fps, sc.t, i * 0.25)})`}}>
                <Person c={c} size={300} t0={sc.t + i} />
                {c.name && <Name text={c.name} color="#fff" />}
              </div>
            ))}
          </div>
          {sc.vs && <div style={{position: 'absolute', top: '46%', fontFamily: INTER, fontWeight: 900, fontSize: 90, color: YEL, textShadow: '0 6px 0 #000'}}>VS</div>}
        </div>
      );
    case 'card':
      return (
        <div style={style}>
          <Panel red={sc.red}>
            <div style={{display: 'flex', gap: 26, alignItems: 'center'}}>
              <div style={{width: 150, height: 150, borderRadius: 20, background: '#0e1426', overflow: 'hidden', display: 'flex', justifyContent: 'center', alignItems: 'flex-start'}}>
                {sc.c ? <div style={{marginTop: -6}}><Person c={sc.c} size={150} t0={sc.t} /></div> : <div style={{fontSize: 100}}>{sc.icon}</div>}
              </div>
              <div>
                <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 52, color: '#fff'}}>{sc.title}</div>
                <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 30, color: '#9fb0d8', marginTop: 6}}>{sc.sub}</div>
              </div>
            </div>
            <div style={{marginTop: 26, display: 'flex', flexDirection: 'column', gap: 14}}>
              {(sc.rows || []).map((r: string[], i: number) => {
                const a = interpolate(local, [0.3 + i * 0.45, 0.6 + i * 0.45], [0, 1], clamp);
                return (
                  <div key={i} style={{display: 'flex', justifyContent: 'space-between', fontFamily: INTER, fontWeight: 800, fontSize: 36, opacity: a, transform: `translateX(${(1 - a) * 40}px)`,
                    background: 'rgba(255,255,255,.06)', borderRadius: 14, padding: '14px 20px'}}>
                    <span style={{color: '#9fb0d8'}}>{r[0]}</span><span style={{color: r[2] === 'r' ? RED : r[2] === 'g' ? GREEN : YEL}}>{r[1]}</span>
                  </div>
                );
              })}
            </div>
            {sc.stamp && local > 0.9 && (
              <div style={{position: 'absolute', left: '50%', top: '55%', transform: `translate(-50%,-50%) rotate(-10deg) scale(${1 + 1.5 * (1 - pop(f, fps, sc.t, 0.9))})`,
                border: `8px solid ${RED}`, color: RED, fontFamily: INTER, fontWeight: 900, fontSize: 84, padding: '6px 30px', borderRadius: 16, background: 'rgba(0,0,0,.65)', whiteSpace: 'nowrap'}}>{sc.stamp}</div>
            )}
          </Panel>
        </div>
      );
    case 'chat': {
      const msgs: any[] = sc.msgs || [];
      const per = span / Math.max(1, msgs.length);
      return (
        <div style={style}>
          <Panel w={720}>
            <div style={{display: 'flex', alignItems: 'center', gap: 16, marginBottom: 20}}>
              <div style={{width: 64, height: 64, borderRadius: 32, background: '#e67e22', display: 'flex', justifyContent: 'center', alignItems: 'center', fontSize: 38}}>{sc.icon || '✉️'}</div>
              <div><div style={{fontFamily: INTER, fontWeight: 900, fontSize: 36, color: '#fff'}}>{sc.from}</div><div style={{fontFamily: INTER, fontWeight: 800, fontSize: 24, color: GREEN}}>{sc.status || 'teraz'}</div></div>
            </div>
            <div style={{display: 'flex', flexDirection: 'column', gap: 14, minHeight: 200}}>
              {msgs.map((m, i) => {
                const mine = typeof m === 'object' && m.me;
                const txt = typeof m === 'object' ? m.t : m;
                const a = pop(f, fps, sc.t, i * per + 0.15);
                if (local < i * per + 0.1) return null;
                return (
                  <div key={i} style={{alignSelf: mine ? 'flex-end' : 'flex-start', maxWidth: 560, background: mine ? '#2f6fed' : '#2a3557', color: '#fff', fontFamily: INTER, fontWeight: 800,
                    fontSize: 36, padding: '16px 24px', borderRadius: 24, transform: `scale(${a})`, transformOrigin: mine ? 'right' : 'left'}}>{txt}</div>
                );
              })}
            </div>
          </Panel>
        </div>
      );
    }
    case 'stamp':
      return (
        <div style={style}>
          {sc.label && <Name text={sc.label} color={sc.labelColor || '#fff'} />}
          <div style={{width: 380, borderRadius: 30, overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,.5)', background: '#fff'}}>
            <div style={{background: RED, color: '#fff', fontFamily: INTER, fontWeight: 900, fontSize: 46, textAlign: 'center', padding: '14px 0'}}>{sc.top}</div>
            <div style={{color: '#111', fontFamily: INTER, fontWeight: 900, fontSize: sc.big.length > 4 ? 110 : 170, textAlign: 'center', padding: '20px 0 30px'}}>{sc.big}</div>
          </div>
        </div>
      );
    case 'big': {
      let txt = sc.text;
      if (sc.count) {
        const v = Math.round(interpolate(local, [0.1, Math.min(1.6, span * 0.8)], [sc.count[0], sc.count[1]], clamp));
        txt = v.toLocaleString('pl-PL').replace(/ /g, ' ') + (sc.count[2] || '');
      }
      const sh = sc.shake ? Math.sin(f * 2.3) * 6 * Math.max(0, 1 - local * 2) : 0;
      return (
        <div style={{...style, marginLeft: sh}}>
          {sc.label && <Name text={sc.label} color={sc.labelColor || YEL} />}
          <div style={{fontSize: sc.iconSize || 260, lineHeight: 1, transform: `rotate(${Math.sin(f / 12) * 4}deg)`}}>{sc.icon}</div>
          {txt && <div style={{fontFamily: INTER, fontWeight: 900, fontSize: sc.size || 96, color: sc.color === 'r' ? RED : sc.color === 'g' ? GREEN : sc.color === 'w' ? '#fff' : YEL,
            textAlign: 'center', maxWidth: 760, lineHeight: 1.05, textShadow: '0 8px 0 rgba(0,0,0,.5)'}}>{txt}</div>}
          {sc.sub && <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 36, color: '#9fb0d8', textAlign: 'center', maxWidth: 700}}>{sc.sub}</div>}
          {sc.bar !== undefined && (
            <div style={{width: 600, height: 34, borderRadius: 17, background: 'rgba(255,255,255,.12)', overflow: 'hidden'}}>
              <div style={{height: '100%', width: `${interpolate(local, [0.1, 1.4], [sc.bar[0], sc.bar[1]], clamp)}%`, background: sc.bar[1] < sc.bar[0] ? RED : GREEN, borderRadius: 17}} />
            </div>
          )}
        </div>
      );
    }
    case 'lesson':
      return (
        <div style={style}>
          <div style={{fontFamily: 'Georgia, serif', fontStyle: 'italic', fontSize: 50, color: RED, background: '#fff4e0', padding: '8px 30px', transform: 'rotate(-3deg)', borderRadius: 8}}>{sc.label || 'Na maturę'}</div>
          <Panel w={740}>
            <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 58, color: '#fff', textAlign: 'center', lineHeight: 1.15}}>
              {(sc.text as string).split('|').map((x, i) => <div key={i} style={{color: i === 1 ? YEL : '#fff', opacity: interpolate(local, [i * 0.5, i * 0.5 + 0.3], [0, 1], clamp)}}>{x}</div>)}
            </div>
          </Panel>
        </div>
      );
    case 'end':
      return (
        <div style={style}>
          <div style={{fontFamily: 'Georgia, serif', fontWeight: 700, fontSize: 120, color: '#fff', textAlign: 'center', lineHeight: 1}}>{sc.title}</div>
          <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 74, color: '#4fa3ff'}}>{sc.text}</div>
          <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 34, color: '#9fb0d8'}}>{sc.sub}</div>
        </div>
      );
    default:
      return null;
  }
};

// ---------- napisy: 2 linie, białe = powiedziane, szare = jeszcze nie ----------
const Captions: React.FC<{p: LSProps}> = ({p}) => {
  const {s} = useT();
  const ch = p.chunks.find((c) => s >= c.t - 0.05 && s < c.end + 0.25) || null;
  if (!ch) return null;
  return (
    <div style={{position: 'absolute', left: 110, width: 760, top: 1170, textAlign: 'center', fontFamily: INTER, fontWeight: 900, fontSize: 64, lineHeight: 1.12, textTransform: 'uppercase'}}>
      {ch.words.map(([w, a, , col], i) => {
        const said = s >= a - 0.03;
        const c = col === 1 ? YEL : col === 2 ? RED : '#fff';
        return <span key={i} style={{color: said ? c : 'rgba(150,160,185,.55)', textShadow: said ? '0 5px 0 rgba(0,0,0,.6)' : 'none'}}>{w}{' '}</span>;
      })}
    </div>
  );
};

export const LekturaStory: React.FC<LSProps> = (p) => {
  const {s, f} = useT();
  let k = 0;
  p.scenes.forEach((x, i) => {if (s >= x.t - 0.02) k = i;});
  const sc = p.scenes[k];
  const next = p.scenes[k + 1]?.t ?? p.total;
  const red = sc?.bg === 'red';
  const kick = sc && sc.t > 0.05 ? spring({frame: f - sc.t * 30, fps: 30, config: {damping: 12}}) : 1;
  return (
    <AbsoluteFill style={{background: red ? 'radial-gradient(circle at 50% 40%, #8a1a2c 0%, #3a0a14 75%)' : 'radial-gradient(circle at 50% 38%, #18234a 0%, #0a0f22 70%)'}}>
      <div style={{position: 'absolute', left: CX - 330, top: 330, width: 660, height: 660, borderRadius: 330, background: red ? 'rgba(255,80,100,.18)' : 'rgba(80,130,255,.13)', filter: 'blur(80px)'}} />
      <div style={{position: 'absolute', left: CX, top: 262, transform: 'translateX(-50%)', fontFamily: INTER, fontWeight: 900, fontSize: 28, letterSpacing: 2,
        color: '#0b1020', background: '#7cc4ff', padding: '6px 18px', borderRadius: 10, whiteSpace: 'nowrap'}}>{p.series}</div>
      <div style={{transform: `scale(${1.04 - 0.04 * kick})`, width: '100%', height: '100%', position: 'absolute'}}>
        {sc && <SceneView key={k} sc={sc} next={next} />}
      </div>
      <Captions p={p} />
      {p.audio && <Audio src={staticFile(p.audio)} />}
    </AbsoluteFill>
  );
};
