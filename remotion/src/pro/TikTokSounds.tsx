import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, Flash, Grain, LightLeak, Shot, Vignette, asset, clamp, easeOut, vid} from './common';

/**
 * Three reels cut to sounds lifted from the TikToks the user sent
 * (AUDIO/tt_auto.wav, tt_run.wav, tt_edit.wav). 30 fps.
 */
export const TT_FPS = 30;
const f = (s: number) => Math.round(s * TT_FPS);

const GRIT = 'contrast(1.28) saturate(0.4) brightness(0.8)';
const NIGHT = 'contrast(1.12) saturate(0.85) brightness(0.8)';
const WARM = 'contrast(1.1) saturate(1.15) brightness(0.92) sepia(0.15)';

/** Hard cut with a zoom punch + micro shake that decays. */
const Cut: React.FC<{src: string; from: number; to: number; at: number; pos?: string; filter: string; rate?: number; zoom?: [number, number]; punch?: number}> = ({src, from, to, at, pos = '50% 50%', filter, rate = 1, zoom = [1.08, 1.16], punch = 0.16}) => {
  const frame = useCurrentFrame();
  if (frame < from || frame >= to) return null;
  const l = frame - from;
  const p = interpolate(l, [0, 7], [1, 0], {...clamp, easing: easeOut});
  const scale = interpolate(frame, [from, to], zoom) + p * punch;
  return (
    <AbsoluteFill style={{transform: `translate(${Math.sin(l * 2.4) * p * 10}px, ${Math.cos(l * 3.1) * p * 10}px) scale(${scale})`, filter: `${filter} blur(${p * 7}px)`}}>
      <OffthreadVideo src={vid(src)} muted startFrom={Math.round(at * TT_FPS)} playbackRate={rate} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos}} />
    </AbsoluteFill>
  );
};

export const Line: React.FC<{text: string; from: number; to: number; top: number; size?: number; weight?: number; spacing?: number; color?: string; italic?: boolean; punch?: boolean}> = ({text, from, to, top, size = 64, weight = 500, spacing = 0, color = '#fff', italic, punch}) => {
  const frame = useCurrentFrame();
  if (frame < from || frame > to) return null;
  const a = interpolate(frame, [from, from + (punch ? 5 : 9)], [0, 1], {...clamp, easing: easeOut});
  const o = interpolate(frame, [to - 4, to], [1, 0], clamp);
  return (
    <div
      style={{
        position: 'absolute',
        top,
        left: 60,
        right: 60,
        textAlign: 'center',
        fontFamily: FONT,
        fontSize: size,
        fontWeight: weight,
        fontStyle: italic ? 'italic' : 'normal',
        letterSpacing: spacing,
        lineHeight: 1.05,
        color,
        opacity: a * o,
        transform: punch ? `scale(${1.35 - a * 0.35})` : `translateY(${(1 - a) * 26}px)`,
        filter: `blur(${(1 - a) * 8}px)`,
        textShadow: '0 4px 40px rgba(0,0,0,0.8), 0 1px 4px rgba(0,0,0,0.6)',
      }}
    >
      {text}
    </div>
  );
};

export const Scrim: React.FC = () => (
  <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.4) 0%, rgba(0,0,0,0.05) 30%, rgba(0,0,0,0.3) 60%, rgba(0,0,0,0.62) 100%)'}} />
);

/* =====================================================================
 * A – "24 godziny" (sound: tt_auto, drop at 3.32 s, pulse every 0.519 s)
 * ===================================================================== */
export const DOBA_DURATION = f(12.0);
const A_DROP = 3.32;
const A_K = 0.519;
const ak = (i: number) => f(A_DROP + i * A_K);
type Slice = {label: string; hours: number; src: string; at: number; pos?: string};
const SLICES: Slice[] = [
  {label: 'SEN', hours: 8, src: 'waking', at: 0.5},
  {label: 'PRACA', hours: 8, src: 'keyboard_v', at: 0.5},
  {label: 'TELEFON', hours: 3, src: 'phone_hands', at: 1.5},
  {label: 'DOJAZDY', hours: 1.5, src: 'timelapse', at: 1},
  {label: 'OBOWIĄZKI', hours: 2, src: 'rain_traffic', at: 1.5},
];
const fmtH = (h: number) => `${String(h).replace('.', ',')} h`;

