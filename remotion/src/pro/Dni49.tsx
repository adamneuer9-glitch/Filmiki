import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, Grain, Vignette, asset, clamp, easeInOut, easeOut, vid} from './common';

/** REEL 2 – "49 dni". Pure motion design, cut to a 120 BPM track. 60 fps. */
export const DNI_FPS = 60;
const BEAT = 30; // frames (120 BPM @ 60 fps)
const B = (n: number) => Math.round(n * BEAT);
export const DNI_DURATION = B(48);
const GRAD = 'linear-gradient(120deg,#5ac8fa 0%,#7d7aff 48%,#ff6ad5 100%)';
const gradText: React.CSSProperties = {
  backgroundImage: GRAD,
  WebkitBackgroundClip: 'text',
  backgroundClip: 'text',
  color: 'transparent',
};

/** 0→1 pulse that decays after each beat. */
const usePulse = (decay = 14) => {
  const frame = useCurrentFrame();
  const since = frame % BEAT;
  return interpolate(since, [0, decay], [1, 0], clamp);
};

const Scene: React.FC<{from: number; to: number; children: React.ReactNode; exit?: 'up' | 'zoom' | 'fade'}> = ({from, to, children, exit = 'zoom'}) => {
  const frame = useCurrentFrame();
  if (frame < from - 1 || frame >= to + 10) return null;
  const inP = interpolate(frame, [from, from + 14], [0, 1], {...clamp, easing: easeOut});
  const outP = interpolate(frame, [to - 2, to + 10], [0, 1], {...clamp, easing: easeInOut});
  const scale = 0.9 + inP * 0.1 + (exit === 'zoom' ? outP * 0.5 : 0);
  const ty = exit === 'up' ? -outP * 500 : 0;
  return (
    <AbsoluteFill
      style={{
        opacity: inP * (1 - outP),
        transform: `translateY(${ty}px) scale(${scale})`,
        filter: `blur(${(1 - inP) * 16 + outP * 18}px)`,
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

const Words: React.FC<{text: string; at: number; step?: number; style?: React.CSSProperties; grad?: boolean}> = ({text, at, step = 5, style, grad}) => {
  const frame = useCurrentFrame();
  return (
    <div style={style}>
      {text.split(' ').map((w, i) => {
        const a = interpolate(frame, [at + i * step, at + i * step + 16], [0, 1], {...clamp, easing: easeOut});
        return (
          <span key={i} style={{...(grad ? gradText : {}), display: 'inline-block', marginRight: '0.26em', opacity: a, transform: `translateY(${(1 - a) * 40}px)`, filter: `blur(${(1 - a) * 10}px)`}}>
            {w}
          </span>
        );
      })}
    </div>
  );
};

const Background: React.FC = () => {
  const frame = useCurrentFrame();
  const pulse = usePulse(20);
  const t = frame / DNI_FPS;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: 0.2, filter: 'blur(18px) saturate(0.6) hue-rotate(200deg)', transform: 'scale(1.3)'}}>
        <OffthreadVideo src={vid('bokeh')} muted playbackRate={0.5} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
      <div
        style={{
          position: 'absolute',
          width: 1100,
          height: 1100,
          left: -300 + Math.sin(t * 0.5) * 120,
          top: 200 + Math.cos(t * 0.4) * 160,
          borderRadius: '50%',
          background: 'radial-gradient(circle, rgba(90,120,255,0.42), rgba(90,120,255,0) 65%)',
          filter: 'blur(40px)',
          opacity: 0.75 + pulse * 0.25,
        }}
      />
      <div
        style={{
          position: 'absolute',
          width: 1000,
          height: 1000,
          left: 350 + Math.cos(t * 0.45) * 140,
          top: 950 + Math.sin(t * 0.35) * 150,
          borderRadius: '50%',
          background: 'radial-gradient(circle, rgba(255,90,200,0.3), rgba(255,90,200,0) 65%)',
          filter: 'blur(40px)',
          opacity: 0.7 + pulse * 0.3,
        }}
      />
    </AbsoluteFill>
  );
};

/* ---------- S1: phone ---------- */
const Phone: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const enter = spring({frame, fps, config: {damping: 16, stiffness: 90}});
  const away = interpolate(frame, [B(4) - 6, B(4) + 16], [0, 1], {...clamp, easing: easeInOut});
  const gone = interpolate(frame, [B(8) - 10, B(8) + 6], [1, 0], clamp);
  const pulse = usePulse(12);
  if (gone <= 0) return null;
  const unlocks = Math.min(4, Math.floor(frame / BEAT) + 1);
  const rotY = interpolate(enter, [0, 1], [-42, 14]) + Math.sin(frame / 50) * 4 - away * 20;
  const rotX = interpolate(enter, [0, 1], [24, 8]) + Math.cos(frame / 60) * 2;
  const scale = interpolate(enter, [0, 1], [1.7, 1]) * (1 - away * 0.42) * (1 + (frame < B(4) ? pulse * 0.025 : 0));
  const ty = 250 - away * 420;
  return (
    <AbsoluteFill style={{perspective: 1800, alignItems: 'center', opacity: enter * (1 - away * 0.72) * gone, filter: `blur(${away * 14 + (1 - enter) * 12}px)`}}>
      <div
        style={{
          position: 'absolute',
          top: 560,
          width: 520,
          height: 1060,
          borderRadius: 86,
          transform: `translateY(${ty - 250}px) rotateY(${rotY}deg) rotateX(${rotX}deg) scale(${scale})`,
          background: 'linear-gradient(145deg,#3a3a40,#0c0c0e 40%,#1a1a1e)',
          boxShadow: `0 60px 140px rgba(0,0,0,0.8), 0 0 ${60 + pulse * 100}px rgba(110,130,255,${0.35 + pulse * 0.4}), inset 0 0 0 2px rgba(255,255,255,0.12)`,
          padding: 14,
        }}
      >
        <div
          style={{
            width: '100%',
            height: '100%',
            borderRadius: 72,
            overflow: 'hidden',
            position: 'relative',
            background: `radial-gradient(120% 80% at 30% 0%, #5a6bff 0%, #2a1a6e 40%, #06060c 100%)`,
            filter: `brightness(${0.85 + pulse * 0.55})`,
          }}
        >
          <div style={{position: 'absolute', top: 22, left: '50%', marginLeft: -70, width: 140, height: 38, borderRadius: 20, background: '#000'}} />
          <div style={{position: 'absolute', top: 130, width: '100%', textAlign: 'center', fontFamily: FONT, color: '#fff'}}>
            <div style={{fontSize: 28, fontWeight: 500, opacity: 0.8}}>sobota, 6 grudnia</div>
            <div style={{fontSize: 150, fontWeight: 300, letterSpacing: -5, lineHeight: 1.05}}>9:41</div>
          </div>
          {/* unlock badge */}
          <div style={{position: 'absolute', bottom: 190, width: '100%', display: 'flex', justifyContent: 'center'}}>
            <div
              style={{
                width: 210,
                height: 210,
                borderRadius: '50%',
                background: 'rgba(255,255,255,0.12)',
                border: '2px solid rgba(255,255,255,0.3)',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                fontFamily: FONT,
                fontWeight: 700,
                fontSize: 110,
                color: '#fff',
                transform: `scale(${1 + pulse * 0.18})`,
              }}
            >
              {unlocks}
            </div>
          </div>
          <div style={{position: 'absolute', bottom: 120, width: '100%', textAlign: 'center', fontFamily: FONT, fontSize: 26, color: 'rgba(255,255,255,0.7)', letterSpacing: 3}}>
            ODBLOKOWANO
          </div>
          {/* glass reflection */}
          <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(115deg, rgba(255,255,255,0.22) 0%, rgba(255,255,255,0) 32%)'}} />
          <div style={{position: 'absolute', bottom: 22, left: '50%', marginLeft: -90, width: 180, height: 8, borderRadius: 4, background: 'rgba(255,255,255,0.7)'}} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

/* ---------- S2: 96 ---------- */
const Count96: React.FC = () => {
  const frame = useCurrentFrame();
  const s = B(4);
  const n = Math.round(interpolate(frame, [s, s + 52], [0, 96], {...clamp, easing: easeOut}));
  const punch = interpolate(frame, [s, s + 6, s + 20], [1.5, 0.96, 1], {...clamp, easing: easeOut});
  const drift = interpolate(frame, [s, B(8)], [0, 1]);
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', fontFamily: FONT}}>
      <div style={{position: 'relative', transform: `scale(${punch * (1 + drift * 0.06)})`, marginTop: -40}}>
        {/* depth layers */}
        {[3, 2, 1].map((d) => (
          <div
            key={d}
            style={{
              position: 'absolute',
              inset: 0,
              fontSize: 560,
              fontWeight: 800,
              letterSpacing: -24,
              lineHeight: 1,
              color: 'transparent',
              WebkitTextStroke: `2px rgba(255,255,255,${0.16 / d})`,
              transform: `translate(${d * 14 * (0.4 + drift)}px, ${d * 14 * (0.4 + drift)}px)`,
              fontVariantNumeric: 'tabular-nums',
              textAlign: 'center',
            }}
          >
            {n}
          </div>
        ))}
        <div style={{fontSize: 560, fontWeight: 800, letterSpacing: -24, lineHeight: 1, fontVariantNumeric: 'tabular-nums', textAlign: 'center', minWidth: 700, ...gradText}}>{n}</div>
      </div>
      <Words text="razy dziennie." at={s + BEAT} style={{fontSize: 84, fontWeight: 700, color: '#fff', letterSpacing: -2, marginTop: 10}} />
      <Words text="Tyle razy sięgasz po telefon." at={s + BEAT * 2} step={4} style={{fontSize: 42, fontWeight: 400, color: 'rgba(255,255,255,0.7)', marginTop: 26}} />
    </AbsoluteFill>
  );
};

/* ---------- S3: every 10 minutes ---------- */
const Ring: React.FC = () => {
  const frame = useCurrentFrame();
  const s = B(8);
  const lit = interpolate(frame, [s + 6, s + 100], [0, 96], clamp);
  const rot = interpolate(frame, [s, B(12)], [-20, 12]);
  const R = 400;
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', fontFamily: FONT}}>
      <div style={{position: 'relative', width: 900, height: 900, marginTop: -60}}>
        <svg width={900} height={900} style={{position: 'absolute', transform: `rotate(${rot}deg)`}}>
          <defs>
            <linearGradient id="rg" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0" stopColor="#5ac8fa" />
              <stop offset="0.5" stopColor="#7d7aff" />
              <stop offset="1" stopColor="#ff6ad5" />
            </linearGradient>
          </defs>
          {Array.from({length: 96}).map((_, i) => {
            const a = (i / 96) * Math.PI * 2 - Math.PI / 2;
            const on = interpolate(lit, [i, i + 1.5], [0, 1], clamp);
            const major = i % 4 === 0;
            const r1 = R - (major ? 34 : 20) - on * 10;
            return (
              <line
                key={i}
                x1={450 + Math.cos(a) * r1}
                y1={450 + Math.sin(a) * r1}
                x2={450 + Math.cos(a) * R}
                y2={450 + Math.sin(a) * R}
                stroke={on > 0.5 ? 'url(#rg)' : 'rgba(255,255,255,0.16)'}
                strokeWidth={major ? 9 : 6}
                strokeLinecap="round"
                opacity={0.35 + on * 0.65}
              />
            );
          })}
        </svg>
        <div style={{position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', color: '#fff'}}>
          <Words text="co" at={s + 4} style={{fontSize: 70, fontWeight: 400, opacity: 0.75}} />
          <Words text="10 min" at={s + 10} style={{fontSize: 190, fontWeight: 800, letterSpacing: -8, lineHeight: 1.05}} />
          <Words text="przez cały dzień" at={s + BEAT + 6} style={{fontSize: 42, fontWeight: 400, opacity: 0.7, marginTop: 6}} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

/* ---------- S4: screen time card ---------- */
const BARS = [0.62, 0.78, 0.55, 0.9, 0.7, 1, 0.84];
const DAYS = ['Pn', 'Wt', 'Śr', 'Cz', 'Pt', 'So', 'Nd'];
const ScreenTime: React.FC = () => {
  const frame = useCurrentFrame();
  const s = B(12);
  const mins = Math.round(interpolate(frame, [s + 6, s + 70], [0, 195], {...clamp, easing: easeOut}));
  const tilt = interpolate(frame, [s, B(20)], [0, 1], {...clamp, easing: easeInOut});
  const shrink = interpolate(frame, [B(16) - 8, B(16) + 14], [0, 1], {...clamp, easing: easeInOut});
  const x365 = interpolate(frame, [B(16), B(16) + 8, B(16) + 22], [2.2, 0.94, 1], {...clamp, easing: easeOut});
  const x365o = interpolate(frame, [B(16), B(16) + 6], [0, 1], clamp);
  return (
    <AbsoluteFill style={{alignItems: 'center', fontFamily: FONT, perspective: 1600}}>
      <div
        style={{
          position: 'absolute',
          top: 470 - shrink * 190,
          width: 860,
          borderRadius: 64,
          padding: '56px 60px 50px',
          background: 'linear-gradient(160deg, rgba(255,255,255,0.16), rgba(255,255,255,0.05))',
          border: '2px solid rgba(255,255,255,0.2)',
          boxShadow: '0 50px 120px rgba(0,0,0,0.6), inset 0 1px 0 rgba(255,255,255,0.25)',
          transform: `rotateX(${14 - tilt * 8}deg) rotateY(${-16 + tilt * 22}deg) translateY(${Math.sin(frame / 40) * 10}px) scale(${1 - shrink * 0.18})`,
          color: '#fff',
        }}
      >
        <div style={{fontSize: 36, fontWeight: 500, opacity: 0.7}}>Czas przed ekranem · średnio dziennie</div>
        <div style={{fontSize: 150, fontWeight: 800, letterSpacing: -6, lineHeight: 1.1, marginTop: 8, fontVariantNumeric: 'tabular-nums'}}>
          {Math.floor(mins / 60)}
          <span style={{fontSize: 70, fontWeight: 600, opacity: 0.7, letterSpacing: 0}}> h </span>
          {String(mins % 60).padStart(2, '0')}
          <span style={{fontSize: 70, fontWeight: 600, opacity: 0.7, letterSpacing: 0}}> min</span>
        </div>
        <div style={{display: 'flex', alignItems: 'flex-end', gap: 26, height: 300, marginTop: 36}}>
          {BARS.map((h, i) => {
            const g = spring({frame: frame - (s + 14 + i * 7), fps: DNI_FPS, config: {damping: 13, stiffness: 120}});
            return (
              <div key={i} style={{flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'flex-end', height: '100%'}}>
                <div style={{width: '100%', height: `${Math.max(0, g) * h * 82}%`, borderRadius: 18, backgroundImage: i === 5 ? GRAD : 'linear-gradient(180deg, rgba(255,255,255,0.75), rgba(255,255,255,0.3))'}} />
                <div style={{fontSize: 28, opacity: 0.6, marginTop: 14}}>{DAYS[i]}</div>
              </div>
            );
          })}
        </div>
      </div>
      <div style={{position: 'absolute', top: 1240, textAlign: 'center', opacity: x365o, transform: `scale(${x365})`}}>
        <div style={{fontSize: 210, fontWeight: 800, letterSpacing: -8, lineHeight: 1, ...gradText}}>× 365</div>
        <div style={{fontSize: 54, fontWeight: 500, color: 'rgba(255,255,255,0.8)', marginTop: 4}}>dni w roku</div>
      </div>
    </AbsoluteFill>
  );
};

/* ---------- S5: the year as dots ---------- */
const YearGrid: React.FC = () => {
  const frame = useCurrentFrame();
  const s = B(20);
  const COLS = 20;
  const GAP = 44;
  const lit = interpolate(frame, [B(22), B(22) + 96], [0, 49], {...clamp, easing: easeInOut});
  const zoom = interpolate(frame, [s, B(28)], [1, 1.08]);
  return (
    <AbsoluteFill style={{alignItems: 'center', fontFamily: FONT}}>
      <Words text="Twój rok. 365 dni." at={s + 4} style={{position: 'absolute', top: 250, fontSize: 76, fontWeight: 700, color: '#fff', letterSpacing: -2}} />
      <div style={{position: 'absolute', top: 430, width: COLS * GAP, height: 19 * GAP, transform: `scale(${zoom})`}}>
        {Array.from({length: 365}).map((_, i) => {
          const col = i % COLS;
          const row = Math.floor(i / COLS);
          const appear = interpolate(frame, [s + 6 + (col + row) * 1.4, s + 18 + (col + row) * 1.4], [0, 1], clamp);
          const on = interpolate(lit, [i, i + 1], [0, 1], clamp);
          return (
            <div
              key={i}
              style={{
                position: 'absolute',
                left: col * GAP + 9,
                top: row * GAP + 9,
                width: 26,
                height: 26,
                borderRadius: '50%',
                opacity: appear,
                transform: `scale(${appear * (1 + on * 0.25)})`,
                background: on > 0.5 ? '#ff6ad5' : 'rgba(255,255,255,0.22)',
                backgroundImage: on > 0.5 ? GRAD : undefined,
                boxShadow: on > 0.5 ? '0 0 18px rgba(160,120,255,0.9)' : undefined,
              }}
            />
          );
        })}
      </div>
      <div style={{position: 'absolute', top: 1330, textAlign: 'center', color: '#fff', opacity: interpolate(frame, [B(22) - 4, B(22) + 8], [0, 1], clamp)}}>
        <div style={{fontSize: 150, fontWeight: 800, letterSpacing: -5, lineHeight: 1, fontVariantNumeric: 'tabular-nums'}}>
          <span style={gradText}>{Math.round(lit)}</span> {Math.round(lit) === 1 ? 'dzień' : 'dni'}
        </div>
        <div style={{fontSize: 48, fontWeight: 400, opacity: 0.75, marginTop: 12}}>z telefonem w ręku. Co roku.</div>
      </div>
    </AbsoluteFill>
  );
};

/* ---------- S6: 49 ---------- */
const Big49: React.FC = () => {
  const frame = useCurrentFrame();
  const s = B(28);
  const punch = interpolate(frame, [s, s + 7, s + 22], [1.7, 0.95, 1], {...clamp, easing: easeOut});
  const push = interpolate(frame, [s + 22, B(32) - 14, B(32) + 4], [1, 1.12, 9], {...clamp, easing: easeInOut});
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', fontFamily: FONT}}>
      <div style={{transform: `scale(${punch * push})`, textAlign: 'center', marginTop: -60}}>
        <div style={{fontSize: 720, fontWeight: 800, letterSpacing: -34, lineHeight: 0.92, ...gradText}}>49</div>
        <div style={{fontSize: 120, fontWeight: 700, color: '#fff', letterSpacing: -3}}>dni.</div>
      </div>
    </AbsoluteFill>
  );
};

/* ---------- S7: what would you do ---------- */
const ITEMS = ['Nowy język.', 'Forma życia.', 'Własny projekt.', '12 książek.'];
const WhatIf: React.FC = () => {
  const frame = useCurrentFrame();
  const s = B(32);
  return (
    <AbsoluteFill style={{alignItems: 'center', fontFamily: FONT}}>
      <Words text="Co byś zrobił z 49 dniami?" at={s + 4} step={4} style={{position: 'absolute', top: 520, fontSize: 60, fontWeight: 500, color: 'rgba(255,255,255,0.78)', textAlign: 'center', width: 900}} />
      {ITEMS.map((it, i) => {
        const a = s + i * B(2);
        const inP = interpolate(frame, [a, a + 12], [0, 1], {...clamp, easing: easeOut});
        const outP = i < ITEMS.length - 1 ? interpolate(frame, [a + B(2) - 8, a + B(2) + 2], [0, 1], {...clamp, easing: easeInOut}) : 0;
        if (frame < a || outP >= 1) return null;
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              top: 800,
              width: 1000,
              textAlign: 'center',
              fontSize: 122,
              whiteSpace: 'nowrap',
              fontWeight: 800,
              letterSpacing: -5,
              lineHeight: 1.05,
              opacity: inP * (1 - outP),
              transform: `translateY(${(1 - inP) * 120 - outP * 120}px) scale(${0.92 + inP * 0.08})`,
              filter: `blur(${(1 - inP) * 14 + outP * 14}px)`,
              ...(i % 2 === 1 ? gradText : {color: '#fff'}),
            }}
          >
            {it}
          </div>
        );
      })}
      <div style={{position: 'absolute', top: 1120, display: 'flex', gap: 18}}>
        {ITEMS.map((_, i) => {
          const on = frame >= s + i * B(2);
          return <div key={i} style={{width: on ? 70 : 18, height: 18, borderRadius: 9, background: on ? '#fff' : 'rgba(255,255,255,0.25)'}} />;
        })}
      </div>
    </AbsoluteFill>
  );
};

