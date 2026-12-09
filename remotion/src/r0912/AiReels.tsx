import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import '@fontsource/anton/400.css';
import '@fontsource/inter/700.css';
import '@fontsource/inter/800.css';
import '@fontsource/inter/900.css';
import WORDS from '../r0912_words.json';

/**
 * 3 rolki @vint3dziaarzz z nagrań głosowych (9.12): AI-ogłoszenia (koc), ban w trakcie
 * sprzedaży (Apple Watch), AI-ogłoszenia ogólnie. Styl wiralowy: jeden stały nagłówek
 * u góry, napisy słowo po słowie, zmiana ujęcia co 2–4 s, dźwięk przy każdym cięciu.
 * Strefa bezpieczna TikToka: y 250–1450, x 110–860 (powyżej y 790 do 970).
 */

export const R0912_FPS = 30;
const FPS = R0912_FPS;
const YEL = '#FFD23F';
const RED = '#FF3B30';
const GRN = '#2BD576';
const TEAL = '#09B1BA';
const ANTON = 'Anton, Impact, sans-serif';
const INTER = 'Inter, system-ui, sans-serif';
const EMOJI = '"Noto Color Emoji", sans-serif';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

type W = {w: string; s: number; e: number};
const W_ALL = WORDS as unknown as Record<string, W[]>;

// ---------- helpers ----------
const usePop = (delay = 0, from = 0.6) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = spring({frame: f - delay, fps, config: {damping: 12, stiffness: 260, mass: 0.6}});
  return {transform: `scale(${interpolate(p, [0, 1], [from, 1])})`, opacity: f < delay ? 0 : Math.min(1, p * 1.5)};
};

const Pop: React.FC<{d?: number; from?: number; style?: React.CSSProperties; children: React.ReactNode}> = ({
  d = 0,
  from = 0.6,
  style,
  children,
}) => <div style={{...usePop(d, from), ...style}}>{children}</div>;

const sec = (s: number) => Math.round(s * FPS);

// ---------- background ----------
const Bg: React.FC<{tint: string}> = ({tint}) => {
  const f = useCurrentFrame();
  const x = 50 + Math.sin(f / 50) * 12;
  const y = 40 + Math.cos(f / 65) * 8;
  return (
    <AbsoluteFill style={{background: '#0b0d12'}}>
      <AbsoluteFill
        style={{background: `radial-gradient(circle at ${x}% ${y}%, ${tint}55 0%, transparent 55%)`}}
      />
      <AbsoluteFill
        style={{
          backgroundImage:
            'linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.035) 1px, transparent 1px)',
          backgroundSize: '60px 60px',
          backgroundPosition: `0 ${(f * 0.6) % 60}px`,
        }}
      />
    </AbsoluteFill>
  );
};

// ---------- headline (stały) ----------
const Headline: React.FC<{text: string; emoji: string}> = ({text, emoji}) => (
  <div style={{position: 'absolute', top: 250, left: 110, width: 860, display: 'flex', justifyContent: 'center'}}>
    <div
      style={{
        background: '#fff',
        color: '#0b0d12',
        fontFamily: INTER,
        fontWeight: 900,
        fontSize: 46,
        padding: '14px 26px',
        borderRadius: 18,
        textAlign: 'center',
        lineHeight: 1.15,
        boxShadow: '0 10px 0 rgba(0,0,0,.35)',
      }}
    >
      {text} <span style={{fontFamily: EMOJI}}>{emoji}</span>
    </div>
  </div>
);

// ---------- captions ----------
const chunk = (ws: W[]) => {
  const out: W[][] = [];
  let cur: W[] = [];
  for (const w of ws) {
    cur.push(w);
    const len = cur.map((x) => x.w).join(' ').length;
    if (/[.,?!]$/.test(w.w) || cur.length >= 3 || len > 16) {
      out.push(cur);
      cur = [];
    }
  }
  if (cur.length) out.push(cur);
  return out;
};

