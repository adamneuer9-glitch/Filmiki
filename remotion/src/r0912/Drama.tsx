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
} from 'remotion';
import '@fontsource/anton/400.css';
import '@fontsource/inter/800.css';
import '@fontsource/inter/900.css';
import WORDS from '../r0912_words.json';
import HL from '../r0912_hl.json';

/**
 * Wersja "drama/storytime" 3 rolek z 9.12: prawdziwe zrzuty z Reddita na cały kadr,
 * najazd kamery na podświetlone zdanie dokładnie wtedy, gdy pada w nagraniu,
 * twarde cięcia co ~1–2 s, uderzenia (boom + błysk + trzęsienie) na momentach dramy,
 * czat odsłaniany dymek po dymku. Bez muzyki.
 * Strefa bezpieczna TikToka: y 250–1450, x 110–860 (powyżej y 790 do 970).
 */

export const DR_FPS = 30;
const FPS = DR_FPS;
const YEL = '#FFD23F';
const RED = '#FF2D2D';
const ANTON = 'Anton, Impact, sans-serif';
const INTER = 'Inter, system-ui, sans-serif';
const EMOJI = '"Noto Color Emoji", sans-serif';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const sec = (s: number) => Math.round(s * FPS);

type W = {w: string; s: number; e: number};
type Meta = {w: number; h: number; rs: number[][]};
const W_ALL = WORDS as unknown as Record<string, W[]>;
const M = HL as unknown as Record<string, Meta>;

const CARD_W = 940; // szerokość zrzutu na ekranie
const CX = 540;
const VP_TOP = 330; // okno na zrzut: y 330–1160, pod nim napisy
const VP_H = 830;
const CY = VP_H / 2; // środek "kamery" w oknie

const srcOf = (k: string) =>
  k === 'grid_a' || k === 'grid_b' ? `r0912/proof/${k}.jpg` : k === 'jem' ? 'r0912/proof/jem_chat.jpg' : `r0912/hl/${k}.jpg`;

const BIG = ['bl', 'bm', 'bs', 'w4']; // krótkie zrzuty: mocniejszy najazd
const snap = (f: number, at: number) => spring({frame: f - at, fps: FPS, config: {damping: 18, stiffness: 420, mass: 0.5}});

// ---------- efekty ----------
const Flash: React.FC<{at: number; color?: string}> = ({at, color = '#fff'}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [at, at + 1, at + 7], [0, 0.85, 0], cl);
  return <AbsoluteFill style={{background: color, opacity: o, pointerEvents: 'none'}} />;
};

const useShake = (at: number | undefined, power = 22) => {
  const f = useCurrentFrame();
  if (at === undefined || f < at || f > at + 12) return {x: 0, y: 0};
  const k = 1 - (f - at) / 12;
  return {x: Math.sin(f * 2.7) * power * k, y: Math.cos(f * 3.3) * power * 0.7 * k};
};

// ---------- ujęcie ze zrzutem ----------
type ShotP = {
  k: string; // klucz obrazu
  focus?: number[]; // [x,y,w,h] w px obrazu; domyślnie podświetlenie
  punchAt?: number; // klatka (względna) najazdu
  z0?: number;
  z1?: number;
  shakeAt?: number;
  reveal?: [number, number][]; // [klatka, y px] – odsłanianie od góry (czat)
  dark?: boolean;
  glitchAt?: number;
};

const focusOf = (k: string, focus?: number[]) => {
  if (focus) return focus;
  const m = M[k];
  if (m.rs.length) {
    const x0 = Math.min(...m.rs.map((r) => r[0]));
    const y0 = Math.min(...m.rs.map((r) => r[1]));
    const x1 = Math.max(...m.rs.map((r) => r[0] + r[2]));
    const y1 = Math.max(...m.rs.map((r) => r[1] + r[3]));
    return [x0, y0, x1 - x0, y1 - y0];
  }
  return [0, 0, m.w, m.h];
};

