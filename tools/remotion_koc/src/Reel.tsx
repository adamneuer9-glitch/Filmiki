import React from 'react';
import {
  AbsoluteFill, Audio, Img, Sequence, interpolate, spring, staticFile,
  useCurrentFrame, useVideoConfig, Loop,
} from 'remotion';

export const YEL = '#FFE600';
export const RED = '#FF3B3B';
export const GREEN = '#22C55E';
export const FONT = 'InterBlack, "Noto Color Emoji", sans-serif';

export const fontCss = `
@font-face{font-family:InterBlack;src:url(${staticFile('Inter-Black.otf')})}
@font-face{font-family:InterXB;src:url(${staticFile('Inter-ExtraBold.otf')})}
`;

type Word = [string, number, number];
type Scene = {t: string; f: number; [k: string]: any};
export type ReelProps = {
  voice: string; words: Word[]; scenes: Scene[];
  sfx: {s: string; f: number; v: number}[]; head: string[]; durationInFrames: number;
};

// stage = obszar na wizualizacje (między nagłówkiem a napisami)
export const STAGE = {top: 400, height: 700, left: 40, width: 1000};

export const pop = (frame: number, fps: number, delay = 0, damping = 11) =>
  spring({frame: frame - delay, fps, config: {damping, stiffness: 180, mass: 0.6}});

// ---------- sceny ----------
export const Photo: React.FC<{s: Scene; dur: number}> = ({s, dur}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const w = s.w ?? 1000, h = s.h ?? 700;
  const zs = s.zs ?? 1.12;
  // fast = szybki "punch-in" na detal (np. cenę), inaczej powolny Ken Burns
  const zoom = s.fast
    ? interpolate(f, [10, 22], [1, zs], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: (x) => 1 - Math.pow(1 - x, 3)})
    : interpolate(f, [0, dur], [1.0, zs], {extrapolateRight: 'clamp'});
  const punch = interpolate(pop(f, fps), [0, 1], [1.12, 1]);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: STAGE.top + (700 - h) / 2, left: (1080 - w) / 2, width: w, height: h,
        borderRadius: 36, overflow: 'hidden', background: '#000',
        transform: `scale(${punch})`, boxShadow: '0 30px 80px rgba(0,0,0,.6)', border: '6px solid #fff'}}>
        <div style={{position: 'absolute', inset: 0, transform: `scale(${zoom})`, transformOrigin: s.zo ?? '50% 50%'}}>
          <Img src={staticFile(s.src)} style={{width: '100%', height: '100%', objectFit: s.fit ?? 'cover'}} />
          {(s.hl ?? []).map((b: number[], i: number) => {
            // podświetlenie fragmentu zrzutu: [x%, y%, w%, h%, opóźnienie w klatkach]
            const k = pop(f, fps, b[4] ?? 8, 10);
            const glow = 0.6 + Math.sin((f - (b[4] ?? 8)) / 4) * 0.4;
            return (
              <div key={i} style={{position: 'absolute', left: `${b[0]}%`, top: `${b[1]}%`, width: `${b[2]}%`, height: `${b[3]}%`,
                border: `8px solid ${YEL}`, borderRadius: 18, opacity: Math.min(1, k),
                transform: `scale(${interpolate(k, [0, 1], [1.6, 1])})`,
                boxShadow: `0 0 ${30 * glow}px ${YEL}, inset 0 0 0 4px rgba(0,0,0,.35)`}} />
            );
          })}
          {s.sticker && (
            <div style={{position: 'absolute', left: s.sx ?? 30, top: s.sy ?? 470, padding: '14px 28px', background: YEL,
              color: '#111', fontFamily: FONT, fontSize: 58, transform: `rotate(-6deg) scale(${pop(f, fps, 6)})`,
              borderRadius: 12, boxShadow: '0 8px 0 #111', whiteSpace: 'nowrap'}}>{s.sticker}</div>
          )}
        </div>
        {s.credit && <div style={{position: 'absolute', right: 0, bottom: 0, fontFamily: 'InterXB', fontSize: 24,
          color: '#fff', background: 'rgba(0,0,0,.6)', padding: '6px 14px', borderTopLeftRadius: 14}}>{s.credit}</div>}
      </div>
      {s.tag && (
        <div style={{position: 'absolute', top: STAGE.top - 40, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
          <div style={{background: RED, color: '#fff', fontFamily: FONT, fontSize: 54, padding: '10px 30px',
            borderRadius: 14, transform: `rotate(-3deg) scale(${pop(f, fps, 4)})`}}>{s.tag}</div>
        </div>
      )}
    </AbsoluteFill>
  );
};