const Captions: React.FC<{id: string; hot: string[]}> = ({id, hot}) => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const ws = W_ALL[id];
  const chunks = chunk(ws);
  let ci = chunks.findIndex((c, i) => t >= c[0].s - 0.05 && (i === chunks.length - 1 || t < chunks[i + 1][0].s - 0.05));
  if (ci < 0) ci = 0;
  const c = chunks[ci];
  const st = sec(c[0].s - 0.05);
  const p = spring({frame: f - st, fps: FPS, config: {damping: 14, stiffness: 320, mass: 0.5}});
  return (
    <div
      style={{
        position: 'absolute',
        top: 1210,
        left: 110,
        width: 750,
        minHeight: 230,
        display: 'flex',
        flexWrap: 'wrap',
        justifyContent: 'center',
        alignContent: 'center',
        gap: '0 30px',
        transform: `scale(${interpolate(p, [0, 1], [0.82, 1])})`,
      }}
    >
      {c.map((w, i) => {
        const clean = w.w.replace(/[.,?!]/g, '').toLowerCase();
        const active = t >= w.s - 0.03;
        const isHot = hot.some((h) => clean.includes(h));
        const now = t >= w.s - 0.03 && t < w.e + 0.05;
        return (
          <span
            key={i}
            style={{
              fontFamily: ANTON,
              fontSize: 96,
              lineHeight: 1.12,
              textTransform: 'uppercase',
              color: isHot ? YEL : '#fff',
              opacity: active ? 1 : 0.35,
              transform: now ? 'scale(1.08)' : 'scale(1)',
              display: 'inline-block',
              WebkitTextStroke: '3px #000',
              paintOrder: 'stroke fill',
              textShadow: '0 6px 0 rgba(0,0,0,.75), 0 0 24px rgba(0,0,0,.6)',
            }}
          >
            {w.w.replace(/[.,]$/g, '')}
          </span>
        );
      })}
    </div>
  );
};

// ---------- building blocks ----------
const Card: React.FC<{style?: React.CSSProperties; children: React.ReactNode}> = ({style, children}) => (
  <div
    style={{
      background: '#fff',
      borderRadius: 28,
      boxShadow: '0 24px 60px rgba(0,0,0,.55)',
      overflow: 'hidden',
      ...style,
    }}
  >
    {children}
  </div>
);

const GRADS = [
  ['#f6d5b8', '#d99b77'],
  ['#c9d8f0', '#7f9fd6'],
  ['#e8d0f0', '#b48ad0'],
  ['#d6f0d8', '#7cc489'],
  ['#f3e7b9', '#d8b74f'],
  ['#f5c7c7', '#d97a7a'],
];

/** Złożony koc w kratę (CSS) – zamiast emoji, którego nie ma. */
const Blanket: React.FC<{h: number}> = ({h}) => {
  const w = h * 0.78;
  const lh = h * 0.16;
  const pat =
    'repeating-linear-gradient(0deg, rgba(120,40,40,.35) 0 10px, transparent 10px 34px), repeating-linear-gradient(90deg, rgba(120,40,40,.35) 0 10px, transparent 10px 34px), linear-gradient(#f4efe6, #e3d6c3)';
  return (
    <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', filter: 'drop-shadow(0 22px 22px rgba(0,0,0,.3))'}}>
      {[0, 1, 2].map((i) => (
        <div
          key={i}
          style={{
            width: w - i * 10,
            height: lh,
            marginTop: i ? -lh * 0.18 : 0,
            borderRadius: lh * 0.45,
            background: pat,
            boxShadow: 'inset 0 -10px 18px rgba(0,0,0,.18), inset 0 8px 14px rgba(255,255,255,.6)',
            transform: `rotate(${i === 1 ? 1.5 : -1}deg)`,
          }}
        />
      ))}
    </div>
  );
};

/** "Zbyt idealne" zdjęcie produktu: gradient + emoji + połysk przesuwający się po zdjęciu. */
const ProductPhoto: React.FC<{emoji: string; g?: number; h: number; shine?: boolean}> = ({emoji, g = 0, h, shine = true}) => {
  const f = useCurrentFrame();
  const sx = ((f * 9) % 900) - 300;
  const [a, b] = GRADS[g % GRADS.length];
  return (
    <div
      style={{
        height: h,
        position: 'relative',
        background: `linear-gradient(160deg, ${a}, ${b})`,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        overflow: 'hidden',
      }}
    >
      {emoji === 'KOC' ? (
        <Blanket h={h} />
      ) : (
        <div style={{fontFamily: EMOJI, fontSize: h * 0.55, filter: 'drop-shadow(0 18px 20px rgba(0,0,0,.25)) saturate(1.3)'}}>
          {emoji}
        </div>
      )}
      {shine && (
        <div
          style={{
            position: 'absolute',
            top: 0,
            bottom: 0,
            left: sx,
            width: 140,
            background: 'linear-gradient(90deg, transparent, rgba(255,255,255,.55), transparent)',
            transform: 'skewX(-20deg)',
          }}
        />
      )}
    </div>
  );
};

