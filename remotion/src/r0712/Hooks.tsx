import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Img,
  OffthreadVideo,
  Sequence,
  interpolate,
  random,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import '@fontsource/anton/400.css';
import '@fontsource/inter/700.css';
import '@fontsource/inter/800.css';
import '@fontsource/inter/900.css';

/**
 * Nowe otwarcia (pierwsze 2–3 s) dla rolek @vint3dziaarzz 7–8.12.
 * Oryginalna rolka leci w całości pod spodem (z dźwiękiem); na pierwsze T klatek
 * nakładane jest nowe, dynamiczne otwarcie: 2–3 ujęcia, duży napis, dźwięk cięcia.
 * Strefa bezpieczna TikToka: x 110–970 (poniżej y 790: do 860), y 250–1450.
 */

const YEL = '#FFD23F';
const RED = '#FF3B30';
const CORAL = '#FF6B5A';
const ANTON = 'Anton, Impact, sans-serif';
const INTER = 'Inter, system-ui, sans-serif';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

export const R0712_FPS = 30;
export const B4_FRAMES = 768;
export const M6_FRAMES = 768;
export const KARTON_FRAMES = 690;

const Bg: React.FC<{src: string; at: number; dur: number; blur?: number; dim?: number; zoom?: [number, number]}> = ({
  src,
  at,
  dur,
  blur = 22,
  dim = 0.62,
  zoom = [1.35, 1.55],
}) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, dur], zoom, cl);
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <OffthreadVideo
        src={staticFile(src)}
        startFrom={Math.round(at * R0712_FPS)}
        muted
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          transform: `scale(${s})`,
          filter: `blur(${blur}px) brightness(${dim}) saturate(1.2)`,
        }}
      />
      <AbsoluteFill
        style={{background: 'radial-gradient(ellipse at 50% 42%, rgba(0,0,0,.18) 20%, rgba(0,0,0,.62) 100%)'}}
      />
    </AbsoluteFill>
  );
};

const useSlam = (delay = 0, from = 1.7) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = spring({frame: f - delay, fps, config: {damping: 13, stiffness: 280, mass: 0.55}});
  return {transform: `scale(${interpolate(p, [0, 1], [from, 1])})`, opacity: f < delay ? 0 : 1};
};

const Slam: React.FC<{delay?: number; from?: number; style?: React.CSSProperties; children: React.ReactNode}> = ({
  delay = 0,
  from = 1.7,
  style,
  children,
}) => {
  const s = useSlam(delay, from);
  return <div style={{...style, ...s, transform: `${style?.transform ?? ''} ${s.transform}`}}>{children}</div>;
};

const useShake = (start: number, amp = 20, len = 8) => {
  const f = useCurrentFrame();
  const t = f - start;
  if (t < 0 || t > len) return 'translate(0px,0px)';
  const k = (1 - t / len) * amp;
  const x = (random(`x${start}-${t}`) - 0.5) * 2 * k;
  const y = (random(`y${start}-${t}`) - 0.5) * 2 * k;
  return `translate(${x}px,${y}px)`;
};

const Flash: React.FC<{at?: number; color?: string; len?: number; max?: number}> = ({
  at = 0,
  color = '#fff',
  len = 5,
  max = 0.85,
}) => {
  const f = useCurrentFrame();
  if (f < at) return null;
  return <AbsoluteFill style={{background: color, opacity: interpolate(f, [at, at + len], [max, 0], cl)}} />;
};

const Sfx: React.FC<{at: number; name: 'whoosh' | 'pop' | 'tick' | 'ding'; vol?: number}> = ({at, name, vol = 0.5}) => (
  <Sequence from={at} durationInFrames={40}>
    <Audio src={staticFile(`sfx/${name}.wav`)} volume={vol} />
  </Sequence>
);

const strokeB: React.CSSProperties = {
  fontFamily: ANTON,
  color: '#fff',
  textTransform: 'uppercase',
  WebkitTextStroke: '10px #000',
  paintOrder: 'stroke fill',
  textShadow: '0 8px 24px rgba(0,0,0,.6)',
  lineHeight: 1.08,
  letterSpacing: 1,
};