const SITE_COLORS: Record<string, string> = {'o2.pl': '#1C4FD8', 'biznesinfo.pl': '#E11D48', 'boop.pl': '#7C3AED', 'moj.powiat.pl': '#059669'};

// kaskada prawdziwych nagłówków z artykułów
export const News: React.FC<{s: Scene}> = ({s}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const cards: {site: string; date?: string; title: string; mark?: string}[] = s.cards;
  const step = s.step ?? 14;
  return (
    <AbsoluteFill>
      {cards.map((c, i) => {
        const k = pop(f, fps, i * step, 13);
        const y = interpolate(k, [0, 1], [900, 0]);
        const rot = [-1.5, 1.2, -1, 1.4][i % 4];
        const top = STAGE.top - 45 + i * 186;
        const parts = c.mark ? c.title.split(c.mark) : [c.title];
        return (
          <div key={i} style={{position: 'absolute', left: 50, right: 50, top, transform: `translateY(${y}px) rotate(${rot}deg)`,
            background: '#fff', borderRadius: 24, padding: '16px 26px 20px', boxShadow: '0 24px 60px rgba(0,0,0,.55)'}}>
            <div style={{display: 'flex', alignItems: 'center', gap: 14, marginBottom: 10}}>
              <div style={{background: SITE_COLORS[c.site] ?? '#111', color: '#fff', fontFamily: FONT, fontSize: 28,
                padding: '4px 14px', borderRadius: 8}}>{c.site}</div>
              {c.date && <div style={{fontFamily: 'InterXB', fontSize: 26, color: '#666'}}>{c.date}</div>}
            </div>
            <div style={{fontFamily: FONT, fontSize: 37, lineHeight: 1.12, color: '#111', letterSpacing: -0.5}}>
              {parts.length > 1
                ? <>{parts[0]}<span style={{background: YEL, padding: '0 6px'}}>{c.mark}</span>{parts[1]}</>
                : c.title}
            </div>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

export const PriceTag: React.FC<{text: string; color: string; scale: number; rot: number; strike?: number}> =
  ({text, color, scale, rot, strike = 0}) => (
  <div style={{position: 'relative', background: color, color: '#111', fontFamily: FONT, fontSize: 170,
    padding: '10px 50px', borderRadius: 30, transform: `rotate(${rot}deg) scale(${scale})`,
    boxShadow: '0 14px 0 rgba(0,0,0,.55)', letterSpacing: -4, whiteSpace: 'nowrap'}}>
    {text}
    {strike > 0 && <div style={{position: 'absolute', left: 20, top: '50%', height: 18, background: RED,
      width: `${strike * 92}%`, transform: 'rotate(-10deg)', borderRadius: 9}} />}
  </div>
);

export const Price: React.FC<{s: Scene}> = ({s}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = pop(f, fps, 0);
  if (!s.b) {
    return (
      <AbsoluteFill style={{alignItems: 'center'}}>
        <div style={{position: 'absolute', top: STAGE.top + 120, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 40}}>
          <PriceTag text={`${s.a} zł`} color={s.a >= 100 ? RED : YEL} scale={a} rot={-4} />
          <Label text={s.label} f={f} fps={fps} d={6} />
        </div>
      </AbsoluteFill>
    );
  }
  const b = pop(f, fps, 14);
  const n = Math.round(interpolate(f, [14, 30], [s.a, s.b], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  const strike = interpolate(f, [10, 16], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{alignItems: 'center'}}>
      <div style={{position: 'absolute', top: STAGE.top - 10, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10}}>
        <PriceTag text={`${s.a} zł`} color={YEL} scale={a * 0.7} rot={-5} strike={strike} />
        <div style={{fontSize: 110, transform: `scale(${b})`, fontFamily: FONT, color: '#fff'}}>⬇️</div>
        <PriceTag text={`${n} zł`} color={RED} scale={b} rot={3} />
        <Label text={s.label} f={f} fps={fps} d={22} />
      </div>
      {s.x4 && (
        <div style={{position: 'absolute', top: STAGE.top + 230, right: 70, width: 210, height: 210, borderRadius: 105,
          background: '#fff', color: RED, fontFamily: FONT, fontSize: typeof s.x4 === 'string' && s.x4.length > 2 ? 76 : 110, display: 'flex', alignItems: 'center',
          justifyContent: 'center', transform: `rotate(${interpolate(pop(f, fps, 30), [0, 1], [-90, 12])}deg) scale(${pop(f, fps, 30)})`,
          boxShadow: '0 10px 0 rgba(0,0,0,.5)'}}>{typeof s.x4 === 'string' ? s.x4 : 'x4'}</div>
      )}
    </AbsoluteFill>
  );
};

const Label: React.FC<{text?: string; f: number; fps: number; d: number}> = ({text, f, fps, d}) =>
  text ? <div style={{fontFamily: FONT, fontSize: 58, color: '#fff', background: '#111', padding: '8px 26px',
    borderRadius: 12, transform: `scale(${pop(f, fps, d)})`, border: '4px solid #fff'}}>{text}</div> : null;

const Emoji: React.FC<{s: Scene}> = ({s}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const wob = Math.sin(f / 4) * 5;
  return (
    <AbsoluteFill style={{alignItems: 'center'}}>
      <div style={{position: 'absolute', top: STAGE.top + 40, display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
        <div style={{fontSize: 300, transform: `scale(${pop(f, fps, 0, 8)}) rotate(${wob}deg)`, fontFamily: FONT}}>{s.e}</div>
        <div style={{fontFamily: FONT, fontSize: 110, color: YEL, WebkitTextStroke: '6px #111', paintOrder: 'stroke',
          transform: `scale(${pop(f, fps, 5)})`, textAlign: 'center', lineHeight: 1}}>{s.txt}</div>
      </div>
    </AbsoluteFill>
  );
};

const Listing: React.FC<{s: Scene}> = ({s}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const y = interpolate(pop(f, fps, 0, 14), [0, 1], [500, 0]);
  return (
    <AbsoluteFill style={{alignItems: 'center'}}>
      <div style={{position: 'absolute', top: STAGE.top - 30, width: 760, background: '#fff', borderRadius: 34,
        overflow: 'hidden', transform: `translateY(${y}px) rotate(-2deg)`, boxShadow: '0 30px 80px rgba(0,0,0,.6)'}}>
        <div style={{height: 420, overflow: 'hidden', position: 'relative'}}>
          <Img src={staticFile('real_koc.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover',
            transform: 'scale(2.1)', transformOrigin: '72% 18%'}} />
        </div>
        <div style={{padding: '22px 34px 30px', fontFamily: 'InterXB', color: '#111'}}>
          <div style={{fontSize: 40, color: '#555'}}>Koc teddy 150×200 · nowy</div>
          <div style={{fontFamily: FONT, fontSize: 100, letterSpacing: -2}}>{s.price}</div>
          <div style={{display: 'flex', gap: 14, marginTop: 6}}>
            {['Vinted', 'Allegro'].map((p) => (
              <div key={p} style={{fontSize: 34, padding: '6px 18px', borderRadius: 30, background: '#eee'}}>{p}</div>
            ))}
          </div>
        </div>
        {s.stamp && (
          <div style={{position: 'absolute', top: 150, left: 80, fontFamily: FONT, fontSize: 104, color: RED,
            border: `10px solid ${RED}`, padding: '0 26px', borderRadius: 16, background: 'rgba(255,255,255,.88)',
            transform: `rotate(-14deg) scale(${interpolate(pop(f, fps, 8, 9), [0, 1], [3, 1])})`,
            opacity: interpolate(f, [8, 11], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}}>SPRZEDANE</div>
        )}
      </div>
      <div style={{position: 'absolute', top: STAGE.top + 650, fontFamily: 'InterXB', fontSize: 24, color: 'rgba(255,255,255,.6)'}}>poglądowe ogłoszenie</div>
    </AbsoluteFill>
  );
};

const Half: React.FC<{color: string; text: string; s: number; side: 'top' | 'bottom'}> = ({color, text, s, side}) => (
  <div style={{position: 'absolute', left: 40, right: 40, [side]: 0, height: 320, background: color, borderRadius: 34,
    display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT, fontSize: 92, color: '#fff',
    transform: `scale(${s})`, textShadow: '0 6px 0 rgba(0,0,0,.25)'}}>{text}</div>
);

const Poll: React.FC<{s: Scene}> = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const pulse = 1 + Math.sin(f / 5) * 0.04;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: STAGE.top - 30, left: 0, right: 0, height: 700}}>
        <Half color={GREEN} text="💰 SPRYTNE" s={pop(f, fps, 0)} side="top" />
        <Half color={RED} text="😤 NIE FAIR" s={pop(f, fps, 6)} side="bottom" />
        <div style={{position: 'absolute', top: 280, left: 410, width: 180, height: 140, borderRadius: 30, background: '#111',
          border: '6px solid #fff', color: YEL, fontFamily: FONT, fontSize: 80, display: 'flex', alignItems: 'center',
          justifyContent: 'center', transform: `scale(${pop(f, fps, 12) * pulse})`}}>VS</div>
      </div>
      <div style={{position: 'absolute', top: STAGE.top + 700, left: 0, right: 0, textAlign: 'center', fontFamily: FONT,
        fontSize: 56, color: '#fff', transform: `scale(${pop(f, fps, 20)})`}}>NAPISZ W KOMENTARZU 👇</div>
    </AbsoluteFill>
  );
};

const Versus: React.FC<{s: Scene}> = ({s}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: STAGE.top - 30, left: 0, right: 0, height: 700}}>
        <Half color="#3B82F6" text={s.l} s={pop(f, fps, 0)} side="top" />
        <Half color={GREEN} text={s.r} s={pop(f, fps, 40)} side="bottom" />
        <div style={{position: 'absolute', top: 290, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, fontSize: 90,
          color: YEL, WebkitTextStroke: '6px #111', paintOrder: 'stroke', transform: `scale(${pop(f, fps, 20)})`}}>CZY</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- napisy ----------
const chunk = (words: Word[]) => {
  const out: Word[][] = [];
  let cur: Word[] = [];
  for (const w of words) {
    cur.push(w);
    const len = cur.map((x) => x[0]).join(' ').length;
    if (cur.length >= 3 || /[.,?!]$/.test(w[0]) || len > 16) { out.push(cur); cur = []; }
  }
  if (cur.length) out.push(cur);
  return out;
};

const Captions: React.FC<{words: Word[]}> = ({words}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  const chunks = React.useMemo(() => chunk(words), [words]);
  let idx = chunks.findIndex((c, i) => t >= c[0][1] - 0.05 && (i === chunks.length - 1 || t < chunks[i + 1][0][1] - 0.05));
  if (idx < 0) return null;
  const c = chunks[idx];
  const start = Math.round((c[0][1] - 0.05) * fps);
  const s = pop(f, fps, start, 12);
  return (
    <div style={{position: 'absolute', top: 1180, left: 60, right: 60, display: 'flex', flexWrap: 'wrap',
      justifyContent: 'center', transform: `scale(${interpolate(s, [0, 1], [0.7, 1])})`}}>
      {c.map((w, i) => {
        const active = t >= w[1] && t < (c[i + 1]?.[1] ?? w[2] + 0.3);
        const num = /\d/.test(w[0]);
        return (
          <span key={i} style={{fontFamily: FONT, fontSize: 96, lineHeight: 1.12, textTransform: 'uppercase',
            color: active ? YEL : num ? GREEN : '#fff', WebkitTextStroke: '14px #000', paintOrder: 'stroke fill',
            transform: active ? 'translateY(-6px)' : 'none', display: 'inline-block', margin: '0 18px',
            textShadow: '0 8px 0 rgba(0,0,0,.6)'}}>{w[0].replace(/[,.]$/, '')}</span>
        );
      })}
    </div>
  );
};

// ---------- tło, nagłówek, pasek ----------
const Head: React.FC<{head: string[]}> = ({head}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const big = interpolate(f, [0, 45, 60], [1.15, 1.15, 1], {extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', top: 150, left: 0, right: 0, display: 'flex', flexDirection: 'column',
      alignItems: 'center', gap: 8, transform: `scale(${pop(f, fps) * big})`}}>
      {head.map((h, i) => (
        <div key={i} style={{fontFamily: FONT, fontSize: 64, padding: '6px 24px', borderRadius: 12,
          background: i === 0 ? '#fff' : YEL, color: '#111'}}>{h}</div>
      ))}
    </div>
  );
};

export const Reel: React.FC<ReelProps> = ({voice, words, scenes, sfx, head, durationInFrames}) => {
  const f = useCurrentFrame();
  const flash = scenes.some((s) => s.f > 0 && f >= s.f && f < s.f + 3);
  const cur = [...scenes].reverse().find((s) => f >= s.f) ?? scenes[0];
  const bgImg = [...scenes].reverse().find((s) => f >= s.f && s.src)?.src ?? 'real_koc.jpg';
  const shake = scenes.some((s) => s.f > 0 && f >= s.f && f < s.f + 5) ? Math.sin(f * 9) * 10 : 0;
  return (
    <AbsoluteFill style={{background: '#0c0c0f'}}>
      <style>{fontCss}</style>
      <Img src={staticFile(bgImg)} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover',
        filter: 'blur(40px) brightness(.35) saturate(1.3)', transform: 'scale(1.2)'}} />
      <div style={{position: 'absolute', inset: 0, transform: `translate(${shake}px, ${shake / 2}px)`}}>
        {scenes.map((s, i) => {
          const end = scenes[i + 1]?.f ?? durationInFrames;
          const C = {photo: Photo, price: Price, emoji: Emoji, listing: Listing, poll: Poll, versus: Versus, news: News}[s.t] as any;
          return (
            <Sequence key={i} from={s.f} durationInFrames={end - s.f} layout="none">
              <C s={s} dur={end - s.f} />
            </Sequence>
          );
        })}
      </div>
      <Head head={head} />
      <Captions words={words} />
      <div style={{position: 'absolute', top: 0, left: 0, height: 12, background: YEL,
        width: `${(f / durationInFrames) * 100}%`}} />
      {flash && <AbsoluteFill style={{background: 'rgba(255,255,255,.35)'}} />}
      <Audio src={staticFile(voice)} />
      <Loop durationInFrames={Math.round(32 * 30)}>
        <Audio src={staticFile('bounce_vinted.mp3')} volume={0.09} />
      </Loop>
      {sfx.map((x, i) => (
        <Sequence key={i} from={x.f} layout="none"><Audio src={staticFile(x.s)} volume={x.v} /></Sequence>
      ))}
      {cur.t === '__never' && null}
    </AbsoluteFill>
  );
};