const AiFlag: React.FC<{d: number; size?: number}> = ({d, size = 40}) => (
  <Pop d={d} from={2.2} style={{position: 'absolute', top: 14, right: 14}}>
    <div
      style={{
        background: RED,
        color: '#fff',
        fontFamily: INTER,
        fontWeight: 900,
        fontSize: size,
        padding: '6px 14px',
        borderRadius: 12,
        boxShadow: '0 6px 0 rgba(0,0,0,.35)',
      }}
    >
      AI?
    </div>
  </Pop>
);

const Listing: React.FC<{emoji: string; g?: number; title: string; seller?: string; flag?: number; w?: number; h?: number}> = ({
  emoji,
  g,
  title,
  seller = 'nowe konto · 0 opinii',
  flag,
  w = 560,
  h = 520,
}) => (
  <Card style={{width: w, position: 'relative'}}>
    <ProductPhoto emoji={emoji} g={g} h={h} />
    {flag !== undefined && <AiFlag d={flag} />}
    <div style={{padding: '18px 24px 22px', fontFamily: INTER}}>
      <div style={{fontWeight: 800, fontSize: 34, color: '#111'}}>{title}</div>
      <div style={{fontWeight: 700, fontSize: 26, color: '#8a8f98', marginTop: 6}}>{seller}</div>
    </div>
  </Card>
);

const Stamp: React.FC<{text: string; color?: string; d?: number; rot?: number; size?: number}> = ({
  text,
  color = RED,
  d = 0,
  rot = -8,
  size = 84,
}) => (
  <Pop d={d} from={2.4}>
    <div
      style={{
        transform: `rotate(${rot}deg)`,
        border: `8px solid ${color}`,
        color,
        background: 'rgba(11,13,18,.82)',
        fontFamily: ANTON,
        fontSize: size,
        padding: '6px 28px',
        borderRadius: 18,
        textTransform: 'uppercase',
        letterSpacing: 1,
        whiteSpace: 'nowrap',
      }}
    >
      {text}
    </div>
  </Pop>
);

/** Kontener sceny: środek kadru (y ~420–1180), lekki najazd kamery. */
const Stage: React.FC<{children: React.ReactNode; dur: number; shake?: number}> = ({children, dur, shake}) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, dur], [1, 1.06], cl);
  const sh = shake !== undefined && f >= shake && f < shake + 10 ? Math.sin(f * 3.1) * 14 : 0;
  return (
    <div
      style={{
        position: 'absolute',
        top: 400,
        left: 110,
        width: 750,
        height: 790,
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        transform: `scale(${z}) translateX(${sh}px)`,
      }}
    >
      {children}
    </div>
  );
};

const Big: React.FC<{children: React.ReactNode; color?: string; size?: number; style?: React.CSSProperties}> = ({
  children,
  color = '#fff',
  size = 120,
  style,
}) => (
  <div
    style={{
      fontFamily: ANTON,
      fontSize: size,
      lineHeight: 1.02,
      color,
      textTransform: 'uppercase',
      textAlign: 'center',
      WebkitTextStroke: '3px #000',
      paintOrder: 'stroke fill',
      textShadow: '0 8px 0 rgba(0,0,0,.6)',
      ...style,
    }}
  >
    {children}
  </div>
);

const Row: React.FC<{icon: string; text: string; d: number; color?: string; right?: string}> = ({icon, text, d, color = '#111', right}) => (
  <Pop d={d} from={0.7} style={{width: '100%'}}>
    <div
      style={{
        display: 'flex',
        alignItems: 'center',
        gap: 20,
        background: '#fff',
        borderRadius: 22,
        padding: '20px 26px',
        marginBottom: 18,
        boxShadow: '0 12px 30px rgba(0,0,0,.4)',
      }}
    >
      <div style={{fontFamily: EMOJI, fontSize: 52}}>{icon}</div>
      <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 40, color, flex: 1}}>{text}</div>
      {right && <div style={{fontFamily: EMOJI, fontSize: 46}}>{right}</div>}
    </div>
  </Pop>
);