const YBox: React.FC<{children: React.ReactNode; bg?: string; color?: string; rot?: number}> = ({
  children,
  bg = YEL,
  color = '#111',
  rot = -1.5,
}) => (
  <span
    style={{
      display: 'inline-block',
      background: bg,
      color,
      WebkitTextStroke: '0px',
      textShadow: 'none',
      padding: '0 22px',
      borderRadius: 12,
      transform: `rotate(${rot}deg)`,
      boxShadow: '0 10px 30px rgba(0,0,0,.45)',
    }}
  >
    {children}
  </span>
);

/* ───────────────────────── B4: komercja ───────────────────────── */

const B4_T = 61;
const B4_CUT = 27;

const B4Beat1: React.FC = () => {
  const f = useCurrentFrame();
  const shake = useShake(6, 26, 9);
  const cardS = interpolate(f, [0, B4_CUT], [1, 1.07], cl);
  return (
    <AbsoluteFill>
      <Bg src="r0712/b4.mp4" at={0.2} dur={B4_CUT} dim={0.6} />
      <AbsoluteFill style={{transform: shake}}>
        <div style={{position: 'absolute', top: 268, left: 110, width: 860, textAlign: 'center', ...strokeB, fontSize: 112}}>
          <div>Vinted uznał Cię</div>
          <Slam delay={-3} from={1.5} style={{marginTop: 8}}>
            za <YBox>firmę?</YBox>
          </Slam>
        </div>
        <div
          style={{
            position: 'absolute',
            top: 590,
            left: 270,
            width: 540,
            transform: `rotate(-3deg) scale(${cardS})`,
            borderRadius: 34,
            overflow: 'hidden',
            boxShadow: '0 30px 80px rgba(0,0,0,.65)',
            border: '6px solid #fff',
          }}
        >
          <Img src={staticFile('r0712/b4_card.png')} style={{width: '100%', display: 'block'}} />
        </div>
        <Slam
          delay={6}
          from={2.4}
          style={{position: 'absolute', top: 900, left: 150, width: 780, textAlign: 'center', transform: 'rotate(-11deg)'}}
        >
          <span
            style={{
              display: 'inline-block',
              fontFamily: ANTON,
              fontSize: 96,
              letterSpacing: 2,
              color: RED,
              border: `14px solid ${RED}`,
              borderRadius: 18,
              padding: '4px 34px 8px',
              background: 'rgba(255,255,255,.93)',
              textTransform: 'uppercase',
              boxShadow: '0 16px 50px rgba(0,0,0,.55)',
            }}
          >
            Konto komercyjne
          </span>
        </Slam>
      </AbsoluteFill>
      <Flash at={6} color={RED} max={0.5} len={6} />
    </AbsoluteFill>
  );
};

const Chip: React.FC<{n: number; delay: number}> = ({n, delay}) => {
  const s = useSlam(delay, 0.2);
  return (
    <div
      style={{
        ...s,
        width: 132,
        height: 132,
        borderRadius: 66,
        background: YEL,
        color: '#111',
        fontFamily: ANTON,
        fontSize: 92,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        boxShadow: '0 12px 34px rgba(0,0,0,.5)',
      }}
    >
      {n}
    </div>
  );
};

const B4Beat2: React.FC = () => {
  const f = useCurrentFrame();
  const dur = B4_T - B4_CUT;
  const punch = f >= 22 ? 1.06 : 1;
  return (
    <AbsoluteFill>
      <Bg src="r0712/b4.mp4" at={6.2} dur={dur} dim={0.6} zoom={[1.5, 1.35]} />
      <AbsoluteFill style={{transform: `scale(${punch})`}}>
        <Slam delay={0} from={1.6} style={{position: 'absolute', top: 300, left: 110, width: 860, textAlign: 'center'}}>
          <div style={{...strokeB, fontSize: 250, lineHeight: 1}}>
            <YBox rot={-3}>4</YBox>
          </div>
          <div style={{...strokeB, fontSize: 168, marginTop: 18}}>sygnały</div>
        </Slam>
        <div
          style={{
            position: 'absolute',
            top: 868,
            left: 190,
            width: 700,
            textAlign: 'center',
            fontFamily: INTER,
            fontWeight: 800,
            fontSize: 60,
            lineHeight: 1.2,
            color: '#fff',
            textShadow: '0 4px 18px rgba(0,0,0,.8)',
            opacity: interpolate(f, [4, 8], [0, 1], cl),
          }}
        >
          przez które automat
          <br />
          bierze Cię za <span style={{color: YEL}}>sklep</span>
        </div>
        <div style={{position: 'absolute', top: 1080, left: 220, width: 640, display: 'flex', justifyContent: 'center', gap: 34}}>
          {[1, 2, 3, 4].map((n, i) => (
            <Chip key={n} n={n} delay={8 + i * 5} />
          ))}
        </div>
      </AbsoluteFill>
      <Flash at={0} max={0.7} len={4} />
    </AbsoluteFill>
  );
};