const DayRing: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < ak(0)) return null;
  const R = 210;
  const C = 2 * Math.PI * R;
  let acc = 0;
  const idx = Math.min(5, Math.floor((frame / TT_FPS - A_DROP) / (2 * A_K) + 1e-6));
  const leftOn = frame >= ak(10);
  return (
    <div style={{position: 'absolute', top: 330, left: '50%', marginLeft: -260, width: 520, height: 520}}>
      <svg width={520} height={520} style={{filter: 'drop-shadow(0 6px 30px rgba(0,0,0,0.6))'}}>
        <circle cx={260} cy={260} r={R} fill="rgba(0,0,0,0.35)" stroke="rgba(255,255,255,0.18)" strokeWidth={34} />
        {SLICES.map((s, i) => {
          const start = acc;
          acc += s.hours;
          if (i > idx) return null;
          const g = interpolate(frame, [ak(i * 2), ak(i * 2) + 8], [0, 1], {...clamp, easing: easeOut});
          const len = (s.hours / 24) * C * g;
          return (
            <circle
              key={i}
              cx={260}
              cy={260}
              r={R}
              fill="none"
              stroke={i === idx && !leftOn ? '#fff' : 'rgba(255,255,255,0.5)'}
              strokeWidth={34}
              strokeDasharray={`${Math.max(0, len - 6)} ${C}`}
              strokeDashoffset={-(start / 24) * C}
              transform="rotate(-90 260 260)"
            />
          );
        })}
        {leftOn ? (
          <circle
            cx={260}
            cy={260}
            r={R}
            fill="none"
            stroke="#ff7a3c"
            strokeWidth={42}
            strokeDasharray={`${(1.5 / 24) * C * interpolate(frame, [ak(10), ak(10) + 8], [0, 1], {...clamp, easing: easeOut})} ${C}`}
            strokeDashoffset={-(22.5 / 24) * C}
            transform="rotate(-90 260 260)"
            style={{filter: 'drop-shadow(0 0 16px rgba(255,122,60,0.9))'}}
          />
        ) : null}
      </svg>
      <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT, color: '#fff', fontWeight: 300, fontSize: 96, letterSpacing: -3}}>24 h</div>
    </div>
  );
};

