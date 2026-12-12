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

const Src: React.FC<{t?: string; full?: string; bg?: string}> = ({t = 'r/vinted', full, bg = '#FF4500'}) => (
  <div style={{position: 'absolute', top: 262, left: 110, width: 860, display: 'flex', justifyContent: 'center'}}>
    <div style={{background: bg, color: '#fff', fontFamily: INTER, fontWeight: 900, fontSize: 32, padding: '6px 20px', borderRadius: 999, boxShadow: '0 6px 0 rgba(0,0,0,.35)'}}>
      {full ?? `Reddit · ${t}`}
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

// ======================================================================
// 12.12 – rolki z głosówek (spór, AI, paczka, UOKiK): prawdziwe artykuły
// ======================================================================
const AN = 'antyweb.pl · 24.11.2026';
const BM = 'benchmark.pl · 30.08.2026';
const NEWS_BG = '#1d4ed8';

const ListCard: React.FC<{title?: string; items: [number, string][]; base: number}> = ({title, items, base}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 35%, #1f2937, #050505 70%)'}}>
      {title && (
        <div style={{position: 'absolute', top: 300, left: 110, width: 860, textAlign: 'center', fontFamily: ANTON, fontSize: 84, color: YEL, textTransform: 'uppercase', WebkitTextStroke: '4px #000', paintOrder: 'stroke fill'}}>
          {title}
        </div>
      )}
      {items.map(([at, t], i) => {
        const fr = sec(at - base);
        if (f < fr) return null;
        const p = spring({frame: f - fr, fps: FPS, config: {damping: 12, stiffness: 320, mass: 0.5}});
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              top: (title ? 440 : 360) + i * 175,
              left: 110,
              width: 860,
              transform: `translateX(${interpolate(p, [0, 1], [500, 0])}px) scale(${interpolate(p, [0, 1], [1.2, 1])})`,
              opacity: p,
              background: '#fff',
              borderRadius: 26,
              padding: '22px 30px',
              fontFamily: INTER,
              fontWeight: 900,
              fontSize: 54,
              color: '#111',
              boxShadow: '0 14px 0 rgba(0,0,0,.45)',
            }}
          >
            <span style={{fontFamily: EMOJI}}>{t.split(' ')[0]}</span> {t.split(' ').slice(1).join(' ')}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

const Cta: React.FC<{word: string}> = ({word}) => {
  const f = useCurrentFrame();
  const p = spring({frame: f, fps: FPS, config: {damping: 10, stiffness: 260, mass: 0.6}});
  const pulse = 1 + Math.sin(f / 4) * 0.03;
  return (
    <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 40%, #3b2a00, #000 70%)'}}>
      <div style={{position: 'absolute', top: 380, left: 110, width: 860, textAlign: 'center', fontFamily: ANTON, fontSize: 96, color: '#fff', textTransform: 'uppercase'}}>
        Napisz w komentarzu
      </div>
      <div style={{position: 'absolute', top: 560, left: 110, width: 860, display: 'flex', justifyContent: 'center'}}>
        <div style={{transform: `scale(${interpolate(p, [0, 1], [2.4, 1]) * pulse}) rotate(-3deg)`, background: YEL, color: '#111', fontFamily: ANTON, fontSize: 190, padding: '10px 50px 20px', borderRadius: 30, boxShadow: '0 18px 0 rgba(0,0,0,.5)'}}>
          {word}
        </div>
      </div>
      <div style={{position: 'absolute', top: 900, left: 110, width: 860, textAlign: 'center', fontFamily: INTER, fontWeight: 800, fontSize: 46, color: '#ddd'}}>
        👇 odpiszę każdemu
      </div>
    </AbsoluteFill>
  );
};

const Compare: React.FC<{a: string; b: string; base: number; stampAt: number}> = ({a, b, base, stampAt}) => {
  const f = useCurrentFrame();
  const st = sec(stampAt - base);
  const p = f >= st ? spring({frame: f - st, fps: FPS, config: {damping: 10, stiffness: 300, mass: 0.5}}) : 0;
  const box = (k: string, x: number, label: string, col: string) => (
    <div style={{position: 'absolute', top: 340, left: x, width: 420, height: 760, borderRadius: 22, overflow: 'hidden', boxShadow: '0 20px 60px rgba(0,0,0,.7)', background: '#fff'}}>
      <Img src={staticFile(`r0912/hl/${k}.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      <div style={{position: 'absolute', top: 16, left: 16, background: col, color: '#fff', fontFamily: ANTON, fontSize: 52, padding: '0 18px', borderRadius: 12}}>{label}</div>
    </div>
  );
  return (
    <AbsoluteFill style={{background: '#0b0b0b'}}>
      {box(a, 110, 'INNE ZDJĘCIE', '#16a34a')}
      {box(b, 550, 'DO ZWROTU', RED)}
      <div style={{position: 'absolute', top: 640, left: 110, width: 860, display: 'flex', justifyContent: 'center', opacity: p}}>
        <div style={{transform: `scale(${interpolate(p, [0, 1], [2.5, 1])}) rotate(-6deg)`, background: '#111', color: YEL, border: `8px solid ${YEL}`, fontFamily: ANTON, fontSize: 110, padding: '0 34px', borderRadius: 20}}>AI?</div>
      </div>
    </AbsoluteFill>
  );
};

// ===== SPÓR (konsola) =====
export const N16_FRAMES = sec(18.67) + 10;
export const NewsSpor: React.FC = () => (
  <Edit
    id="16"
    total={N16_FRAMES}
    hot={['kupujący', 'konsolę', 'konsoli', 'pieniędzy', 'rację', 'dowody', 'spór']}
    flashes={[[2.96, RED], [7.68, RED]]}
    cuts={[
      {at: 0, el: (<><Shot k="an2" punchAt={r(2.96, 0)} z0={1.05} z1={1.6} shakeAt={r(2.96, 0)} /><Src full={AN} bg={NEWS_BG} /><Slam text="WYGRYWA KUPUJĄCY" at={r(2.96, 0)} y={1040} size={84} color={RED} box /></>)},
      {at: 4.0, el: (<><Shot k="an_t" punchAt={r(6.02, 4.0)} z0={1.0} z1={1.25} /><Src full={AN} bg={NEWS_BG} /><Slam text="0 KONSOLI · 0 ZŁ" at={r(7.68, 4.0)} y={1040} size={84} color={RED} box /></>)},
      {at: 9.1, el: (<><Shot k="an1" punchAt={r(10.32, 9.1)} z0={1.0} z1={1.5} /><Src full={AN} bg={NEWS_BG} /></>)},
      {at: 11.2, el: (<><Shot k="an3" punchAt={r(11.42, 11.2)} z0={1.05} z1={1.6} /><Src full={AN} bg={NEWS_BG} /></>)},
      {at: 12.35, el: (<><Shot k="bm4" punchAt={r(13.4, 12.35)} z0={1.0} z1={1.5} /><Src full="benchmark.pl · odpowiedź Vinted" bg={NEWS_BG} /><Slam text="DOWODY" at={r(13.4, 12.35)} y={1040} size={120} color="#16a34a" box /></>)},
      {at: 14.0, el: <ListCard base={14.0} title="Twoje dowody" items={[[14.02, '🎥 nagranie pakowania'], [15.1, '📸 zdjęcie przy nadaniu']]} />},
      {at: 16.2, el: <Cta word="SPÓR" />},
    ]}
    fx={[
      {at: 0.02, s: 'whoosh'},
      {at: 2.96, s: 'boom', v: 0.7},
      {at: 3.98, s: 'whoosh'},
      {at: 6.02, s: 'hit'},
      {at: 7.68, s: 'boom', v: 0.6},
      {at: 9.08, s: 'whoosh'},
      {at: 10.32, s: 'hit'},
      {at: 11.18, s: 'whoosh'},
      {at: 11.42, s: 'hit'},
      {at: 12.33, s: 'whoosh'},
      {at: 13.4, s: 'hit'},
      {at: 14.02, s: 'msg'},
      {at: 15.1, s: 'msg'},
      {at: 16.2, s: 'boom', v: 0.45},
    ]}
  />
);

// ===== AI (pluszak) =====
export const N17_FRAMES = sec(35.47) + 10;
export const NewsAi: React.FC = () => (
  <Edit
    id="17"
    total={N17_FRAMES}
    hot={['ai', 'przypalenie', 'dziury', 'zwrot', 'media', 'pakowanie', 'ujęciem', 'akceptujcie', 'procent', 'ban']}
    flashes={[[4.14, RED], [7.02, '#fff'], [10.96, RED]]}
    cuts={[
      {at: 0, el: (<><Shot k="bm_t" punchAt={r(1.92, 0)} z0={1.0} z1={1.3} /><Src full={BM} bg={NEWS_BG} /><Slam text="OSZUSTWO Z AI" at={r(1.92, 0)} y={1030} size={110} color={RED} box /></>)},
      {at: 2.2, el: (<><Shot k="bm_img1" z0={1.0} /><Src full="zdjęcie z innego posta (X / TikTok)" bg="#16a34a" /></>)},
      {at: 4.1, el: (<><Shot k="bm_img0" punchAt={0} z0={1.3} z1={1.05} glitchAt={0} shakeAt={0} /><Src full="zdjęcie wysłane do Vinted (X)" bg={RED} /><Slam text="AI?" at={r(4.4, 4.1)} y={980} size={170} color={RED} box /></>)},
      {at: 5.85, el: (<><Shot k="bm_img2" focus={[0, 0, 1194, 900]} punchAt={r(7.02, 5.85)} z0={1.0} z1={1.25} /><Src full="ekran sprzedającej (X)" bg={NEWS_BG} /><Slam text="ZWROT 90 ZŁ" at={r(7.02, 5.85)} y={1030} size={110} color={RED} box /></>)},
      {at: 8.85, el: (<><Shot k="bm1" punchAt={r(9.3, 8.85)} z0={1.0} z1={1.45} /><Src full={BM} bg={NEWS_BG} /></>)},
      {at: 10.0, el: (<><Shot k="bm3" punchAt={r(10.96, 10.0)} z0={1.0} z1={1.5} shakeAt={r(10.96, 10.0)} /><Src full={BM} bg={NEWS_BG} /></>)},
      {at: 15.0, el: (<><Shot k="bm4" punchAt={r(16.0, 15.0)} z0={1.0} z1={1.5} /><Src full="benchmark.pl · odpowiedź Vinted" bg={NEWS_BG} /></>)},
      {at: 18.7, el: <ListCard base={18.7} title="Co robić" items={[[18.72, '🎥 pakowanie: jedno ujęcie'], [20.48, '❌ nie akceptuj zwrotu'], [22.1, '✉️ napisz: to AI'], [24.32, '📎 dołącz dowody']]} />},
      {at: 25.3, el: <Compare a="bm_img1" b="bm_img0" base={25.3} stampAt={29.48} />},
      {at: 31.1, el: <Cta word="BAN" />},
    ]}
    fx={[
      {at: 0.02, s: 'whoosh'},
      {at: 1.92, s: 'hit'},
      {at: 2.18, s: 'whoosh'},
      {at: 4.1, s: 'glitch'},
      {at: 4.14, s: 'boom', v: 0.7},
      {at: 5.83, s: 'whoosh'},
      {at: 7.02, s: 'hit'},
      {at: 8.83, s: 'whoosh'},
      {at: 9.98, s: 'whoosh'},
      {at: 10.96, s: 'boom', v: 0.5},
      {at: 14.98, s: 'whoosh'},
      {at: 16.0, s: 'hit'},
      {at: 18.7, s: 'msg'},
      {at: 20.48, s: 'msg'},
      {at: 22.1, s: 'msg'},
      {at: 24.32, s: 'msg'},
      {at: 25.28, s: 'whoosh'},
      {at: 29.48, s: 'boom', v: 0.5},
      {at: 31.1, s: 'boom', v: 0.45},
    ]}
  />
);

// ===== PACZKA (PS5) =====
const TT = 'TikTok @depopdrama · 284 tys. wyśw.';
export const N18_FRAMES = sec(26.59) + 10;
export const NewsPaczka: React.FC = () => (
  <Edit
    id="18"
    total={N18_FRAMES}
    hot={['2', 'tysiące', 'paczki', 'dostarczona', 'playstation', '400', 'funtów', 'zwrotu', 'doręczenia', 'skrytki', 'waży', 'pusta', 'paczka']}
    flashes={[[0.94, RED], [7.64, RED]]}
    cuts={[
      {at: 0, el: (<><Shot k="ps5" punchAt={r(0.94, 0)} z0={1.0} z1={1.15} shakeAt={r(0.94, 0)} /><Src full={TT} bg="#111" /><Slam text="-2000 ZŁ" at={r(0.94, 0)} y={1010} size={150} color={RED} box /></>)},
      {at: 2.25, el: (<><Shot k="ps5" punchAt={r(3.1, 2.25)} z0={1.1} z1={1.6} /><Src full={TT} bg="#111" /><Slam text="„NIE DOSTAŁEM”" at={r(3.1, 2.25)} y={360} size={100} color={RED} box /><Slam text="📦 DOSTARCZONA" at={r(4.62, 2.25)} y={1030} size={90} color="#16a34a" box rot={3} /></>)},
      {at: 5.5, el: (<><Shot k="ps5" punchAt={r(7.64, 5.5)} z0={1.6} z1={1.9} shakeAt={r(7.64, 5.5)} /><Src full={TT} bg="#111" /><Slam text="£400 + PS5" at={r(7.64, 5.5)} y={1010} size={130} color={RED} box /></>)},
      {at: 9.65, el: <ListCard base={9.65} title="Co robić" items={[[10.78, '❌ nie akceptuj zwrotu'], [13.06, '📄 potwierdzenie doręczenia'], [14.2, '📸 zdjęcie skrytki'], [17.4, '⚖️ waga paczki']]} />},
      {at: 23.4, el: <Cta word="PACZKA" />},
    ]}
    fx={[
      {at: 0.02, s: 'whoosh'},
      {at: 0.94, s: 'boom', v: 0.7},
      {at: 2.23, s: 'whoosh'},
      {at: 3.1, s: 'hit'},
      {at: 4.62, s: 'msg'},
      {at: 5.48, s: 'whoosh'},
      {at: 7.64, s: 'boom', v: 0.6},
      {at: 9.63, s: 'whoosh'},
      {at: 10.78, s: 'msg'},
      {at: 13.06, s: 'msg'},
      {at: 14.2, s: 'msg'},
      {at: 17.4, s: 'msg'},
      {at: 23.4, s: 'boom', v: 0.45},
    ]}
  />
);

// ===== UOKiK =====
export const N19_FRAMES = sec(18.19) + 10;
export const NewsUokik: React.FC = () => (
  <Edit
    id="19"
    total={N19_FRAMES}
    hot={['uokik', '5', 'milionów', 'kasę', 'automatami', 'szans', 'instytucje', 'uokik,']}
    flashes={[[1.72, RED], [8.9, RED]]}
    cuts={[
      {at: 0, el: (<><Shot k="uk_news" punchAt={r(1.72, 0)} z0={1.0} z1={1.45} shakeAt={r(1.72, 0)} /><Src full="nagłówki z 10.05.2022 · Google News" bg={NEWS_BG} /><Slam text="5 MLN ZŁ KARY" at={r(1.72, 0)} y={1020} size={120} color={RED} box /></>)},
      {at: 2.8, el: (<><Shot k="uk_news" focus={[54, 740, 1180, 300]} punchAt={r(3.6, 2.8)} z0={1.0} z1={1.4} /><Src full="nagłówki z 10.05.2022 · Google News" bg={NEWS_BG} /></>)},
      {at: 6.7, el: (<><Shot k="bs" focus={[0, 0, 1100, 615]} punchAt={r(8.9, 6.7)} z0={1.0} z1={1.15} shakeAt={r(8.9, 6.7)} /><Src t={BAN_SRC} /><Slam text="🔒 KASA" at={r(9.28, 6.7)} y={1010} size={110} color={RED} box /><Slam text="🤖 AUTOMATY" at={r(10.18, 6.7)} y={360} size={95} color="#111" box rot={3} /></>)},
      {at: 11.7, el: (<><Shot k="uokik" punchAt={r(12.32, 11.7)} z0={1.0} z1={1.2} /><Src full="uokik.gov.pl · pomoc dla konsumentów" bg={NEWS_BG} /></>)},
      {at: 14.6, el: <Cta word="UOKiK" />},
    ]}
    fx={[
      {at: 0.02, s: 'whoosh'},
      {at: 1.72, s: 'boom', v: 0.7},
      {at: 2.78, s: 'whoosh'},
      {at: 3.6, s: 'hit'},
      {at: 6.68, s: 'whoosh'},
      {at: 8.9, s: 'boom', v: 0.55},
      {at: 10.18, s: 'hit'},
      {at: 11.68, s: 'whoosh'},
      {at: 12.32, s: 'hit'},
      {at: 14.6, s: 'boom', v: 0.45},
    ]}
  />
);

// ===== VintedTips (12.12): podróbki, weryfikacja, nowe bez metki =====
const BP = 'bezprawnik.pl';
const BW = 'benchmark.pl';
const OP: React.FC<{children?: React.ReactNode}> = ({children}) => (
  <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 38%, #3a0d0d, #000 72%)'}}>
    <Src full="z doświadczenia · moja opinia" bg="#333" />
    {children}
  </AbsoluteFill>
);

export const V23_FRAMES = sec(20.41) + 10;
export const VtPodrobka: React.FC = () => (
  <Edit
    id="23"
    total={V23_FRAMES}
    hot={['5', 'lat', 'więzienia.', 'pół', 'pięciu', 'lat.', 'nie', 'przestępstwem,', 'zwykłych', 'osób,', 'PODRÓBKA,']}
    flashes={[[2.1, RED], [7.26, RED]]}
    cuts={[
      {at: 0, el: (<><Shot k="bp_t" punchAt={r(2.1, 0)} z0={1.0} z1={1.35} shakeAt={r(2.1, 0)} /><Src full={BP} bg={NEWS_BG} /><Slam text="5 LAT WIĘZIENIA" at={r(2.1, 0)} y={1030} size={110} color={RED} box /></>)},
      {at: 3.0, el: (<><Shot k="bp2" punchAt={r(6.82, 3.0)} z0={1.0} z1={1.5} shakeAt={r(7.26, 3.0)} /><Src full={BP + ' · art. 305 PWP'} bg={NEWS_BG} /><Slam text="6 MIES. – 5 LAT" at={r(7.44, 3.0)} y={1030} size={100} color={RED} box /></>)},
      {at: 8.9, el: (<><Shot k="bp4" punchAt={r(9.82, 8.9)} z0={1.0} z1={1.5} /><Src full={BP} bg={NEWS_BG} /><Slam text="KUPNO ✅  SPRZEDAŻ ❌" at={r(10.76, 8.9)} y={1030} size={88} color="#111" box /></>)},
      {at: 11.5, el: (<><Shot k="bp3" punchAt={r(12.3, 11.5)} z0={1.0} z1={1.5} shakeAt={r(12.3, 11.5)} /><Src full={BP} bg={NEWS_BG} /><Slam text="TEŻ ZWYKŁE OSOBY" at={r(12.72, 11.5)} y={1030} size={96} color={RED} box /></>)},
      {at: 13.95, el: <ListCard base={13.95} title="Nie masz pewności?" items={[[14.04, '🤔 nie wiesz, czy oryginał'], [16.02, '❌ nie pisz „oryginał”'], [16.6, '✍️ opisz tylko to, co wiesz']]} />},
      {at: 17.7, el: <Cta word="PODRÓBKA" />},
    ]}
    fx={[
      {at: 0.02, s: 'whoosh'},
      {at: 2.1, s: 'boom', v: 0.7},
      {at: 2.98, s: 'whoosh'},
      {at: 7.26, s: 'boom', v: 0.55},
      {at: 8.88, s: 'whoosh'},
      {at: 10.76, s: 'hit'},
      {at: 11.48, s: 'whoosh'},
      {at: 12.3, s: 'hit'},
      {at: 13.93, s: 'whoosh'},
      {at: 16.02, s: 'hit'},
      {at: 17.7, s: 'boom', v: 0.45},
    ]}
  />
);

export const V24_FRAMES = sec(38.81) + 10;
export const VtWeryfikacja: React.FC = () => (
  <Edit
    id="24"
    total={V24_FRAMES}
    hot={['45', '450', 'kupujcie', 'tego.', 'totalnie', 'tysięcy,', 'seryjnych', 'Gucci.', 'podróbki,', 'oryginalne,', 'polecam']}
    flashes={[[0.58, YEL], [14.84, RED], [32.96, RED]]}
    cuts={[
      {at: 0, el: (<><Shot k="bw1" punchAt={r(0.58, 0)} z0={1.0} z1={1.6} shakeAt={r(0.58, 0)} /><Src full={BW} bg={NEWS_BG} /><Slam text="45 ZŁ" at={r(0.58, 0)} y={1010} size={130} color={YEL} /><Slam text="ORYGINAŁ CZY PODRÓBKA?" at={r(3.3, 0)} y={860} size={70} color="#111" box rot={3} /></>)},
      {at: 5.2, el: (<><Shot k="bw2" punchAt={r(6.62, 5.2)} z0={1.0} z1={1.55} /><Src full={BW} bg={NEWS_BG} /><Slam text="OD 450 ZŁ" at={r(6.88, 5.2)} y={1020} size={120} color={YEL} /></>)},
      {at: 7.8, el: <ListCard base={7.8} title="Co sprawdzają" items={[[7.94, '👕 ubrania'], [8.42, '👟 buty'], [8.78, '👜 torebki'], [9.16, '💍 biżuteria i ⌚ zegarki']]} />},
      {at: 10.4, el: (<><Shot k="bw3" punchAt={r(10.64, 10.4)} z0={1.0} z1={1.5} /><Src full={BW} bg={NEWS_BG} /></>)},
      {at: 11.8, el: <ListCard base={11.8} title="Jak to działa" items={[[11.86, '📦 sprzedawca wysyła'], [12.82, '🔍 weryfikacja'], [14.02, '🏠 dopiero do ciebie']]} />},
      {at: 14.84, el: <Black text="ALE..." />},
      {at: 15.3, el: (<OP><Slam text="NIE KUPUJCIE TEGO" at={r(15.4, 15.3)} y={560} size={110} color={RED} box /><Slam text="KTO SPRAWDZA? 🤷" at={r(17.24, 15.3)} y={820} size={90} color={YEL} rot={3} /></OP>)},
      {at: 19.38, el: (<OP><Slam text="KILKA TYSIĘCY ZŁ" at={r(23.3, 19.38)} y={480} size={110} color={YEL} /><Slam text="BEZ KODÓW SERYJNYCH" at={r(26.1, 19.38)} y={700} size={90} color={RED} box rot={2} /></OP>)},
      {at: 27.3, el: (<OP><Slam text="LOUIS VUITTON" at={r(28.12, 27.3)} y={460} size={110} color="#fff" rot={-3} /><Slam text="GUCCI" at={r(28.82, 27.3)} y={620} size={130} color="#fff" rot={3} /><Slam text="SŁABE PODRÓBKI" at={r(30.06, 27.3)} y={830} size={100} color={RED} box /></OP>)},
      {at: 32.44, el: (<OP><Slam text="EKSPERT VINTED:" at={r(32.54, 32.44)} y={440} size={90} color="#fff" /><Slam text="ORYGINAŁ ✅" at={r(33.72, 32.44)} y={600} size={120} color="#22c55e" box /><Slam text="A TO PODRÓBKA ❌" at={r(35.3, 32.44)} y={840} size={100} color={RED} box rot={3} /></OP>)},
      {at: 36.3, el: (<OP><Slam text="NIE POLECAM" at={r(37.02, 36.3)} y={600} size={140} color={RED} box /></OP>)},
    ]}
    fx={[
      {at: 0.02, s: 'whoosh'},
      {at: 0.58, s: 'boom', v: 0.6},
      {at: 3.3, s: 'hit'},
      {at: 5.18, s: 'whoosh'},
      {at: 6.88, s: 'hit'},
      {at: 7.78, s: 'whoosh'},
      {at: 10.38, s: 'whoosh'},
      {at: 11.78, s: 'whoosh'},
      {at: 14.84, s: 'boom', v: 0.6},
      {at: 17.24, s: 'hit'},
      {at: 23.3, s: 'hit'},
      {at: 26.1, s: 'glitch'},
      {at: 28.12, s: 'hit'},
      {at: 30.06, s: 'boom', v: 0.45},
      {at: 33.72, s: 'msg'},
      {at: 35.3, s: 'boom', v: 0.6},
      {at: 37.02, s: 'boom', v: 0.5},
    ]}
  />
);

export const V25_FRAMES = sec(20.61) + 10;
export const VtMetka: React.FC = () => (
  <Edit
    id="25"
    total={V25_FRAMES}
    hot={['nowe', 'metki,', 'lumpeksu.', 'lumpeksach,', 'nowe.', 'oszustwo.', 'nic', 'niezgodną', 'Vinted.']}
    flashes={[[9.72, RED]]}
    cuts={[
      {at: 0, el: (<><Shot k="bo_t" punchAt={r(1.36, 0)} z0={1.0} z1={1.35} /><Src full={BP} bg={NEWS_BG} /><Slam text="„NOWE BEZ METKI”?" at={r(1.36, 0)} y={1030} size={96} color={YEL} /></>)},
      {at: 2.95, el: (<><Shot k="bo1" punchAt={r(4.4, 2.95)} z0={1.0} z1={1.45} /><Src full={BP} bg={NEWS_BG} /><Slam text="Z LUMPEKSU" at={r(4.46, 2.95)} y={1030} size={110} color={RED} box /></>)},
      {at: 6.6, el: (<><Shot k="bo1" punchAt={r(7.14, 6.6)} z0={1.25} z1={1.6} /><Src full={BP} bg={NEWS_BG} /><Slam text="→ JAKO NOWE" at={r(8.64, 6.6)} y={1030} size={110} color={YEL} /></>)},
      {at: 9.25, el: (<><Shot k="bo2" punchAt={r(9.72, 9.25)} z0={1.0} z1={1.6} shakeAt={r(9.72, 9.25)} /><Src full={BP} bg={NEWS_BG} /><Slam text="OSZUSTWO" at={r(9.72, 9.25)} y={1030} size={120} color={RED} box /></>)},
      {at: 10.3, el: (<><Shot k="bo3" punchAt={r(12.6, 10.3)} z0={1.0} z1={1.45} /><Src full={BP} bg={NEWS_BG} /><Slam text="VINTED: CISZA 🙉" at={r(12.92, 10.3)} y={1030} size={100} color="#111" box /></>)},
      {at: 13.75, el: <ListCard base={13.75} title="Co robić" items={[[14.32, '📦 dostajesz taką rzecz'], [15.18, '🚩 zgłoś: niezgodna z opisem'], [16.88, '⏳ zanim klikniesz „OK”']]} />},
      {at: 18.3, el: <Cta word="VINTED" />},
    ]}
    fx={[
      {at: 0.02, s: 'whoosh'},
      {at: 1.36, s: 'hit'},
      {at: 2.93, s: 'whoosh'},
      {at: 4.46, s: 'boom', v: 0.5},
      {at: 6.58, s: 'whoosh'},
      {at: 8.64, s: 'hit'},
      {at: 9.23, s: 'whoosh'},
      {at: 9.72, s: 'boom', v: 0.7},
      {at: 10.28, s: 'whoosh'},
      {at: 12.92, s: 'glitch'},
      {at: 13.73, s: 'whoosh'},
      {at: 15.18, s: 'hit'},
      {at: 18.3, s: 'boom', v: 0.45},
    ]}
  />
);

// ===== Odpowiedź na komentarz (13.12): ban bez sprzedawania =====
const KOM = 'A czemu ja nigdy nic nie sprzedawalem, raz kupilem cos i dostalem bana na urzadzenie nawet konta nie moge zalozyc';
const CommentSticker: React.FC<{text: string; at?: number; y?: number; small?: boolean}> = ({text, at = 0, y = 270, small}) => {
  const f = useCurrentFrame();
  if (f < at) return null;
  const p = spring({frame: f - at, fps: FPS, config: {damping: 13, stiffness: 300, mass: 0.5}});
  return (
    <div
      style={{
        position: 'absolute',
        top: y,
        left: 110,
        width: small ? 640 : 800,
        transform: `scale(${interpolate(p, [0, 1], [0.6, 1])}) rotate(-1.5deg)`,
        transformOrigin: '0 0',
        opacity: p,
        background: '#fff',
        borderRadius: 28,
        padding: '20px 26px 24px',
        boxShadow: '0 16px 40px rgba(0,0,0,.55)',
        display: 'flex',
        gap: 18,
      }}
    >
      <div style={{width: 72, height: 72, borderRadius: '50%', background: '#c9ccd1', flexShrink: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: EMOJI, fontSize: 40}}>👤</div>
      <div>
        <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 28, color: '#8a8b91'}}>Odpowiedź na komentarz</div>
        <div style={{fontFamily: INTER, fontWeight: 800, fontSize: small ? 34 : 40, lineHeight: 1.18, color: '#161823', marginTop: 6}}>{text}</div>
      </div>
    </div>
  );
};

const ReplyHook: React.FC<{punch: number}> = ({punch}) => {
  const f = useCurrentFrame();
  const sh = useShake(punch);
  const p = snap(f, punch);
  const z = 1 + 0.06 * p + interpolate(f, [0, 90], [0, 0.03], cl);
  const h = (M.bl.h * 940) / M.bl.w;
  return (
    <AbsoluteFill style={{background: '#0d0d0d', overflow: 'hidden'}}>
      <Img src={staticFile(srcOf('bl'))} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(40px) brightness(.35) saturate(1.3)', transform: 'scale(1.3)'}} />
      <div style={{position: 'absolute', left: 70 + sh.x, top: 640 + sh.y, width: 940, height: h, borderRadius: 18, overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,.7)', transform: `scale(${z})`, background: '#fff'}}>
        <Img src={staticFile(srcOf('bl'))} style={{width: '100%', height: '100%'}} />
      </div>
      <div style={{position: 'absolute', top: 1068, left: 110, fontFamily: INTER, fontWeight: 800, fontSize: 24, color: '#bbb'}}>ekran: {BAN_SRC}</div>
      <CommentSticker text={KOM} />
    </AbsoluteFill>
  );
};

const Dk: React.FC<{children?: React.ReactNode; tint?: string}> = ({children, tint = '#1f2937'}) => (
  <AbsoluteFill style={{background: `radial-gradient(circle at 50% 38%, ${tint}, #000 72%)`}}>{children}</AbsoluteFill>
);

const MsgTpl: React.FC<{text: string; titleAt: number; at: number}> = ({text, titleAt, at}) => {
  const f = useCurrentFrame();
  const tp = f < titleAt ? 0 : spring({frame: f - titleAt, fps: FPS, config: {damping: 12, stiffness: 300, mass: 0.5}});
  const p = f < at ? 0 : spring({frame: f - at, fps: FPS, config: {damping: 13, stiffness: 320, mass: 0.5}});
  const n = Math.round(interpolate(f, [at + 2, at + 24], [0, text.length], cl));
  return (
    <>
      <div style={{position: 'absolute', top: 380, left: 110, width: 860, textAlign: 'center', fontFamily: ANTON, fontSize: 130, color: YEL, WebkitTextStroke: '5px #000', paintOrder: 'stroke fill', transform: `scale(${interpolate(tp, [0, 1], [2, 1])})`, opacity: tp}}>
        1 PYTANIE
      </div>
      <div style={{position: 'absolute', top: 600, left: 110, width: 860, display: 'flex', justifyContent: 'flex-end'}}>
        <div style={{maxWidth: 760, background: '#007782', color: '#fff', fontFamily: INTER, fontWeight: 800, fontSize: 62, lineHeight: 1.2, padding: '30px 36px', borderRadius: '36px 36px 8px 36px', boxShadow: '0 14px 0 rgba(0,0,0,.45)', transform: `scale(${interpolate(p, [0, 1], [0.5, 1])})`, transformOrigin: '100% 100%', opacity: p}}>
          {text.slice(0, n)}
          <span style={{opacity: n < text.length ? 1 : 0}}>|</span>
        </div>
      </div>
    </>
  );
};

const Flow: React.FC<{base: number; a: number; b: number; c: number}> = ({base, a, b, c}) => {
  const f = useCurrentFrame();
  const pop = (at: number) => {
    const fr = sec(at - base);
    return f < fr ? 0 : spring({frame: f - fr, fps: FPS, config: {damping: 12, stiffness: 320, mass: 0.5}});
  };
  const card = (p: number, top: number, bg: string, col: string, text: string) => (
    <div style={{position: 'absolute', top, left: 190, width: 700, textAlign: 'center', background: bg, color: col, fontFamily: ANTON, fontSize: 84, padding: '14px 0 20px', borderRadius: 26, boxShadow: '0 12px 0 rgba(0,0,0,.45)', transform: `scale(${interpolate(p, [0, 1], [1.5, 1])})`, opacity: p}}>
      {text}
    </div>
  );
  const pb = pop(b);
  return (
    <>
      {card(pop(a), 345, '#fff', '#111', 'ECK / ADR')}
      <div style={{position: 'absolute', top: 500, left: 190, width: 700, textAlign: 'center', fontFamily: INTER, fontWeight: 900, fontSize: 46, color: '#fff', opacity: pb, transform: `translateY(${interpolate(pb, [0, 1], [-30, 0])}px)`}}>
        <span style={{fontFamily: EMOJI}}>⬇️</span> oficjalne pismo <span style={{fontFamily: EMOJI}}>✉️</span>
      </div>
      {card(pop(c), 585, '#007782', '#fff', 'VINTED')}
    </>
  );
};

const EndQ: React.FC = () => {
  const f = useCurrentFrame();
  const p = spring({frame: f, fps: FPS, config: {damping: 11, stiffness: 280, mass: 0.6}});
  return (
    <Dk tint="#3b2a00">
      <div style={{position: 'absolute', top: 430, left: 110, width: 860, textAlign: 'center', fontFamily: ANTON, fontSize: 118, lineHeight: 1.08, color: '#fff', textTransform: 'uppercase', transform: `scale(${interpolate(p, [0, 1], [1.6, 1])})`}}>
        Też ban <span style={{color: YEL}}>bez powodu?</span>
      </div>
      <div style={{position: 'absolute', top: 760, left: 110, width: 860, display: 'flex', justifyContent: 'center'}}>
        <div style={{background: YEL, color: '#111', fontFamily: ANTON, fontSize: 92, padding: '10px 40px 18px', borderRadius: 26, boxShadow: '0 14px 0 rgba(0,0,0,.5)', transform: `rotate(-2deg) scale(${1 + Math.sin(f / 4) * 0.03})`}}>
          NAPISZCIE <span style={{fontFamily: EMOJI}}>👇</span>
        </div>
      </div>
    </Dk>
  );
};

const UK = 'uokik.gov.pl · pomoc dla konsumentów';
const GRN = '#16a34a';
export const R26_FRAMES = sec(27.8);
export const ReplyBan: React.FC = () => (
  <Edit
    id="26"
    total={R26_FRAMES}
    hot={['bana', 'sprzedałeś', 'nowego', 'konta', 'blokada', 'odwołanie', 'dowodami', 'odrzuci', 'eck', 'adr', 'człowiek', 'zdjąć']}
    flashes={[[0.55, RED], [4.73, RED], [14.41, RED], [24.03, '#fff']]}
    cuts={[
      {at: 0, el: (<><ReplyHook punch={r(0.55, 0)} /><Slam text="BAN ZA NIC?" at={r(0.55, 0)} y={900} size={120} color={RED} box /></>)},
      {at: 2.2, el: (<><Shot k="bl" punchAt={r(2.23, 2.2)} z0={1.0} z1={1.22} /><Src t={BAN_SRC} /><Slam text="TAK, ZDARZA SIĘ" at={r(2.83, 2.2)} y={1030} size={96} color="#111" box rot={3} /></>)},
      {at: 3.6, el: (<Dk tint="#3a0d0d"><CommentSticker text="…nawet konta nie moge zalozyc" small /><Slam text="NIE ZAKŁADAJ" at={r(4.03, 3.6)} y={560} size={130} color="#fff" rot={-3} /><Slam text="NOWEGO KONTA ❌" at={r(4.73, 3.6)} y={760} size={104} color={RED} box rot={2} /></Dk>)},
      {at: 5.37, el: (<Dk><Src full="wzór wiadomości do Vinted" bg="#007782" /><MsgTpl text="Za co dokładnie jest blokada mojego konta?" titleAt={r(6.11, 5.37)} at={r(6.71, 5.37)} /></Dk>)},
      {at: 8.3, el: (<><Shot k="bm" punchAt={r(9.17, 8.3)} z0={1.0} z1={1.4} /><Src t={BAN_SRC} /><Slam text="ODWOŁANIE" at={r(9.17, 8.3)} y={360} size={104} color="#111" box rot={3} /><Slam text="+ DOWODY 📎" at={r(9.73, 8.3)} y={1030} size={110} color={GRN} box /></>)},
      {at: 11.6, el: (<OP><Slam text={'Z MOJEGO\nDOŚWIADCZENIA'} at={r(11.99, 11.6)} y={500} size={112} color="#fff" rot={-3} /></OP>)},
      {at: 13.8, el: (<><Shot k="bs" focus={[0, 0, 1100, 615]} punchAt={r(14.41, 13.8)} z0={1.0} z1={1.15} shakeAt={r(14.41, 13.8)} /><Src t={BAN_SRC} /><Slam text={'ODWOŁANIE\nODRZUCONE ❌'} at={r(14.41, 13.8)} y={960} size={92} color={RED} box /></>)},
      {at: 15.2, el: (<><Shot k="uokik" focus={[36, 2680, 1218, 160]} punchAt={r(16.33, 15.2)} z0={1.0} z1={1.5} /><Src full={UK} bg={NEWS_BG} /><Slam text="ECK" at={r(16.33, 15.2)} y={360} size={170} color={NEWS_BG} box /><Slam text="ALBO ADR" at={r(17.53, 15.2)} y={1030} size={120} color="#111" box rot={3} /></>)},
      {at: 18.15, el: <ListCard base={18.15} title="Jak napisać" items={[[18.21, '🌐 ADR → przez stronę'], [19.45, '✉️ ECK → e-mail']]} />},
      {at: 21.1, el: (<OP><Flow base={21.1} a={21.57} b={22.15} c={22.65} /><Slam text="ODPOWIADA CZŁOWIEK" at={r(24.03, 21.1)} y={790} size={90} color={GRN} box rot={-2} /><Slam text="🔓 MOŻE ZDJĄĆ BANA" at={r(25.65, 21.1)} y={960} size={84} color="#111" box rot={2} /></OP>)},
      {at: 26.35, el: <EndQ />},
    ]}
    fx={[
      {at: 0.02, s: 'whoosh'},
      {at: 0.55, s: 'boom', v: 0.7},
      {at: 2.18, s: 'whoosh'},
      {at: 2.83, s: 'hit'},
      {at: 3.58, s: 'whoosh'},
      {at: 4.73, s: 'boom', v: 0.55},
      {at: 5.35, s: 'whoosh'},
      {at: 6.71, s: 'msg'},
      {at: 8.28, s: 'whoosh'},
      {at: 9.17, s: 'hit'},
      {at: 9.73, s: 'hit'},
      {at: 11.58, s: 'whoosh'},
      {at: 13.78, s: 'whoosh'},
      {at: 14.41, s: 'boom', v: 0.6},
      {at: 15.18, s: 'whoosh'},
      {at: 16.33, s: 'hit'},
      {at: 17.53, s: 'hit'},
      {at: 18.13, s: 'whoosh'},
      {at: 18.21, s: 'msg'},
      {at: 19.45, s: 'msg'},
      {at: 21.08, s: 'whoosh'},
      {at: 21.57, s: 'msg'},
      {at: 22.65, s: 'msg'},
      {at: 24.03, s: 'hit'},
      {at: 25.65, s: 'hit'},
      {at: 26.35, s: 'boom', v: 0.45},
    ]}
  />
);
