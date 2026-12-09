// Rolka A (v4): mocny hook, czytelne dowody cenowe, szybsze tempo, pytanie na końcu.
import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig, Loop, Easing} from 'remotion';
import {YEL, RED, FONT, fontCss, pop, Photo, News, PriceTag} from './Reel';

type Word = [string, number, number];
type Scene = {t: string; f: number; [k: string]: any};
export type ReelAProps = {voice: string; words: Word[]; scenes: Scene[]; sfx: {s: string; f: number; v: number}[];
  durationInFrames: number; hookEnd: number; capStart: number};

// Bezpieczna strefa: po prawej (x > ~900) są ikony TikToka, więc ważne teksty trzymamy w lewo/środek.
const SAFE_L = 50, SAFE_R = 170;
const ease = Easing.bezier(0.2, 0.8, 0.2, 1);

// ---------- HOOK (0–2 s) ----------
const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const line = (txt: React.ReactNode, d: number, size: number, rot = 0) => (
    <div style={{fontFamily: FONT, fontSize: size, lineHeight: 1.02, color: '#fff', textTransform: 'uppercase',
      WebkitTextStroke: '12px #000', paintOrder: 'stroke fill', textShadow: '0 10px 0 rgba(0,0,0,.55)',
      transform: `scale(${interpolate(pop(f, fps, d, 9), [0, 1], [2.2, 1])}) rotate(${rot}deg)`,
      opacity: interpolate(f, [d, d + 3], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}}>{txt}</div>
  );
  const zoom = interpolate(f, [0, 70], [1.0, 1.18], {extrapolateRight: 'clamp', easing: ease});
  return (
    <AbsoluteFill>
      {/* produkt na dole, napis nad nim — tekst nie zasłania koca */}
      <div style={{position: 'absolute', top: 640, left: 40, width: 1000, height: 500, borderRadius: 36, overflow: 'hidden',
        border: '6px solid #fff', boxShadow: '0 30px 80px rgba(0,0,0,.6)'}}>
        <Img src={staticFile('real_koc.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover',
          transform: `scale(${zoom})`, transformOrigin: '55% 55%'}} />
        <div style={{position: 'absolute', right: 0, bottom: 0, fontFamily: 'InterXB', fontSize: 24, color: '#fff',
          background: 'rgba(0,0,0,.6)', padding: '6px 14px', borderTopLeftRadius: 14}}>fot. o2.pl</div>
      </div>
      <div style={{position: 'absolute', top: 150, left: SAFE_L, right: SAFE_R - 40, display: 'flex', flexDirection: 'column',
        alignItems: 'center', gap: 30, textAlign: 'center'}}>
        {line(<>Koc z Action <span style={{color: YEL}}>za 55 zł.</span></>, 0, 66)}
        {line('Na Vinted sprzedają go', 8, 60)}
        {line(<span style={{background: RED, padding: '0 22px', borderRadius: 18, WebkitTextStroke: '0px'}}>za 200 zł!</span>, 16, 136, -3)}
      </div>
    </AbsoluteFill>
  );
};

// ---------- DOWÓD: wycinek ogłoszenia, duży, z ramką na cenie i delikatnym zoomem ----------
const Proof: React.FC<{s: Scene; dur: number}> = ({s, dur}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const w = s.w ?? 860, h = s.h ?? 760;
  const enter = pop(f, fps, 0, 14);
  const x = interpolate(enter, [0, 1], [s.from === 'left' ? -700 : 700, 0]);
  // delikatny zoom: najpierw całe ogłoszenie, potem lekki najazd na cenę
  const z = interpolate(f, [12, Math.min(dur, 45)], [1, s.zs ?? 1.14], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  const b = s.hl as number[];
  const k = pop(f, fps, 10, 10);
  const glow = 0.6 + Math.sin((f - 10) / 4) * 0.4;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: s.top ?? 330, left: s.left ?? 60, width: w, height: h, borderRadius: 34,
        overflow: 'hidden', border: '6px solid #fff', boxShadow: '0 30px 80px rgba(0,0,0,.6)', background: '#16191c',
        transform: `translateX(${x}px) rotate(${interpolate(enter, [0, 1], [s.from === 'left' ? -6 : 6, 0])}deg)`}}>
        <div style={{position: 'absolute', inset: 0, transform: `scale(${z})`, transformOrigin: s.zo ?? '20% 85%'}}>
          <Img src={staticFile(s.src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: s.pos ?? '50% 100%'}} />
          {b && <div style={{position: 'absolute', left: `${b[0]}%`, top: `${b[1]}%`, width: `${b[2]}%`, height: `${b[3]}%`,
            border: `9px solid ${YEL}`, borderRadius: 20, opacity: Math.min(1, k), transform: `scale(${interpolate(k, [0, 1], [1.5, 1])})`,
            boxShadow: `0 0 ${34 * glow}px ${YEL}`}} />}
        </div>
        <div style={{position: 'absolute', right: 0, top: 0, fontFamily: 'InterXB', fontSize: 24, color: '#fff',
          background: 'rgba(0,0,0,.65)', padding: '6px 14px', borderBottomLeftRadius: 14}}>screen: Vinted / o2.pl</div>
      </div>
      {s.label && (
        <div style={{position: 'absolute', top: (s.top ?? 330) - 70, left: SAFE_L + 10, transform: `rotate(-2deg) scale(${pop(f, fps, 4)})`,
          transformOrigin: 'left center', background: YEL, color: '#111', fontFamily: FONT, fontSize: 56, padding: '8px 26px',
          borderRadius: 14, boxShadow: '0 8px 0 #111'}}>{s.label}</div>
      )}
      {s.big && (
        // najważniejsza liczba dużą czcionką, po lewej (poza ikonami TikToka), pod ogłoszeniem
        <div style={{position: 'absolute', top: (s.top ?? 330) + h - 60, left: SAFE_L + 20, fontFamily: FONT, fontSize: 120,
          color: '#fff', background: RED, padding: '0 26px', borderRadius: 22, boxShadow: '0 10px 0 rgba(0,0,0,.6)',
          transform: `rotate(-3deg) scale(${interpolate(pop(f, fps, 16, 8), [0, 1], [2, 1])})`, transformOrigin: 'left center',
          opacity: interpolate(f, [16, 19], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}}>{s.big}</div>
      )}
    </AbsoluteFill>
  );
};

