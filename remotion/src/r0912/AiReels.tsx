import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Img,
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

// ---------- prawdziwe zrzuty (Reddit) ----------
const Shot: React.FC<{src: string; w?: number; d?: number; dur: number; rot?: number; style?: React.CSSProperties; pan?: number}> = ({
  src,
  w = 740,
  d = 0,
  dur,
  rot = 0,
  style,
  pan = 0,
}) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, dur], [1, 1.05], cl);
  const ty = interpolate(f, [0, dur], [0, -pan], cl);
  return (
    <Pop d={d} from={0.85} style={style}>
      <div
        style={{
          width: w,
          borderRadius: 22,
          overflow: 'hidden',
          boxShadow: '0 24px 60px rgba(0,0,0,.6)',
          border: '4px solid #fff',
          transform: `rotate(${rot}deg) scale(${z})`,
          background: '#fff',
        }}
      >
        <Img src={staticFile(`r0912/proof/${src}`)} style={{width: '100%', display: 'block', transform: `translateY(${ty}px)`}} />
      </div>
    </Pop>
  );
};

/** Wycinek wysokiego zrzutu (okno o stałej wysokości z przesuwaniem). */
const Crop: React.FC<{src: string; w: number; h: number; dur: number; from?: number; to?: number; d?: number}> = ({src, w, h, dur, from = 0, to = 0, d = 0}) => {
  const f = useCurrentFrame();
  const ty = interpolate(f, [0, dur], [from, to], cl);
  return (
    <Pop d={d} from={0.85}>
      <div style={{width: w, height: h, borderRadius: 22, overflow: 'hidden', border: '4px solid #fff', boxShadow: '0 24px 60px rgba(0,0,0,.6)', background: '#111'}}>
        <Img src={staticFile(`r0912/proof/${src}`)} style={{width: '100%', display: 'block', transform: `translateY(${-ty}px)`}} />
      </div>
    </Pop>
  );
};

const Source: React.FC<{text?: string}> = ({text = 'Reddit · r/vinted'}) => (
  <div style={{position: 'absolute', top: 345, left: 110, width: 860, display: 'flex', justifyContent: 'center'}}>
    <div style={{background: '#FF4500', color: '#fff', fontFamily: INTER, fontWeight: 800, fontSize: 30, padding: '6px 18px', borderRadius: 999}}>
      źródło: {text}
    </div>
  </div>
);

const Tag: React.FC<{text: string; d?: number; color?: string; style?: React.CSSProperties}> = ({text, d = 0, color = YEL, style}) => (
  <Pop d={d} from={1.8} style={{position: 'absolute', ...style}}>
    <div style={{background: color, color: color === YEL ? '#111' : '#fff', fontFamily: ANTON, fontSize: 64, padding: '4px 26px', borderRadius: 16, boxShadow: '0 8px 0 rgba(0,0,0,.45)', textTransform: 'uppercase', whiteSpace: 'nowrap'}}>
      {text}
    </div>
  </Pop>
);