/* ---------- S8: end ---------- */
const End: React.FC = () => {
  const frame = useCurrentFrame();
  const s = B(40);
  const pill = interpolate(frame, [s + B(3), s + B(3) + 16], [0, 1], {...clamp, easing: easeOut});
  const bob = Math.sin(frame / 10) * 8;
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', fontFamily: FONT, color: '#fff', textAlign: 'center'}}>
      <div style={{marginTop: -120, width: 920}}>
        <Words text="Zacznij od jednego" at={s + 4} style={{fontSize: 104, fontWeight: 800, letterSpacing: -4, lineHeight: 1.08}} />
        <Words text="odblokowania mniej." at={s + 20} grad style={{fontSize: 104, fontWeight: 800, letterSpacing: -4, lineHeight: 1.08}} />
        <div
          style={{
            display: 'inline-block',
            marginTop: 70,
            padding: '26px 40px',
            borderRadius: 60,
            background: 'rgba(255,255,255,0.12)',
            border: '2px solid rgba(255,255,255,0.25)',
            fontSize: 37,
            whiteSpace: 'nowrap',
            fontWeight: 500,
            opacity: pill,
            transform: `translateY(${(1 - pill) * 30}px)`,
          }}
        >
          Sprawdź swój czas ekranowy i napisz wynik
        </div>
        <div style={{opacity: pill, marginTop: 30, transform: `translateY(${bob}px)`}}>
          <svg width={64} height={64} viewBox="0 0 24 24">
            <path d="M12 4v15M5 13l7 7 7-7" stroke="#fff" strokeWidth={2} fill="none" strokeLinecap="round" strokeLinejoin="round" />
          </svg>
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const Dni49: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const fade = interpolate(frame, [durationInFrames - 24, durationInFrames], [1, 0], clamp);
  const flash = interpolate(frame, [B(32) - 4, B(32), B(32) + 14], [0, 0.9, 0], clamp);
  const foot = interpolate(frame, [B(4) + 20, B(4) + 40, B(20) - 20, B(20)], [0, 1, 1, 0], clamp);
  const q = interpolate(frame, [B(4) - 8, B(4) + 2], [1, 0], clamp);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: fade}}>
        <Background />
        <Phone />
        {/* hook question */}
        <AbsoluteFill style={{alignItems: 'center', fontFamily: FONT, opacity: q}}>
          <Words text="Ile razy dziennie" at={3} step={5} style={{position: 'absolute', top: 210, fontSize: 84, fontWeight: 800, color: '#fff', letterSpacing: -3}} />
          <Words text="odblokowujesz telefon?" at={18} step={5} grad style={{position: 'absolute', top: 312, fontSize: 84, fontWeight: 800, letterSpacing: -3}} />
        </AbsoluteFill>
        <Scene from={B(4)} to={B(8) - 8} exit="up">
          <Count96 />
        </Scene>
        <Scene from={B(8)} to={B(12) - 8}>
          <Ring />
        </Scene>
        <Scene from={B(12)} to={B(20) - 8} exit="up">
          <ScreenTime />
        </Scene>
        <Scene from={B(20)} to={B(28) - 8}>
          <YearGrid />
        </Scene>
        <Scene from={B(28)} to={B(32) - 2} exit="fade">
          <Big49 />
        </Scene>
        <Scene from={B(32)} to={B(40) - 8} exit="up">
          <WhatIf />
        </Scene>
        <Scene from={B(40)} to={durationInFrames + 20}>
          <End />
        </Scene>
        <div style={{position: 'absolute', top: 150, width: '100%', textAlign: 'center', fontFamily: FONT, fontSize: 28, color: 'rgba(255,255,255,0.45)', opacity: foot}}>
          Średnie wg badań: Asurion (2019), RescueTime (2019)
        </div>
        <AbsoluteFill style={{background: '#fff', opacity: flash}} />
        <Vignette strength={0.55} />
        <Grain opacity={0.06} />
      </AbsoluteFill>
      <Audio src={asset('AUDIO/music_tech.mp3')} volume={(fr) => interpolate(fr, [durationInFrames - 40, durationInFrames], [0.95, 0], clamp)} />
      {[B(4), B(28)].map((t) => (
        <Sequence key={t} from={t - 2}>
          <Audio src={asset('AUDIO/sfx_subhit.wav')} volume={0.9} />
        </Sequence>
      ))}
      {[B(8), B(12), B(20), B(32), B(40)].map((t) => (
        <Sequence key={t} from={t - 16}>
          <Audio src={asset('AUDIO/sfx_whoosh.wav')} volume={0.3} />
        </Sequence>
      ))}
      <Sequence from={B(28) - 60}>
        <Audio src={asset('AUDIO/sfx_riser.wav')} volume={0.35} />
      </Sequence>
    </AbsoluteFill>
  );
};