export const R0712B4: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    <OffthreadVideo src={staticFile('r0712/b4.mp4')} />
    <Sequence durationInFrames={B4_CUT}>
      <B4Beat1 />
    </Sequence>
    <Sequence from={B4_CUT} durationInFrames={B4_T - B4_CUT}>
      <B4Beat2 />
    </Sequence>
    <Sequence from={B4_T} durationInFrames={6}>
      <Flash max={0.55} len={4} />
    </Sequence>
    <Sfx at={5} name="pop" vol={0.55} />
    <Sfx at={B4_CUT - 2} name="whoosh" vol={0.45} />
    {[0, 1, 2, 3].map((i) => (
      <Sfx key={i} at={B4_CUT + 8 + i * 5} name="tick" vol={0.5} />
    ))}
    <Sfx at={B4_T - 3} name="whoosh" vol={0.4} />
  </AbsoluteFill>
);

/* ───────────────────────── M6: 6 miesięcy ───────────────────────── */

const M6_T = 74;
const M6_CUT = 31;
const M6_ADD = 57 - M6_CUT;

const M6Beat1: React.FC = () => {
  const shake = useShake(9, 24, 9);
  return (
    <AbsoluteFill>
      <Bg src="r0712/m6.mp4" at={5.0} dur={M6_CUT} dim={0.6} />
      <AbsoluteFill style={{transform: shake}}>
        <div style={{position: 'absolute', top: 280, left: 110, width: 860, textAlign: 'center', ...strokeB, fontSize: 172}}>
          <Slam delay={-3} from={1.5}>
            <YBox bg={RED} color="#fff" rot={-2}>
              Ban?
            </YBox>
          </Slam>
          <div style={{marginTop: 26}}>Nie pisz</div>
          <div>odwołania</div>
          <Slam delay={9} from={2.2} style={{marginTop: 14}}>
            <YBox rot={-2.5}>od razu</YBox>
          </Slam>
        </div>
      </AbsoluteFill>
      <Flash at={9} color={RED} max={0.4} len={6} />
    </AbsoluteFill>
  );
};

const M6Beat2: React.FC = () => {
  const f = useCurrentFrame();
  const dur = M6_T - M6_CUT;
  const n = Math.min(6, 1 + Math.floor(f / 1.6));
  const punch = f >= M6_ADD ? 1.07 : 1;
  const strike = interpolate(f, [M6_ADD + 3, M6_ADD + 9], [0, 100], cl);
  const numS = useSlam(9, 1.5);
  return (
    <AbsoluteFill>
      <Bg src="r0712/m6.mp4" at={0.3} dur={dur} dim={0.6} zoom={[1.55, 1.35]} />
      <AbsoluteFill style={{transform: `scale(${punch})`, transformOrigin: '50% 45%'}}>
        <div
          style={{
            position: 'absolute',
            top: 270,
            left: 110,
            width: 860,
            textAlign: 'center',
            fontFamily: INTER,
            fontWeight: 800,
            fontSize: 58,
            color: '#fff',
            textShadow: '0 4px 18px rgba(0,0,0,.8)',
          }}
        >
          Na odwołanie masz
        </div>
        <div
          style={{
            position: 'absolute',
            top: 330,
            left: 110,
            width: 860,
            textAlign: 'center',
            ...strokeB,
            WebkitTextStroke: '16px #000',
            color: YEL,
            fontSize: 470,
            lineHeight: 1,
            ...(f >= 9 ? numS : {}),
          }}
        >
          {n}
        </div>
        <div style={{position: 'absolute', top: 800, left: 110, width: 860, textAlign: 'center', ...strokeB, fontSize: 164}}>
          miesięcy
        </div>
        {f >= M6_ADD ? (
          <Slam delay={M6_ADD} from={1.8} style={{position: 'absolute', top: 1030, left: 190, width: 700, textAlign: 'center'}}>
            <span style={{...strokeB, fontSize: 104, position: 'relative', display: 'inline-block'}}>
              a nie 1 wieczór
              <span
                style={{
                  position: 'absolute',
                  left: '30%',
                  top: '52%',
                  height: 14,
                  width: `${strike * 0.7}%`,
                  background: RED,
                  borderRadius: 7,
                  transform: 'rotate(-3deg)',
                  transformOrigin: 'left center',
                }}
              />
            </span>
          </Slam>
        ) : null}
      </AbsoluteFill>
      <Flash at={0} max={0.7} len={4} />
    </AbsoluteFill>
  );
};