export const Doba24: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const fade = interpolate(frame, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  // hook clock: 23:59:5x ticking
  const sec = 56 + Math.floor(frame / TT_FPS);
  const tick = interpolate(frame % TT_FPS, [0, 6], [1.06, 1], clamp);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: fade}}>
        {frame < ak(0) ? (
          <AbsoluteFill style={{filter: 'blur(14px) brightness(0.55) saturate(0.7)', transform: `scale(${interpolate(frame, [0, ak(0)], [1.3, 1.15])})`}}>
            <OffthreadVideo src={vid('city_neon')} muted startFrom={30} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '30% 50%'}} />
          </AbsoluteFill>
        ) : null}
        {SLICES.map((s, i) => (
          <Cut key={i} src={s.src} at={s.at} pos={s.pos} from={ak(i * 2)} to={ak(i * 2 + 2)} filter={GRIT} />
        ))}
        <Cut src="sunrise" at={1} pos="56% 50%" from={ak(10)} to={ak(12)} filter={WARM} punch={0.22} />
        <Cut src="run_back" at={1.5} from={ak(12)} to={durationInFrames} filter={WARM} zoom={[1.08, 1.22]} punch={0.22} />
        <Scrim />
        <Vignette strength={0.7} />

        {/* hook */}
        {frame < ak(0) ? (
          <AbsoluteFill style={{alignItems: 'center', fontFamily: FONT, color: '#fff'}}>
            <div style={{position: 'absolute', top: 640, fontWeight: 200, fontSize: 210, letterSpacing: -8, fontVariantNumeric: 'tabular-nums', transform: `scale(${tick})`, textShadow: '0 0 70px rgba(150,180,255,0.5)'}}>
              23:59:{String(Math.min(59, sec)).padStart(2, '0')}
            </div>
          </AbsoluteFill>
        ) : null}
        <Line text="Każdy dostaje tyle samo." from={5} to={ak(0) - 2} top={930} size={74} weight={700} spacing={-2} />
        <Line text="Gdzie znika Twoja doba?" from={f(1.5)} to={ak(0) - 2} top={1040} size={58} weight={400} italic />

        <DayRing />
        {SLICES.map((s, i) => (
          <React.Fragment key={i}>
            <Line text={s.label} from={ak(i * 2)} to={ak(i * 2 + 2) - 1} top={980} size={150} weight={800} spacing={-5} punch />
            <Line text={fmtH(s.hours)} from={ak(i * 2) + 3} to={ak(i * 2 + 2) - 1} top={1150} size={110} weight={300} />
          </React.Fragment>
        ))}
        <Line text="ZOSTAJE" from={ak(10)} to={ak(12) - 1} top={980} size={150} weight={800} spacing={-5} punch />
        <Line text="1,5 h" from={ak(10) + 3} to={ak(12) - 1} top={1150} size={130} weight={800} color="#ff7a3c" />
        <Line text="Na co je wydajesz?" from={ak(12)} to={durationInFrames} top={980} size={112} weight={800} spacing={-4} punch />
        <Line text="Napisz w komentarzu" from={ak(13)} to={durationInFrames} top={1240} size={54} weight={400} italic />

        <Flash at={ak(0)} strength={0.8} len={9} />
        <Flash at={ak(10)} strength={0.5} len={7} />
        <Flash at={ak(12)} strength={0.5} len={7} />
        <Grain opacity={0.12} />
      </AbsoluteFill>
      <Audio src={asset('AUDIO/tt_auto.wav')} volume={(fr) => interpolate(fr, [durationInFrames - 6, durationInFrames], [1, 0], clamp)} />
    </AbsoluteFill>
  );
};

/* =====================================================================
 * B – "5:00" (sound: tt_run; phrases at 5.17 / 9.37 / 13.64, beat from 17.064 every 0.528 s)
 * ===================================================================== */
export const PIATA_DURATION = f(21.6);
const B_BEAT = 17.064;
const B_K = 0.528;
const bk = (i: number) => f(B_BEAT + i * B_K);
const B_CUTS: {src: string; at: number; pos?: string}[] = [
  {src: 'legs', at: 0.6},
  {src: 'jogger', at: 0.4, pos: '55% 50%'},
  {src: 'steps', at: 2.0},
  {src: 'start', at: 6.75, pos: '52% 50%'},
  {src: 'legs', at: 3.2},
  {src: 'jogger', at: 3.0, pos: '65% 50%'},
];