const Question: React.FC<{q: string; dur: number}> = ({q, dur}) => (
  <Stage dur={dur}>
    <Pop d={0}>
      <Big size={92} color={YEL}>
        {q}
      </Big>
    </Pop>
    <div style={{display: 'flex', gap: 40, marginTop: 50}}>
      <Pop d={8}>
        <div style={{background: GRN, color: '#fff', fontFamily: ANTON, fontSize: 80, padding: '10px 54px', borderRadius: 24, boxShadow: '0 10px 0 rgba(0,0,0,.4)'}}>TAK</div>
      </Pop>
      <Pop d={12}>
        <div style={{background: RED, color: '#fff', fontFamily: ANTON, fontSize: 80, padding: '10px 54px', borderRadius: 24, boxShadow: '0 10px 0 rgba(0,0,0,.4)'}}>NIE</div>
      </Pop>
    </div>
    <Pop d={18}>
      <div style={{marginTop: 40, fontFamily: INTER, fontWeight: 800, fontSize: 38, color: '#fff', background: 'rgba(255,255,255,.12)', padding: '12px 26px', borderRadius: 16}}>
        Napisz w komentarzu <span style={{fontFamily: EMOJI}}>👇</span>
      </div>
    </Pop>
  </Stage>
);

// ---------- scenes ----------
type Scene = {at: number; el: (dur: number) => React.ReactNode; sfx?: 'whoosh' | 'pop' | 'ding' | 'tick'};

const Reel: React.FC<{id: string; headline: string; emoji: string; tint: string; scenes: Scene[]; hot: string[]; total: number}> = ({
  id,
  headline,
  emoji,
  tint,
  scenes,
  hot,
  total,
}) => (
  <AbsoluteFill>
    <Bg tint={tint} />
    {scenes.map((s, i) => {
      const from = sec(s.at);
      const to = i < scenes.length - 1 ? sec(scenes[i + 1].at) : total;
      return (
        <Sequence key={i} from={from} durationInFrames={to - from}>
          {s.el(to - from)}
          {s.sfx && i > 0 && <Audio src={staticFile(`sfx/${s.sfx}.wav`)} volume={0.35} />}
        </Sequence>
      );
    })}
    <Headline text={headline} emoji={emoji} />
    <Captions id={id} hot={hot} />
    <Audio src={staticFile(`r0912/v${id}.wav`)} />
    <Audio src={staticFile('music.mp3')} volume={0.05} />
  </AbsoluteFill>
);

// ===== 32: koc z AI =====
export const KOC_FRAMES = sec(17.56) + 20;
const KOC: Scene[] = [
  {
    at: 0,
    el: (d) => (
      <Stage dur={d}>
        <Listing emoji="KOC" g={0} title="Koc premium, jak nowy" seller="nowe konto · 0 sprzedaży" flag={sec(0.5)} h={560} />
        <div style={{position: 'absolute', bottom: 40}}>
          <Stamp text="coś tu nie gra" d={sec(2.7)} size={70} />
        </div>
      </Stage>
    ),
  },
  {
    at: 3.95,
    sfx: 'whoosh',
    el: (d) => (
      <Stage dur={d}>
        <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 22}}>
          {[0, 1, 2, 3].map((i) => (
            <Card key={i} style={{width: 330, position: 'relative'}}>
              <ProductPhoto emoji="KOC" g={i} h={300} />
              <AiFlag d={sec(2.2 + i * 0.35)} size={32} />
            </Card>
          ))}
        </div>
        <Pop d={sec(2.6)} style={{marginTop: 30}}>
          <Big size={78} color={YEL}>
            zdjęcia z AI?
          </Big>
        </Pop>
      </Stage>
    ),
  },
  {
    at: 8.35,
    sfx: 'whoosh',
    el: (d) => (
      <Stage dur={d}>
        <Row icon="🛋️" text="podobne produkty" d={0} right="✅" />
        <Row icon="🏷️" text="podobne ceny" d={sec(0.9)} right="✅" />
        <Row icon="👤" text="konto bez historii" d={sec(1.6)} color={RED} right="⚠️" />
        <Pop d={sec(2.1)}>
          <Big size={70} color={RED} style={{marginTop: 16}}>
            0 sprzedaży
          </Big>
        </Pop>
      </Stage>
    ),
  },
  {
    at: 11.5,
    sfx: 'pop',
    el: (d) => (
      <Stage dur={d} shake={0}>
        <div style={{fontFamily: EMOJI, fontSize: 200}}>🚨</div>
        <Big size={118} color={RED}>
          wyłudzenie
          <br />
          pieniędzy?
        </Big>
      </Stage>
    ),
  },
  {at: 15.2, sfx: 'ding', el: (d) => <Question q="Kupiłbyś coś, co istnieje tylko na zdjęciu?" dur={d} />},
];