export const R0712M6: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    <OffthreadVideo src={staticFile('r0712/m6.mp4')} />
    <Sequence durationInFrames={M6_CUT}>
      <M6Beat1 />
    </Sequence>
    <Sequence from={M6_CUT} durationInFrames={M6_T - M6_CUT}>
      <M6Beat2 />
    </Sequence>
    <Sequence from={M6_T} durationInFrames={6}>
      <Flash max={0.55} len={4} />
    </Sequence>
    <Sfx at={8} name="pop" vol={0.55} />
    <Sfx at={M6_CUT - 2} name="whoosh" vol={0.45} />
    {[0, 1, 2, 3, 4].map((i) => (
      <Sfx key={i} at={M6_CUT + Math.round(i * 1.6)} name="tick" vol={0.4} />
    ))}
    <Sfx at={M6_CUT + 9} name="pop" vol={0.6} />
    <Sfx at={M6_CUT + M6_ADD} name="pop" vol={0.45} />
    <Sfx at={M6_T - 3} name="whoosh" vol={0.4} />
  </AbsoluteFill>
);

/* ───────────────────────── Karton: pusty karton (styl A) ───────────────────────── */

const K_T = 104;
const K_CUT = 52;

const EmptyBox: React.FC<{size?: number}> = ({size = 360}) => (
  <svg width={size} height={size} viewBox="0 0 200 200" fill="none" stroke="#fff" strokeWidth={7} strokeLinejoin="round" strokeLinecap="round">
    <path d="M30 78 L100 108 L170 78 L170 150 L100 182 L30 150 Z" fill="rgba(255,255,255,.08)" />
    <path d="M100 108 L100 182" />
    <path d="M30 78 L100 50 L170 78" />
    <path d="M30 78 L8 52 L78 24 L100 50" />
    <path d="M170 78 L192 52 L122 24 L100 50" />
    <path d="M62 96 L138 96" stroke={CORAL} strokeDasharray="2 14" strokeWidth={6} />
  </svg>
);

const KBeat1: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const drop = spring({frame: f - 16, fps, config: {damping: 9, stiffness: 170, mass: 0.7}});
  const shake = useShake(35, 18, 8);
  return (
    <AbsoluteFill>
      <Bg src="r0712/karton.mp4" at={5.6} dur={K_CUT} dim={0.6} blur={22} />
      <AbsoluteFill style={{transform: shake}}>
        <div
          style={{
            position: 'absolute',
            top: 300,
            left: 120,
            fontFamily: INTER,
            fontWeight: 700,
            fontSize: 50,
            color: 'rgba(255,255,255,.8)',
            textShadow: '0 3px 14px rgba(0,0,0,.7)',
          }}
        >
          Kupujący napisał:
        </div>
        <Slam
          delay={-4}
          from={0.8}
          style={{
            position: 'absolute',
            top: 392,
            left: 120,
            width: 760,
            transformOrigin: '0% 100%',
            background: 'rgba(255,255,255,.97)',
            color: '#111',
            borderRadius: '48px 48px 48px 12px',
            padding: '40px 50px 46px',
            fontFamily: INTER,
            fontWeight: 800,
            fontSize: 96,
            lineHeight: 1.1,
            letterSpacing: -2,
            boxShadow: '0 30px 80px rgba(0,0,0,.55)',
          }}
        >
          „Dostałem
          <br />
          <span style={{color: '#E5352B'}}>pusty karton</span>.”
        </Slam>
        <div
          style={{
            position: 'absolute',
            top: 790,
            left: 250,
            width: 460,
            opacity: f < 16 ? 0 : 1,
            transform: `translateY(${interpolate(drop, [0, 1], [-520, 0])}px) rotate(${interpolate(drop, [0, 1], [-18, -4])}deg)`,
            filter: 'drop-shadow(0 24px 40px rgba(0,0,0,.6))',
          }}
        >
          <EmptyBox size={460} />
        </div>
      </AbsoluteFill>
      <Flash at={35} color={CORAL} max={0.3} len={6} />
    </AbsoluteFill>
  );
};