export const Piata: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const fade = interpolate(frame, [durationInFrames - 10, durationInFrames], [1, 0], clamp);
  const clockOut = interpolate(frame, [f(4.6), f(5.1)], [1, 0], clamp);
  const colon = Math.floor(frame / 15) % 2 === 0 ? 1 : 0.3;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: fade}}>
        <Shot src={vid('city_neon')} from={0} to={f(5.17) + 7} startAt={0.5} zoom={[1.25, 1.1]} pos="30% 50%" filter={`${NIGHT} brightness(0.7) blur(7px)`} hard />
        <Shot src={vid('waking')} from={f(5.17)} to={f(9.37) + 7} startAt={0.5} zoom={[1.08, 1.16]} filter="contrast(1.05) saturate(0.55) brightness(0.72)" />
        <Shot src={vid('steps')} from={f(9.37)} to={f(13.64) + 7} startAt={0.5} zoom={[1.1, 1.2]} filter="contrast(1.15) brightness(0.7)" />
        <Shot src={vid('rain_traffic')} from={f(13.64)} to={bk(0)} startAt={3} zoom={[1.2, 1.08]} filter={NIGHT} />
        {B_CUTS.map((c, i) => (
          <Cut key={i} src={c.src} at={c.at} pos={c.pos} from={bk(i)} to={bk(i + 1)} filter={WARM} />
        ))}
        <Cut src="sunrays" at={1} from={bk(6)} to={durationInFrames} filter={WARM} zoom={[1.06, 1.22]} punch={0.2} />
        <LightLeak at={f(9.37)} len={14} color="150,170,255" />
        <LightLeak at={bk(6)} len={14} />
        <Scrim />
        <Vignette strength={0.65} />

        {/* hook clock */}
        <AbsoluteFill style={{alignItems: 'center', fontFamily: FONT, color: '#fff', opacity: clockOut}}>
          <div style={{position: 'absolute', top: 560, fontWeight: 200, fontSize: 380, letterSpacing: -16, lineHeight: 1, textShadow: '0 0 80px rgba(150,180,255,0.55)', transform: `scale(${interpolate(frame, [0, f(5.1)], [1, 1.08])})`}}>
            5<span style={{opacity: colon}}>:</span>00
          </div>
        </AbsoluteFill>
        <Line text="Miasto jeszcze śpi." from={f(0.9)} to={f(5.0)} top={1010} size={76} weight={400} italic />
        <Line text="Nie masz ochoty." from={f(5.17) + 2} to={f(9.2)} top={1080} size={104} weight={800} spacing={-3} />
        <Line text="Nikt by nie zauważył, gdybyś został." from={f(6.9)} to={f(9.2)} top={1220} size={52} weight={400} italic />
        <Line text="A i tak wychodzisz." from={f(9.37) + 2} to={f(13.45)} top={1080} size={104} weight={800} spacing={-3} />
        <Line text="Ulice są puste." from={f(13.64) + 2} to={bk(0) - 2} top={1080} size={112} weight={800} spacing={-4} />
        <Line text="To tutaj biegniesz." from={f(15.2)} to={bk(0) - 2} top={1220} size={60} weight={400} italic />
        <Line text="TU" from={bk(0)} to={bk(2) - 1} top={1040} size={230} weight={800} spacing={-8} punch />
        <Line text="WYGRYWASZ" from={bk(2)} to={bk(4) - 1} top={1070} size={150} weight={800} spacing={-5} punch />
        <Line text="DZIEŃ." from={bk(4)} to={bk(6) - 1} top={1040} size={230} weight={800} spacing={-8} punch />
        <Line text="Zanim inni wstaną." from={bk(6) + 1} to={durationInFrames} top={860} size={116} weight={800} spacing={-4} />
        <Line text="O której Ty zaczynasz? Napisz" from={bk(7)} to={durationInFrames} top={1150} size={54} weight={400} italic />

        <Flash at={bk(0)} strength={0.7} len={9} />
        <Grain opacity={0.11} />
      </AbsoluteFill>
      <Audio src={asset('AUDIO/tt_run.wav')} volume={(fr) => interpolate(fr, [0, 4, durationInFrames - 14, durationInFrames], [0, 1, 1, 0], clamp)} />
    </AbsoluteFill>
  );
};

/* =====================================================================
 * C – "System" (sound: tt_edit; swell at ~1.1 s, hits from 1.94 s every 0.731 s)
 * ===================================================================== */
export const SYSTEM_DURATION = f(12.4);
const C_HIT = 1.94;
const C_K = 0.731;
const ck = (i: number) => f(C_HIT + i * C_K);
type Hit = {text: string; src: string; at: number; pos?: string; accent?: boolean; size?: number};
const HITS: Hit[] = [
  {text: 'NIE', src: 'boxer', at: 1.0, pos: '62% 50%'},
  {text: 'CZEKAJ', src: 'face', at: 1.0, pos: '45% 50%'},
  {text: 'NA', src: 'bike', at: 0.5, pos: '60% 50%'},
  {text: 'MOTYWACJĘ.', src: 'boxer_f', at: 0.8, pos: '38% 50%', size: 140},
  {text: 'ZBUDUJ', src: 'keyboard_v', at: 0.5, accent: true},
  {text: 'SYSTEM.', src: 'study', at: 1.0, pos: '45% 50%', accent: true},
  {text: 'Ta sama godzina.', src: 'timelapse', at: 1.0, size: 104},
  {text: 'To samo miejsce.', src: 'legs', at: 0.6, size: 104},
  {text: 'Jeden mały krok.', src: 'steps', at: 1.0, size: 104},
  {text: 'Codziennie.', src: 'rock', at: 1.0, pos: '40% 50%', size: 150},
];