// ===== 33: Apple Watch i ban =====
export const WATCH_FRAMES = sec(19.78) + 20;
const WATCH: Scene[] = [
  {
    at: 0,
    el: (d) => (
      <Stage dur={d}>
        <Big size={104}>pierwsza sprzedaż</Big>
        <div style={{fontFamily: EMOJI, fontSize: 120, margin: '14px 0'}}>⬇️</div>
        <Stamp text="blokada konta" d={sec(0.4)} size={96} />
      </Stage>
    ),
  },
  {
    at: 4.7,
    sfx: 'whoosh',
    el: (d) => (
      <Stage dur={d}>
        <Listing emoji="⌚" g={1} title="Apple Watch" seller="sprzedany" h={480} />
        <Pop d={sec(1.6)} style={{position: 'absolute', top: 150, right: 40}}>
          <div style={{background: GRN, color: '#fff', fontFamily: ANTON, fontSize: 110, padding: '0 40px', borderRadius: 24, boxShadow: '0 10px 0 rgba(0,0,0,.4)'}}>
            30 $
          </div>
        </Pop>
      </Stage>
    ),
  },
  {
    at: 7.25,
    sfx: 'whoosh',
    el: (d) => (
      <Stage dur={d}>
        <Row icon="📦" text="Paczka wysłana" d={0} right="✅" />
        <Row icon="🔢" text="Numer śledzenia" d={sec(0.8)} right="✅" />
        <Row icon="💰" text="Czeka na pieniądze" d={sec(1.8)} right="⏳" />
      </Stage>
    ),
  },
  {
    at: 10.05,
    sfx: 'pop',
    el: (d) => (
      <Stage dur={d} shake={sec(1.1)}>
        <div style={{fontFamily: EMOJI, fontSize: 210}}>🔒</div>
        <Pop d={sec(1.1)}>
          <Big size={112} color={RED}>
            konto
            <br />
            zablokowane
          </Big>
        </Pop>
        <Pop d={sec(2.4)}>
          <div style={{marginTop: 20, fontFamily: INTER, fontWeight: 800, fontSize: 40, color: '#fff'}}>„podejrzenie oszustwa”</div>
        </Pop>
      </Stage>
    ),
  },
  {
    at: 13.6,
    sfx: 'whoosh',
    el: (d) => (
      <Stage dur={d}>
        <Row icon="💸" text="Pieniądze: zablokowane" d={0} color={RED} right="❌" />
        <Row icon="⌚" text="Zegarek: nie wiadomo" d={sec(1.7)} right="❓" />
      </Stage>
    ),
  },
  {at: 16.7, sfx: 'ding', el: (d) => <Question q="Blokada w trakcie transakcji – w porządku?" dur={d} />},
];