// ===== 32: koc z AI =====
export const KOC_FRAMES = sec(17.56) + 20;
const KOC: Scene[] = [
  {
    at: 0,
    el: (d) => (
      <>
        <Stage dur={d}>
          <Crop src="grid_a.jpg" w={700} h={760} dur={d} from={60} to={200} />
          <Tag text="AI?" color={RED} d={sec(0.4)} style={{top: 110, left: 60}} />
          <Tag text="AI?" color={RED} d={sec(0.7)} style={{top: 110, right: 60}} />
          <div style={{position: 'absolute', bottom: 40}}>
            <Stamp text="coś tu nie gra" d={sec(2.7)} size={70} />
          </div>
        </Stage>
        <Source />
      </>
    ),
  },
  {
    at: 3.95,
    sfx: 'whoosh',
    el: (d) => (
      <>
        <Stage dur={d}>
          <Shot src="koc_title.jpg" w={740} dur={d} />
          <Shot src="koc_text.jpg" w={740} dur={d} d={4} style={{marginTop: 14}} />
          <Tag text="koce z AI" d={sec(2.8)} style={{bottom: 50}} />
        </Stage>
        <Source />
      </>
    ),
  },
  {
    at: 8.35,
    sfx: 'whoosh',
    el: (d) => (
      <>
        <Stage dur={d}>
          <Crop src="grid_b.jpg" w={700} h={760} dur={d} from={40} to={160} />
          <Tag text="9–10 $" d={sec(1.1)} style={{top: 60, left: 30}} />
          <Tag text="0 opinii" color={RED} d={sec(1.9)} style={{bottom: 60, right: 30}} />
        </Stage>
        <Source />
      </>
    ),
  },
  {
    at: 11.5,
    sfx: 'pop',
    el: (d) => (
      <>
        <Stage dur={d}>
          <Crop src="jem_chat.jpg" w={700} h={780} dur={d} from={0} to={120} />
          <Tag text="wyłudzenie?" color={RED} d={sec(1.6)} style={{bottom: 30}} />
        </Stage>
        <Source text="Reddit · r/VintedUS" />
      </>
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
      <>
        <Stage dur={d}>
          <Big size={96}>pierwsza sprzedaż</Big>
          <Shot src="watch_title.jpg" w={740} dur={d} style={{margin: '26px 0'}} />
          <div style={{marginTop: 40}}>
            <Stamp text="blokada konta" d={sec(0.4)} size={96} />
          </div>
        </Stage>
        <Source />
      </>
    ),
  },
  {
    at: 4.7,
    sfx: 'whoosh',
    el: (d) => (
      <>
        <Stage dur={d}>
          <Shot src="watch_p1.jpg" w={740} dur={d} />
          <Tag text="Apple Watch · 30 $" d={sec(1.3)} style={{bottom: 50}} />
        </Stage>
        <Source />
      </>
    ),
  },
  {
    at: 7.25,
    sfx: 'whoosh',
    el: (d) => (
      <>
        <Stage dur={d}>
          <Shot src="watch_p5.jpg" w={740} dur={d} />
          <Tag text="wysłane + numer śledzenia" d={sec(0.9)} color={GRN} style={{bottom: 50}} />
        </Stage>
        <Source />
      </>
    ),
  },
  {
    at: 10.05,
    sfx: 'pop',
    el: (d) => (
      <>
        <Stage dur={d} shake={sec(1.1)}>
          <div style={{fontFamily: EMOJI, fontSize: 150, marginBottom: 10}}>🔒</div>
          <Shot src="watch_p3.jpg" w={740} dur={d} d={sec(0.5)} />
          <Tag text="konto zablokowane" color={RED} d={sec(1.1)} style={{bottom: 50}} />
        </Stage>
        <Source />
      </>
    ),
  },
  {
    at: 13.6,
    sfx: 'whoosh',
    el: (d) => (
      <>
        <Stage dur={d}>
          <Shot src="watch_p6.jpg" w={740} dur={d} />
          <Tag text="30 $ wstrzymane" color={RED} d={sec(0.9)} style={{bottom: 50}} />
        </Stage>
        <Source />
      </>
    ),
  },
  {at: 16.7, sfx: 'ding', el: (d) => <Question q="Blokada w trakcie transakcji – w porządku?" dur={d} />},
];

// ===== 34: ogłoszenia z AI =====
export const AI_FRAMES = sec(16.94) + 20;
const AIS: Scene[] = [
  {
    at: 0,
    el: (d) => (
      <>
        <Stage dur={d}>
          <Crop src="grid_b.jpg" w={700} h={740} dur={d} from={0} to={100} />
          <Tag text="AI?" color={RED} d={sec(0.3)} style={{top: 90, left: 70}} />
          <Tag text="AI?" color={RED} d={sec(0.6)} style={{top: 90, right: 70}} />
        </Stage>
        <Source />
      </>
    ),
  },
  {
    at: 2.3,
    sfx: 'whoosh',
    el: (d) => (
      <>
        <Stage dur={d}>
          <Crop src="grid_a.jpg" w={700} h={760} dur={d} from={0} to={90} />
          <div style={{position: 'absolute', bottom: 30, display: 'flex', gap: 24}}>
            <Stamp text="prawdziwe?" color={GRN} d={sec(1.0)} rot={-6} size={60} />
            <Stamp text="AI?" color={RED} d={sec(1.8)} rot={6} size={60} />
          </div>
        </Stage>
        <Source />
      </>
    ),
  },
  {
    at: 5.4,
    sfx: 'whoosh',
    el: (d) => (
      <>
        <Stage dur={d}>
          <Shot src="us_text.jpg" w={740} dur={d} />
          <Tag text="zgłoszone za AI" color={RED} d={sec(1.6)} style={{bottom: 50}} />
        </Stage>
        <Source text="Reddit · r/VintedUS" />
      </>
    ),
  },
  {
    at: 10.35,
    sfx: 'pop',
    el: (d) => (
      <>
        <Stage dur={d}>
          <Shot src="koc_text.jpg" w={740} dur={d} />
          <Tag text="nowe konta · 0 opinii" color={RED} d={sec(1.6)} style={{bottom: 50}} />
        </Stage>
        <Source />
      </>
    ),
  },
  {at: 13.9, sfx: 'ding', el: (d) => <Question q="Czy ta rzecz w ogóle istnieje?" dur={d} />},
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