const Shot: React.FC<ShotP> = ({k, focus, punchAt, z0 = 1, z1 = 1.45, shakeAt, reveal, dark, glitchAt}) => {
  const f = useCurrentFrame();
  const m = M[k];
  const sc = CARD_W / m.w;
  const [fx, fy, fw, fh] = focusOf(k, focus);
  const fcx = (fx + fw / 2) * sc;
  let fcy = (fy + fh / 2) * sc;
  // odsłanianie czatu
  let clipBottom = m.h * sc;
  if (reveal) {
    let y = reveal[0][1];
    for (let i = 0; i < reveal.length; i++) {
      const [at, ry] = reveal[i];
      if (f >= at) {
        const prev = i ? reveal[i - 1][1] : 0;
        y = interpolate(f, [at, at + 5], [prev, ry], cl);
      }
    }
    clipBottom = y * sc;
    fcy = Math.max(clipBottom - VP_H / 2 + 40, VP_H / 2);
  }
  const p = punchAt === undefined ? 0 : snap(f, punchAt);
  const raw = k.startsWith('grid') || k === 'jem' || BIG.includes(k);
  const drift = interpolate(f, [0, 90], [0, raw ? 0.04 : 0.015], cl);
  const a0 = raw ? z0 : Math.min(1 + (z0 - 1) * 0.4, 1.12);
  const a1 = raw ? z1 : Math.min(1 + (z1 - 1) * 0.4, 1.12);
  const z = a0 + (a1 - a0) * p + drift;
  // przed najazdem: środek kadru na środku zrzutu (dla krótkich) lub na fokusie
  const h = m.h * sc;
  const baseCy = reveal ? fcy : h < VP_H - 80 ? h / 2 : fcy;
  const cy = baseCy + (fcy - baseCy) * p;
  const cx = raw ? CARD_W / 2 + (fcx - CARD_W / 2) * p : CARD_W / 2;
  const sh = useShake(shakeAt);
  const enter = spring({frame: f, fps: FPS, config: {damping: 16, stiffness: 380, mass: 0.5}});
  const g = glitchAt !== undefined && f >= glitchAt && f < glitchAt + 8;
  const gx = g ? Math.sin(f * 5) * 14 : 0;
  const img = (extra: React.CSSProperties = {}) => (
    <Img
      src={staticFile(srcOf(k))}
      style={{position: 'absolute', left: 0, top: 0, width: CARD_W, height: h, ...extra}}
    />
  );
  return (
    <AbsoluteFill style={{background: dark ? '#0d0d0d' : '#111', overflow: 'hidden'}}>
      {/* rozmyte tło z tego samego zrzutu */}
      <Img
        src={staticFile(srcOf(k))}
        style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(40px) brightness(.35) saturate(1.3)', transform: 'scale(1.3)'}}
      />
      <div style={{position: 'absolute', left: 0, top: VP_TOP, width: 1080, height: VP_H, overflow: 'hidden'}}>
      <div
        style={{
          position: 'absolute',
          left: CX - cx * z + sh.x,
          top: CY - cy * z + sh.y + interpolate(enter, [0, 1], [60, 0]),
          width: CARD_W,
          height: h,
          transform: `scale(${z})`,
          transformOrigin: '0 0',
          opacity: enter,
        }}
      >
        <div
          style={{
            position: 'absolute',
            inset: 0,
            clipPath: `inset(0 0 ${Math.max(0, h - clipBottom)}px 0 round 18px)`,
            borderRadius: 18,
            boxShadow: '0 30px 80px rgba(0,0,0,.7)',
            overflow: 'hidden',
            background: '#fff',
          }}
        >
          {img()}
          {g && (
            <>
              {img({left: gx, mixBlendMode: 'screen', filter: 'sepia(1) saturate(8) hue-rotate(-50deg)', opacity: 0.7})}
              {img({left: -gx, mixBlendMode: 'screen', filter: 'sepia(1) saturate(8) hue-rotate(150deg)', opacity: 0.7})}
            </>
          )}
        </div>
      </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- duże napisy ----------
const Slam: React.FC<{text: string; at?: number; color?: string; size?: number; y?: number; rot?: number; box?: boolean}> = ({
  text,
  at = 0,
  color = YEL,
  size = 170,
  y = 560,
  rot = -4,
  box,
}) => {
  const f = useCurrentFrame();
  if (f < at) return null;
  const p = spring({frame: f - at, fps: FPS, config: {damping: 11, stiffness: 300, mass: 0.6}});
  const s = interpolate(p, [0, 1], [2.6, 1]);
  return (
    <div style={{position: 'absolute', top: y, left: 110, width: 860, display: 'flex', justifyContent: 'center'}}>
      <div
        style={{
          transform: `rotate(${rot}deg) scale(${s})`,
          fontFamily: ANTON,
          fontSize: size,
          lineHeight: 1,
          color: box ? '#fff' : color,
          background: box ? color : 'transparent',
          padding: box ? '6px 30px 12px' : 0,
          borderRadius: 18,
          textTransform: 'uppercase',
          textAlign: 'center',
          WebkitTextStroke: box ? '0' : '5px #000',
          paintOrder: 'stroke fill',
          textShadow: box ? '0 10px 0 rgba(0,0,0,.45)' : `0 0 40px ${color}AA, 0 10px 0 rgba(0,0,0,.6)`,
          boxShadow: box ? '0 14px 40px rgba(0,0,0,.6)' : 'none',
          whiteSpace: 'pre-line',
        }}
      >
        {text}
      </div>
    </div>
  );
};

const Black: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame();
  const p = spring({frame: f, fps: FPS, config: {damping: 14, stiffness: 300}});
  return (
    <AbsoluteFill style={{background: '#000', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{fontFamily: ANTON, fontSize: 130, color: '#fff', transform: `scale(${interpolate(p, [0, 1], [1.4, 1])})`, textTransform: 'uppercase', marginTop: -200}}>
        {text}
      </div>
    </AbsoluteFill>
  );
};

const Src: React.FC<{t?: string}> = ({t = 'r/vinted'}) => (
  <div style={{position: 'absolute', top: 262, left: 110, width: 860, display: 'flex', justifyContent: 'center'}}>
    <div style={{background: '#FF4500', color: '#fff', fontFamily: INTER, fontWeight: 900, fontSize: 32, padding: '6px 20px', borderRadius: 999, boxShadow: '0 6px 0 rgba(0,0,0,.35)'}}>
      Reddit · {t}
    </div>
  </div>
);

// ---------- napisy (słowo po słowie) ----------
const chunk = (ws: W[]) => {
  const out: W[][] = [];
  let cur: W[] = [];
  for (const w of ws) {
    cur.push(w);
    const len = cur.map((x) => x.w).join(' ').length;
    if (/[.,?!]$/.test(w.w) || cur.length >= 3 || len > 14) {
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
  const chunks = chunk(W_ALL[id]);
  let ci = chunks.findIndex((c, i) => t >= c[0].s - 0.05 && (i === chunks.length - 1 || t < chunks[i + 1][0].s - 0.05));
  if (ci < 0) ci = 0;
  const c = chunks[ci];
  const p = spring({frame: f - sec(c[0].s - 0.05), fps: FPS, config: {damping: 13, stiffness: 380, mass: 0.45}});
  return (
    <div
      style={{
        position: 'absolute',
        top: 1180,
        left: 110,
        width: 750,
        minHeight: 240,
        display: 'flex',
        flexWrap: 'wrap',
        justifyContent: 'center',
        alignContent: 'center',
        gap: '0 26px',
        transform: `scale(${interpolate(p, [0, 1], [0.7, 1])})`,
      }}
    >
      {c.map((w, i) => {
        const clean = w.w.replace(/[.,?!]/g, '').toLowerCase();
        const on = t >= w.s - 0.03;
        const isHot = hot.some((h) => clean.includes(h));
        return (
          <span
            key={i}
            style={{
              fontFamily: ANTON,
              fontSize: 104,
              lineHeight: 1.08,
              textTransform: 'uppercase',
              color: isHot ? YEL : '#fff',
              opacity: on ? 1 : 0,
              display: 'inline-block',
              WebkitTextStroke: '6px #000',
              paintOrder: 'stroke fill',
              textShadow: '0 8px 0 rgba(0,0,0,.8)',
            }}
          >
            {w.w.replace(/[.,]$/g, '')}
          </span>
        );
      })}
    </div>
  );
};

// ---------- montaż ----------
type Fx = {at: number; s: 'boom' | 'whoosh' | 'msg' | 'hit' | 'glitch'; v?: number};
type Cut = {at: number; el: React.ReactNode};

const Edit: React.FC<{id: string; cuts: Cut[]; fx: Fx[]; total: number; hot: string[]; flashes?: [number, string][]}> = ({id, cuts, fx, total, hot, flashes = []}) => (
  <AbsoluteFill style={{background: '#000'}}>
    {cuts.map((c, i) => {
      const from = sec(c.at);
      const to = i < cuts.length - 1 ? sec(cuts[i + 1].at) : total;
      return (
        <Sequence key={i} from={from} durationInFrames={to - from}>
          {c.el}
        </Sequence>
      );
    })}
    {flashes.map(([at, col], i) => (
      <Flash key={i} at={sec(at)} color={col} />
    ))}
    <Captions id={id} hot={hot} />
    <Audio src={staticFile(`r0912/v${id}.wav`)} />
    {fx.map((x, i) => (
      <Sequence key={'fx' + i} from={Math.max(0, sec(x.at))}>
        <Audio
          src={staticFile(`sfx2/${x.s}.wav`)}
          volume={x.v ?? ({boom: 0.55, whoosh: 0.3, msg: 0.45, hit: 0.35, glitch: 0.3} as const)[x.s]}
        />
      </Sequence>
    ))}
  </AbsoluteFill>
);

const r = (s: number, base: number) => sec(s - base); // czas absolutny -> klatka w ujęciu
const BAN_SRC = 'r/VintedUS · prawdziwy ekran bana';

// ===== BAN (Apple Watch) =====
export const DWATCH_FRAMES = sec(19.78) + 15;
export const DramaWatch: React.FC = () => (
  <Edit
    id="33"
    total={DWATCH_FRAMES}
    hot={['blokadę', '30', 'dolarów', 'zablokowane', 'oszustwa', 'zegarkiem', 'transakcji', 'pierwszy']}
    flashes={[[3.74, RED], [11.26, RED], [13.3, '#fff']]}
    cuts={[
      {
        at: 0,
        el: (
          <>
            <Shot k="w0" punchAt={r(2.02, 0)} z0={1.05} z1={1.5} />
            <Src />
            <Slam text="BAN 🔒" size={190} y={930} color={RED} box />
          </>
        ),
      },
      {
        // "dostajesz blokadę konta" – prawdziwy ekran blokady z aplikacji Vinted
        at: 3.3,
        el: (
          <>
            <Shot k="bl" punchAt={r(3.74, 3.3)} z0={1.05} z1={1.4} shakeAt={r(3.74, 3.3)} />
            <Src t={BAN_SRC} />
            <Slam text="🔒 ZABLOKOWANE" at={r(3.74, 3.3)} y={1045} size={100} color={RED} box />
          </>
        ),
      },
      {at: 4.78, el: (<><Shot k="w1" punchAt={r(6.4, 4.78)} z0={1.05} z1={1.7} /><Src /><Slam text="30 $" at={r(6.4, 4.78)} y={360} size={210} /></>)},
      {at: 7.36, el: (<><Shot k="w2" punchAt={r(7.64, 7.36)} z0={1.1} z1={1.5} /><Src /><Slam text="📦 WYSŁANE" at={r(7.64, 7.36)} y={340} size={100} rot={-3} color="#22c55e" box /></>)},
      {at: 8.12, el: (<><Shot k="w5" punchAt={r(8.5, 8.12)} z0={1.1} z1={1.6} /><Src /><Slam text="⏳ czeka na 30 $" at={r(9.18, 8.12)} y={340} size={90} rot={0} color="#111" box /></>)},
      {at: 10.14, el: <Black text="A potem..." />},
      {
        // "konto zostało zablokowane z powodu oszustwa" – prawdziwa wiadomość Vinted o banie
        at: 10.7,
        el: (
          <>
            <Shot k="bm" punchAt={r(11.26, 10.7)} z0={1.05} z1={1.35} shakeAt={r(11.26, 10.7)} />
            <Src t={BAN_SRC} />
            <Slam text="OSZUSTWO?!" at={r(12.9, 10.7)} y={1035} size={120} color={RED} box />
          </>
        ),
      },
      {at: 13.3, el: (<><Shot k="w4" punchAt={0} z0={2.2} z1={1.6} shakeAt={0} /><Src /></>)},
      {
        // "pieniądze zostały zablokowane"
        at: 13.9,
        el: (
          <>
            <Shot k="bs" focus={[0, 0, 1100, 615]} punchAt={r(14.22, 13.9)} z0={1.0} z1={1.15} />
            <Src t={BAN_SRC} />
          </>
        ),
      },
      {at: 14.75, el: (<><Shot k="w6" punchAt={2} z0={1.05} z1={1.6} /><Src /><Slam text="30 $ 🔒" at={2} y={340} size={150} color={RED} box /></>)},
      {at: 15.36, el: (<><Shot k="w6b" punchAt={r(16.14, 15.36)} z0={1.05} z1={1.4} /><Src /></>)},
      {
        at: 16.78,
        el: (
          <>
            <Shot k="wc" punchAt={r(17.6, 16.78)} z0={1.0} z1={1.45} />
            <Src />
            <Slam text="w komentarzach:" at={0} y={330} size={70} rot={0} color="#111" box />
          </>
        ),
      },
    ]}
    fx={[
      {at: 0.02, s: 'boom'},
      {at: 2.02, s: 'hit'},
      {at: 3.28, s: 'msg', v: 0.6},
      {at: 3.74, s: 'boom', v: 0.7},
      {at: 4.72, s: 'whoosh'},
      {at: 6.4, s: 'hit'},
      {at: 7.3, s: 'whoosh'},
      {at: 7.64, s: 'hit'},
      {at: 8.08, s: 'whoosh'},
      {at: 8.5, s: 'hit'},
      {at: 9.18, s: 'msg', v: 0.35},
      {at: 10.1, s: 'whoosh'},
      {at: 10.68, s: 'msg', v: 0.6},
      {at: 11.26, s: 'boom', v: 0.75},
      {at: 12.9, s: 'hit'},
      {at: 13.3, s: 'glitch'},
      {at: 13.88, s: 'whoosh'},
      {at: 14.22, s: 'boom', v: 0.45},
      {at: 14.8, s: 'hit'},
      {at: 15.34, s: 'whoosh'},
      {at: 16.14, s: 'hit'},
      {at: 16.75, s: 'msg'},
    ]}
  />
);

// ===== KOC =====
const TILE_A = [24, 213, 609, 900]; // drzewo (grid_a, lewy górny)
const TILE_A2 = [657, 213, 609, 900];
export const DKOC_FRAMES = sec(17.56) + 15;
// czat: odsłanianie dymków (y w px zrzutu)
const JEM = [440, 590, 990, 1420, 1540, 1850];
export const DramaKoc: React.FC = () => (
  <Edit
    id="32"
    total={DKOC_FRAMES}
    hot={['koc', 'dziwnego', 'sztuczna', 'inteligencja', 'historii', 'wyłudzanie', 'zdjęciu', 'ceny']}
    flashes={[[2.42, '#fff'], [14.35, RED]]}
    cuts={[
      {
        at: 0,
        el: (
          <>
            <Shot k="grid_a" focus={TILE_A} punchAt={r(1.8, 0)} z0={1.0} z1={1.45} />
            <Src t="r/vinted · r/VintedUS" />
            <Slam text="KOC ZA 9 $?" y={400} size={150} />
          </>
        ),
      },
      {
        at: 2.42,
        el: (
          <>
            <Shot k="grid_a" focus={[200, 450, 250, 250]} punchAt={0} z0={1.6} z1={3.2} glitchAt={0} shakeAt={r(3.28, 2.42)} />
            <Slam text="TO AI" at={r(3.28, 2.42)} y={480} size={220} color={RED} box />
          </>
        ),
      },
      {at: 3.98, el: (<><Shot k="grid_b" focus={[0, 300, 1290, 1300]} punchAt={r(5.0, 3.98)} z0={1.0} z1={1.2} /><Src /></>)},
      {at: 6.0, el: (<><Shot k="k1" punchAt={r(7.3, 6.0)} z0={1.0} z1={1.7} glitchAt={r(7.3, 6.0)} /><Src /></>)},
      {at: 8.4, el: (<><Shot k="k2" punchAt={r(9.3, 8.4)} z0={1.1} z1={1.9} /><Src /><Slam text="9–10 $" at={r(9.3, 8.4)} y={340} size={170} /></>)},
      {at: 9.84, el: (<><Shot k="k3" punchAt={r(10.34, 9.84)} z0={1.1} z1={1.6} /><Src /><Slam text="0 opinii" at={r(10.9, 9.84)} y={330} size={120} color={RED} box /></>)},
      {
        at: 11.56,
        el: (
          <>
            <Shot
              k="jem"
              reveal={[[0, JEM[0]], [r(11.75, 11.56), JEM[1]], [r(12.4, 11.56), JEM[2]], [r(13.2, 11.56), JEM[3]], [r(13.9, 11.56), JEM[4]], [r(14.3, 11.56), JEM[5]]]}
              z0={1.0}
              z1={1.0}
              shakeAt={r(14.35, 11.56)}
            />
            <Src t="r/VintedUS" />
          </>
        ),
      },
      {
        at: 15.28,
        el: (
          <>
            <Shot k="jem" focus={[100, 1545, 1100, 290]} punchAt={0} z0={1.9} z1={1.5} />
            <Src t="r/VintedUS" />
            <Slam text={'„Wish you a\nhappy life” 💀'} at={0} y={330} size={100} rot={-3} />
          </>
        ),
      },
    ]}
    fx={[
      {at: 0.02, s: 'whoosh'},
      {at: 1.8, s: 'hit'},
      {at: 2.42, s: 'glitch'},
      {at: 3.28, s: 'boom'},
      {at: 3.95, s: 'whoosh'},
      {at: 6.0, s: 'hit'},
      {at: 7.3, s: 'glitch'},
      {at: 8.4, s: 'whoosh'},
      {at: 9.3, s: 'hit'},
      {at: 10.34, s: 'hit'},
      {at: 10.9, s: 'boom', v: 0.4},
      {at: 11.75, s: 'msg'},
      {at: 12.4, s: 'msg'},
      {at: 13.2, s: 'msg'},
      {at: 14.3, s: 'msg'},
      {at: 14.35, s: 'boom', v: 0.7},
      {at: 15.28, s: 'whoosh'},
    ]}
  />
);

// ===== OGŁOSZENIA Z AI =====
export const DAI_FRAMES = sec(16.94) + 15;
const AiTags: React.FC = () => {
  const f = useCurrentFrame();
  const spots = [
    [90, 470, 0.1],
    [560, 470, 0.35],
    [90, 980, 0.6],
    [560, 980, 0.85],
    [330, 720, 1.1],
  ];
  return (
    <>
      {spots.map(([x, y, t], i) => {
        const at = sec(t);
        if (f < at) return null;
        const p = spring({frame: f - at, fps: FPS, config: {damping: 10, stiffness: 320, mass: 0.5}});
        return (
          <div key={i} style={{position: 'absolute', left: x + 110, top: y - 60, transform: `scale(${interpolate(p, [0, 1], [2.5, 1])}) rotate(${i % 2 ? 6 : -6}deg)`, background: RED, color: '#fff', fontFamily: ANTON, fontSize: 84, padding: '0 22px', borderRadius: 14, boxShadow: '0 8px 0 rgba(0,0,0,.45)'}}>
            AI?
          </div>
        );
      })}
    </>
  );
};
export const DramaAi: React.FC = () => (
  <Edit
    id="34"
    total={DAI_FRAMES}
    hot={['ai', 'dziesiątki', 'wykrycia', 'nowych', 'istnieje', 'zgłaszać']}
    flashes={[[4.6, '#fff'], [12.7, RED]]}
    cuts={[
      {at: 0, el: (<><Shot k="grid_b" focus={[0, 300, 1290, 1300]} z0={1.0} /><AiTags /><Src /></>)},
      {
        at: 2.38,
        el: (
          <>
            <Shot k="grid_a" focus={TILE_A2} punchAt={r(3.4, 2.38)} z0={1.2} z1={2.4} glitchAt={r(4.6, 2.38)} shakeAt={r(4.6, 2.38)} />
            <Slam text="prawdziwe?" at={r(3.0, 2.38)} y={380} size={120} color="#22c55e" box rot={-5} />
            <Slam text="AI?" at={r(4.6, 2.38)} y={560} size={200} color={RED} box rot={5} />
          </>
        ),
      },
      {at: 5.5, el: (<><Shot k="u3" punchAt={r(6.2, 5.5)} z0={1.0} z1={1.6} /><Src t="r/VintedUS" /><Slam text="ZGŁOSZONE" at={r(7.0, 5.5)} y={330} size={110} color={RED} box /></>)},
      {at: 7.72, el: (<><Shot k="k1" punchAt={r(8.3, 7.72)} z0={1.1} z1={1.8} glitchAt={r(9.7, 7.72)} /><Src /></>)},
      {at: 10.46, el: (<><Shot k="u1" punchAt={r(10.9, 10.46)} z0={1.0} z1={1.7} /><Src t="r/VintedUS" /></>)},
      {at: 11.52, el: (<><Shot k="k3" punchAt={r(12.6, 11.52)} z0={1.1} z1={1.7} shakeAt={r(12.7, 11.52)} /><Src /><Slam text={'nowe konta\n0 opinii'} at={r(12.7, 11.52)} y={300} size={110} color={RED} box /></>)},
      {
        at: 13.96,
        el: (
          <>
            <Shot k="jem" focus={[100, 1545, 1100, 290]} punchAt={r(15.4, 13.96)} z0={1.3} z1={1.7} />
            <Src t="r/VintedUS" />
            <Slam text="na pewno istnieje? 🤡" at={r(15.5, 13.96)} y={960} size={90} rot={-3} />
          </>
        ),
      },
    ]}
    fx={[
      {at: 0.1, s: 'hit'},
      {at: 0.35, s: 'hit'},
      {at: 0.6, s: 'hit'},
      {at: 0.85, s: 'hit'},
      {at: 1.1, s: 'boom', v: 0.45},
      {at: 2.35, s: 'whoosh'},
      {at: 3.0, s: 'hit'},
      {at: 4.6, s: 'glitch'},
      {at: 4.62, s: 'boom', v: 0.5},
      {at: 5.45, s: 'whoosh'},
      {at: 6.2, s: 'hit'},
      {at: 7.0, s: 'hit'},
      {at: 7.7, s: 'whoosh'},
      {at: 9.7, s: 'glitch'},
      {at: 10.45, s: 'whoosh'},
      {at: 11.5, s: 'hit'},
      {at: 12.7, s: 'boom', v: 0.6},
      {at: 13.95, s: 'whoosh'},
      {at: 15.5, s: 'hit'},
    ]}
  />
);