// ---------- porównanie 55 → 200 (jedna plansza, odznaka po lewej) ----------
const Compare: React.FC<{s: Scene}> = ({s}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = pop(f, fps, 0), b = pop(f, fps, 10);
  const n = Math.round(interpolate(f, [10, 24], [55, 200], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  const strike = interpolate(f, [6, 11], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 360, left: SAFE_L, right: SAFE_R, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18}}>
        <div style={{fontFamily: FONT, fontSize: 44, color: '#fff', opacity: a}}>W ACTION</div>
        <PriceTag text="55 zł" color={YEL} scale={a * 0.75} rot={-4} strike={strike} />
        <div style={{fontFamily: FONT, fontSize: 44, color: '#fff', opacity: b, marginTop: 10}}>NA VINTED</div>
        <PriceTag text={`${n} zł`} color={RED} scale={b} rot={3} />
      </div>
      <div style={{position: 'absolute', top: 400, left: 60, width: 190, height: 190, borderRadius: 95, background: '#fff', color: RED,
        fontFamily: FONT, fontSize: 70, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 10px 0 rgba(0,0,0,.5)',
        transform: `rotate(${interpolate(pop(f, fps, 24), [0, 1], [-90, -10])}deg) scale(${pop(f, fps, 24)})`}}>≈x4</div>
    </AbsoluteFill>
  );
};

// ---------- zakończenie: konkretne pytanie ----------
const EndQ: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const words = 'Kupilibyście taki koc za 55 zł, żeby sprzedać go za 200 zł?'.split(' ');
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 330, left: SAFE_L, right: SAFE_R, background: '#111', borderRadius: 34,
        border: `6px solid ${YEL}`, padding: '34px 36px', transform: `scale(${pop(f, fps, 0, 12)})`, boxShadow: '0 30px 80px rgba(0,0,0,.6)'}}>
        <div style={{fontFamily: FONT, fontSize: 72, lineHeight: 1.08, color: '#fff'}}>
          {words.map((w, i) => {
            const k = pop(f, fps, 4 + i * 2, 12);
            const hot = /\d/.test(w);
            return <span key={i} style={{display: 'inline-block', marginRight: 18, color: hot ? YEL : '#fff',
              transform: `translateY(${interpolate(k, [0, 1], [40, 0])}px)`, opacity: Math.min(1, k)}}>{w}</span>;
          })}
        </div>
        <div style={{display: 'flex', gap: 20, marginTop: 26}}>
          {['💰 TAK', '🙅 NIE'].map((t, i) => (
            <div key={t} style={{fontFamily: FONT, fontSize: 54, color: '#111', background: i ? '#fff' : YEL, padding: '10px 30px',
              borderRadius: 18, transform: `scale(${pop(f, fps, 26 + i * 4)})`}}>{t}</div>
          ))}
        </div>
      </div>
      <div style={{position: 'absolute', top: 1000, left: SAFE_L, right: SAFE_R, textAlign: 'center', fontFamily: FONT, fontSize: 50,
        color: '#fff', transform: `scale(${pop(f, fps, 34)})`}}>NAPISZ W KOMENTARZU 👇</div>
    </AbsoluteFill>
  );
};

// ---------- napisy: różne animacje, większe liczby, bezpieczna strefa ----------
const chunk = (words: Word[]) => {
  const out: Word[][] = [];
  let cur: Word[] = [];
  for (const w of words) {
    cur.push(w);
    const len = cur.map((x) => x[0]).join(' ').length;
    if (cur.length >= 3 || /[.,?!]$/.test(w[0]) || len > 15) { out.push(cur); cur = []; }
  }
  if (cur.length) out.push(cur);
  return out;
};
const KEY = /^(\d+|vinted|allegro|czterokrotnie|action|wykupować|wszystkie|sprzedawały|sprytny)$/i;