// ===== 34: ogłoszenia z AI =====
export const AI_FRAMES = sec(20.82) + 20;
const AIS: Scene[] = [
  {
    at: 0,
    el: (d) => (
      <Stage dur={d}>
        <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 16}}>
          {['👟', '👜', '🧥', '🎧', 'KOC', '⌚'].map((e, i) => (
            <Card key={i} style={{width: 228, position: 'relative'}}>
              <ProductPhoto emoji={e} g={i} h={240} />
              <AiFlag d={sec(0.15 + i * 0.25)} size={26} />
            </Card>
          ))}
        </div>
        <Pop d={sec(0.9)} style={{marginTop: 34}}>
          <Big size={96} color={YEL}>
            dziesiątki ogłoszeń
          </Big>
        </Pop>
      </Stage>
    ),
  },
  {
    at: 2.3,
    sfx: 'whoosh',
    el: (d) => {
      return (
        <Stage dur={d}>
          <Listing emoji="👜" g={4} title="Torebka skórzana" seller="ogłoszenie" h={500} />
          <div style={{position: 'absolute', bottom: 30, display: 'flex', gap: 24}}>
            <Stamp text="prawdziwe?" color={GRN} d={sec(1.0)} rot={-6} size={60} />
            <Stamp text="AI?" color={RED} d={sec(1.8)} rot={6} size={60} />
          </div>
        </Stage>
      );
    },
  },
  {
    at: 5.4,
    sfx: 'whoosh',
    el: (d) => (
      <Stage dur={d}>
        <Row icon="🚩" text="Zgłoś ogłoszenie" d={0} />
        <Row icon="🚩" text="Zgłoś ogłoszenie" d={sec(0.6)} />
        <Row icon="🚩" text="Zgłoś ogłoszenie" d={sec(1.2)} />
        <Pop d={sec(2.7)}>
          <Big size={80} color={YEL} style={{marginTop: 10}}>
            obrazy z AI
          </Big>
        </Pop>
      </Stage>
    ),
  },
  {
    at: 10.4,
    sfx: 'pop',
    el: (d) => (
      <Stage dur={d}>
        <Card style={{padding: '22px 28px', width: 700, marginBottom: 34}}>
          <div style={{fontFamily: INTER, fontWeight: 700, fontSize: 28, color: '#8a8f98'}}>komentarz</div>
          <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 40, color: '#111', marginTop: 6}}>
            „Zgłaszam nawet 15–20 takich ofert dziennie”
          </div>
        </Card>
        <Pop d={sec(2.1)}>
          <Big size={190} color={YEL}>
            15–20
          </Big>
        </Pop>
        <Pop d={sec(2.6)}>
          <Big size={70}>dziennie</Big>
        </Pop>
      </Stage>
    ),
  },
  {
    at: 14.25,
    sfx: 'whoosh',
    el: (d) => (
      <Stage dur={d}>
        <div style={{display: 'flex', gap: 18}}>
          {[0, 1, 2].map((i) => (
            <Pop key={i} d={sec(0.4 + i * 0.45)}>
              <Card style={{width: 230}}>
                <ProductPhoto emoji="👟" g={2} h={240} />
                <div style={{padding: '10px 14px', fontFamily: INTER, fontWeight: 800, fontSize: 24, color: '#111'}}>
                  nowe konto
                  <div style={{color: RED, fontSize: 22}}>0 opinii</div>
                </div>
              </Card>
            </Pop>
          ))}
        </div>
        <Pop d={sec(1.9)} style={{marginTop: 34}}>
          <Big size={80} color={YEL}>
            ten sam produkt
          </Big>
        </Pop>
      </Stage>
    ),
  },
  {at: 17.75, sfx: 'ding', el: (d) => <Question q="Czy ta rzecz w ogóle istnieje?" dur={d} />},
];

export const ReelKoc: React.FC = () => (
  <Reel id="32" headline="Ogłoszenia z AI na Vinted" emoji="🤖" tint="#7c4dff" scenes={KOC} total={KOC_FRAMES}
    hot={['koc', 'dziwnego', 'sztuczna', 'inteligencja', 'historii', 'wyłudzanie', 'zdjęciu']} />
);
export const ReelWatch: React.FC = () => (
  <Reel id="33" headline="Ban w trakcie sprzedaży" emoji="🔒" tint={RED} scenes={WATCH} total={WATCH_FRAMES}
    hot={['blokadę', '30', 'dolarów', 'zablokowane', 'oszustwa', 'zegarkiem', 'transakcji']} />
);
export const ReelAi: React.FC = () => (
  <Reel id="34" headline="Fałszywe ogłoszenia z AI" emoji="🤖" tint={TEAL} scenes={AIS} total={AI_FRAMES}
    hot={['ai', 'dziesiątki', 'wykrycia', '15–20', 'nowych', 'istnieje']} />
);