const Pill: React.FC<{delay: number; top: number; children: React.ReactNode}> = ({delay, top, children}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = spring({frame: f - delay, fps, config: {damping: 15, stiffness: 220, mass: 0.6}});
  return (
    <div
      style={{
        position: 'absolute',
        top,
        left: 120,
        opacity: f < delay ? 0 : 1,
        transform: `translateX(${interpolate(p, [0, 1], [-500, 0])}px)`,
        display: 'flex',
        alignItems: 'center',
        gap: 26,
        padding: '22px 40px 22px 26px',
        borderRadius: 40,
        background: 'rgba(20,20,22,.72)',
        border: '2px solid rgba(255,255,255,.22)',
        fontFamily: INTER,
        fontWeight: 800,
        fontSize: 66,
        color: '#fff',
        boxShadow: '0 18px 50px rgba(0,0,0,.5)',
      }}
    >
      <span
        style={{
          width: 74,
          height: 74,
          borderRadius: 37,
          background: '#E5352B',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontSize: 54,
          fontWeight: 900,
          lineHeight: 1,
        }}
      >
        ✕
      </span>
      {children}
    </div>
  );
};

const KBeat2: React.FC = () => {
  const f = useCurrentFrame();
  const dur = K_T - K_CUT;
  const punch = f >= 18 ? 1.05 : 1;
  return (
    <AbsoluteFill>
      <Bg src="r0712/karton.mp4" at={9.5} dur={dur} dim={0.6} blur={22} zoom={[1.55, 1.38]} />
      <AbsoluteFill style={{transform: `scale(${punch})`, transformOrigin: '30% 40%'}}>
        <Slam
          delay={0}
          from={1.5}
          style={{
            position: 'absolute',
            top: 290,
            left: 120,
            width: 820,
            transformOrigin: '0% 50%',
            fontFamily: INTER,
            fontWeight: 900,
            letterSpacing: -3,
            lineHeight: 1.02,
            color: '#fff',
            textShadow: '0 6px 30px rgba(0,0,0,.7)',
          }}
        >
          <div style={{fontSize: 104}}>A Vinted</div>
          <div style={{fontSize: 168, color: CORAL}}>oddał mu</div>
          <div style={{fontSize: 132}}>pieniądze.</div>
        </Slam>
        <div
          style={{
            position: 'absolute',
            top: 800,
            left: 124,
            fontFamily: INTER,
            fontWeight: 700,
            fontSize: 48,
            color: 'rgba(255,255,255,.8)',
            opacity: interpolate(f, [16, 20], [0, 1], cl),
            textShadow: '0 3px 14px rgba(0,0,0,.7)',
          }}
        >
          A ja zostałem:
        </div>
        <Pill delay={18} top={880}>
          bez rzeczy
        </Pill>
        <Pill delay={27} top={1030}>
          bez pieniędzy
        </Pill>
      </AbsoluteFill>
      <Flash at={0} max={0.7} len={4} />
    </AbsoluteFill>
  );
};

export const R0712Karton: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    <OffthreadVideo src={staticFile('r0712/karton.mp4')} />
    <Sequence durationInFrames={K_CUT}>
      <KBeat1 />
    </Sequence>
    <Sequence from={K_CUT} durationInFrames={K_T - K_CUT}>
      <KBeat2 />
    </Sequence>
    <Sequence from={K_T} durationInFrames={6}>
      <Flash max={0.5} len={4} />
    </Sequence>
    <Sfx at={0} name="pop" vol={0.45} />
    <Sfx at={22} name="pop" vol={0.5} />
    <Sfx at={K_CUT - 2} name="whoosh" vol={0.45} />
    <Sfx at={K_CUT + 18} name="tick" vol={0.5} />
    <Sfx at={K_CUT + 27} name="tick" vol={0.5} />
    <Sfx at={K_T - 3} name="whoosh" vol={0.4} />
  </AbsoluteFill>
);