const Captions: React.FC<{words: Word[]; from: number}> = ({words, from}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  const chunks = React.useMemo(() => chunk(words), [words]);
  if (f < from) return null;
  const idx = chunks.findIndex((c, i) => t >= c[0][1] - 0.05 && (i === chunks.length - 1 || t < chunks[i + 1][0][1] - 0.05));
  if (idx < 0) return null;
  const c = chunks[idx];
  const start = Math.max(from, Math.round((c[0][1] - 0.05) * fps));
  const k = pop(f, fps, start, 12);
  const mode = idx % 3; // 0: pop, 1: wjazd z dołu, 2: lekki obrót
  const tr = mode === 0 ? `scale(${interpolate(k, [0, 1], [0.6, 1])})`
    : mode === 1 ? `translateY(${interpolate(k, [0, 1], [70, 0])}px)`
    : `rotate(${interpolate(k, [0, 1], [-8, 0])}deg) scale(${interpolate(k, [0, 1], [0.85, 1])})`;
  return (
    <div style={{position: 'absolute', top: 1190, left: SAFE_L, right: SAFE_R, display: 'flex', flexWrap: 'wrap', alignItems: 'baseline',
      justifyContent: 'center', transform: tr, opacity: Math.min(1, k * 1.5)}}>
      {c.map((w, i) => {
        const clean = w[0].replace(/[,.?!]$/, '');
        const active = t >= w[1] && t < (c[i + 1]?.[1] ?? w[2] + 0.3);
        const num = /\d/.test(clean);
        const key = KEY.test(clean);
        const next = c[i + 1]?.[0]?.toLowerCase().startsWith('złot');
        return (
          <span key={i} style={{fontFamily: FONT, fontSize: num ? 140 : key ? 100 : 86, lineHeight: 1.1, textTransform: 'uppercase',
            color: num ? YEL : active ? YEL : '#fff', WebkitTextStroke: '14px #000', paintOrder: 'stroke fill',
            display: 'inline-block', margin: '0 14px', textShadow: '0 8px 0 rgba(0,0,0,.6)',
            transform: active && !num ? 'translateY(-6px)' : 'none'}}>{num && next ? clean : clean}</span>
        );
      })}
    </div>
  );
};

// mały nagłówek po hooku – przypomina, o co chodzi
const MiniHead: React.FC<{from: number; until: number}> = ({from, until}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (f < from || f >= until) return null;
  return (
    <div style={{position: 'absolute', top: 150, left: SAFE_L, right: SAFE_R - 60, display: 'flex', justifyContent: 'center'}}>
      <div style={{fontFamily: FONT, fontSize: 50, background: '#fff', color: '#111', padding: '6px 22px', borderRadius: 12,
        transform: `scale(${pop(f, fps, from)})`}}>KOC Z ACTION: 55 ZŁ ➜ <span style={{color: RED}}>200 ZŁ</span></div>
    </div>
  );
};

export const ReelA: React.FC<ReelAProps> = ({voice, words, scenes, sfx, durationInFrames, hookEnd, capStart}) => {
  const f = useCurrentFrame();
  const cuts = scenes.filter((s) => s.f > 0).map((s) => s.f);
  const flash = cuts.some((c) => f >= c && f < c + 2);
  const shake = cuts.some((c) => f >= c && f < c + 4) ? Math.sin(f * 9) * 8 : 0;
  const bgImg = [...scenes].reverse().find((s) => f >= s.f && s.src)?.src ?? 'real_koc.jpg';
  const endF = scenes.find((s) => s.t === 'end')?.f ?? durationInFrames;
  return (
    <AbsoluteFill style={{background: '#0c0c0f'}}>
      <style>{fontCss}</style>
      <Img src={staticFile(bgImg)} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover',
        filter: 'blur(40px) brightness(.32) saturate(1.3)', transform: 'scale(1.2)'}} />
      <div style={{position: 'absolute', inset: 0, transform: `translate(${shake}px, ${shake / 2}px)`}}>
        {scenes.map((s, i) => {
          const end = scenes[i + 1]?.f ?? durationInFrames;
          const C = ({hook: Hook, photo: Photo, proof: Proof, news: News, compare: Compare, end: EndQ} as any)[s.t];
          return (
            <Sequence key={i} from={s.f} durationInFrames={end - s.f} layout="none"><C s={s} dur={end - s.f} /></Sequence>
          );
        })}
      </div>
      <MiniHead from={hookEnd} until={endF} />
      <Captions words={words} from={capStart} />
      <div style={{position: 'absolute', top: 0, left: 0, height: 12, background: YEL, width: `${(f / durationInFrames) * 100}%`}} />
      {flash && <AbsoluteFill style={{background: 'rgba(255,255,255,.3)'}} />}
      <Audio src={staticFile(voice)} />
      <Loop durationInFrames={Math.round(32 * 30)}><Audio src={staticFile('bounce_vinted.mp3')} volume={0.09} /></Loop>
      {sfx.map((x, i) => (<Sequence key={i} from={x.f} layout="none"><Audio src={staticFile(x.s)} volume={x.v} /></Sequence>))}
    </AbsoluteFill>
  );
};