export const SystemReel: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const fade = interpolate(frame, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  // hook: the word "Motywacja" dissolves during the swell
  const swell = interpolate(frame, [f(0.95), ck(0)], [0, 1], clamp);
  const typed = 'Motywacja'.slice(0, Math.max(1, Math.round(interpolate(frame, [0, f(0.7)], [1, 9], clamp))));
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: fade}}>
        {HITS.map((h, i) => (
          <Cut key={i} src={h.src} at={h.at} pos={h.pos} from={ck(i)} to={ck(i + 1)} filter={GRIT} rate={1.5} punch={0.2} />
        ))}
        <Cut src="climb" at={12.2} pos="38% 50%" from={ck(10)} to={durationInFrames} filter={WARM} zoom={[1.18, 1.05]} punch={0.22} />
        <Scrim />
        <Vignette strength={0.75} />

        {frame < ck(0) ? (
          <AbsoluteFill style={{filter: 'blur(16px) brightness(0.38) saturate(0.4)', transform: `scale(${interpolate(frame, [0, ck(0)], [1.35, 1.2])})`}}>
            <OffthreadVideo src={vid('boxer')} muted startFrom={90} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '62% 50%'}} />
          </AbsoluteFill>
        ) : null}
        {frame < ck(0) ? (
          <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', fontFamily: FONT, color: '#fff'}}>
            <div
              style={{
                fontSize: 150,
                fontWeight: 800,
                letterSpacing: -5 + swell * 60,
                opacity: 1 - swell * 0.9,
                filter: `blur(${swell * 22}px)`,
                transform: `scale(${1 + swell * 0.5})`,
                marginTop: -60,
              }}
            >
              {typed}
              <span style={{opacity: Math.floor(frame / 8) % 2 ? 0 : 1, fontWeight: 200}}>|</span>
            </div>
            <div style={{position: 'absolute', top: 1090, fontSize: 56, fontWeight: 400, fontStyle: 'italic', opacity: interpolate(frame, [f(0.45), f(0.75), f(1.0), f(1.3)], [0, 1, 1, 0], clamp)}}>znika po trzech dniach.</div>
          </AbsoluteFill>
        ) : null}

        {HITS.map((h, i) => (
          <Line key={i} text={h.text} from={ck(i)} to={ck(i + 1) - 1} top={h.size && h.size < 120 ? 900 : 860} size={h.size ?? 210} weight={800} spacing={-6} color={h.accent ? '#ff5a3c' : '#fff'} punch />
        ))}
        <Line text="Motywacja przyjdzie" from={ck(10)} to={durationInFrames} top={800} size={84} weight={800} spacing={-3} punch />
        <Line text="po drodze." from={ck(11)} to={durationInFrames} top={900} size={150} weight={800} spacing={-5} color="#ff5a3c" punch />
        <Line text="Zapisz na gorszy dzień." from={ck(12)} to={durationInFrames} top={1200} size={54} weight={400} italic />

        <Flash at={ck(0)} strength={0.85} len={9} />
        <Flash at={ck(4)} strength={0.5} len={7} />
        <Flash at={ck(10)} strength={0.6} len={8} />
        <Grain opacity={0.13} />
      </AbsoluteFill>
      <Audio src={asset('AUDIO/tt_edit.wav')} volume={(fr) => interpolate(fr, [durationInFrames - 10, durationInFrames], [1, 0], clamp)} />
    </AbsoluteFill>
  );
};
