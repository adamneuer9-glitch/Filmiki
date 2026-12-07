import React from 'react';
import {AbsoluteFill, Audio, Easing, OffthreadVideo, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, Flash, Grain, Vignette, asset, clamp, easeOut, vid} from './common';
import {Line, Scrim} from './TikTokSounds';

/**
 * "Gym" cuts – the three TikTok-sound reels re-edited on hard-training footage
 * (boxing ring, barbell, ropes, pull-ups). One unified dark grade, transitions
 * driven by the beat: whip pans, zoom-throughs and punch cuts. 30 fps.
 */
export const GYM_FPS = 30;
const f = (s: number) => Math.round(s * GYM_FPS);

const GRADE = 'grayscale(0.78) sepia(0.16) contrast(1.3) brightness(0.96)';
const DARK = 'grayscale(0.8) sepia(0.16) contrast(1.12) brightness(1.6)';
const DARK2 = 'grayscale(0.8) sepia(0.16) contrast(1.1) brightness(2.3)';
const MID = 'grayscale(0.75) sepia(0.16) contrast(1.2) brightness(1.3)';
const ACCENT = '#ff4a2e';
const easeIn = Easing.bezier(0.7, 0, 0.84, 0);

type Tr = 'punch' | 'whipL' | 'whipR' | 'whipU' | 'zoom' | 'cut';
type Clip = {src: string; at: number; from: number; pos?: string; rate?: number; tr?: Tr; zoom?: [number, number]; filter?: string};

const TR_LEN = 6;

/** A run of clips; each one enters with its own transition, the outgoing clip reacts to it. */
const Seq: React.FC<{clips: Clip[]; end: number}> = ({clips, end}) => {
  const frame = useCurrentFrame();
  return (
    <>
      {clips.map((c, i) => {
        const next = clips[i + 1];
        const to = next ? next.from : end;
        const nextTr = next?.tr ?? 'punch';
        const tr = c.tr ?? 'punch';
        const isWhipOut = nextTr.startsWith('whip');
        const visibleTo = isWhipOut ? to + TR_LEN : to;
        if (frame < c.from || frame >= visibleTo) return null;
        const l = frame - c.from;
        const p = i === 0 && c.from === 0 ? 1 : interpolate(l, [0, TR_LEN], [0, 1], {...clamp, easing: easeOut});
        const zoom = c.zoom ?? [1.08, 1.17];
        let scale = interpolate(frame, [c.from, to], zoom, clamp);
        let tx = 0;
        let ty = 0;
        let blur = 0;
        let sx = 1;
        // --- enter
        if (tr === 'punch') {
          scale += (1 - p) * 0.2;
          tx += Math.sin(l * 2.4) * (1 - p) * 12;
          ty += Math.cos(l * 3.1) * (1 - p) * 12;
          blur += (1 - p) * 7;
        } else if (tr === 'zoom') {
          scale *= 1 + (1 - p) * 0.55;
          blur += (1 - p) * 14;
        } else if (tr === 'whipL' || tr === 'whipR') {
          tx += (tr === 'whipL' ? 1 : -1) * (1 - p) * 1080;
          blur += Math.sin(Math.PI * p) * 16;
          sx += Math.sin(Math.PI * p) * 0.12;
        } else if (tr === 'whipU') {
          ty += (1 - p) * 1920;
          blur += Math.sin(Math.PI * p) * 16;
        }
        // --- leave
        if (next) {
          if (nextTr === 'zoom') {
            const q = interpolate(frame, [to - 5, to], [0, 1], {...clamp, easing: easeIn});
            scale *= 1 + q * 0.4;
            blur += q * 12;
          } else if (isWhipOut && frame >= to) {
            const q = interpolate(frame - to, [0, TR_LEN], [0, 1], {...clamp, easing: easeOut});
            if (nextTr === 'whipL') tx -= q * 1080;
            if (nextTr === 'whipR') tx += q * 1080;
            if (nextTr === 'whipU') ty -= q * 1920;
            blur += Math.sin(Math.PI * q) * 16;
          }
        }
        return (
          <AbsoluteFill key={i} style={{transform: `translate(${tx}px, ${ty}px) scale(${scale * sx}, ${scale})`, filter: `${c.filter ?? GRADE} blur(${blur}px)`}}>
            <OffthreadVideo src={vid(c.src)} muted startFrom={Math.round(c.at * GYM_FPS)} playbackRate={c.rate ?? 1} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: c.pos ?? '50% 50%'}} />
          </AbsoluteFill>
        );
      })}
    </>
  );
};

/** Big word slammed on the beat, with a chromatic split that settles. */
const Hit: React.FC<{text: string; from: number; to: number; top?: number; size?: number; color?: string; sub?: string; subSize?: number; subBold?: boolean}> = ({text, from, to, top = 850, size = 210, color = '#fff', sub, subSize = 64, subBold}) => {
  const frame = useCurrentFrame();
  if (frame < from || frame >= to) return null;
  const a = interpolate(frame, [from, from + 5], [0, 1], {...clamp, easing: easeOut});
  const d = (1 - a) * 22 + 2;
  return (
    <div style={{position: 'absolute', top, left: 40, right: 40, textAlign: 'center', fontFamily: FONT, color}}>
      <div
        style={{
          fontSize: size,
          fontWeight: 800,
          letterSpacing: -size * 0.03,
          lineHeight: 1,
          transform: `scale(${1.45 - a * 0.45})`,
          opacity: Math.min(1, a * 1.6),
          textShadow: `${d}px 0 rgba(255,30,60,0.75), ${-d}px 0 rgba(0,210,255,0.75), 0 6px 50px rgba(0,0,0,0.85)`,
          whiteSpace: 'nowrap',
        }}
      >
        {text}
      </div>
      {sub ? (
        <div style={{marginTop: 26, fontSize: subSize, fontWeight: subBold ? 800 : 400, fontStyle: subBold ? 'normal' : 'italic', letterSpacing: subBold ? -2 : 0, lineHeight: 1.05, opacity: interpolate(frame, [from + 2, from + 7], [0, 1], clamp), textShadow: '0 4px 30px rgba(0,0,0,0.9)', color: '#fff'}}>{sub}</div>
      ) : null}
    </div>
  );
};

/** Whole-frame bump on every beat. */
const usePulse = (beats: number[], amount = 0.03) => {
  const frame = useCurrentFrame();
  let last = -999;
  for (const b of beats) if (b <= frame) last = b;
  return 1 + amount * interpolate(frame - last, [0, 7], [1, 0], {...clamp, easing: easeOut});
};

const Bars: React.FC<{progress: number}> = ({progress}) => (
  <div style={{position: 'absolute', left: 60, right: 60, bottom: 250, height: 4, background: 'rgba(255,255,255,0.18)', borderRadius: 2}}>
    <div style={{width: `${progress * 100}%`, height: '100%', background: ACCENT, borderRadius: 2, boxShadow: `0 0 14px ${ACCENT}`}} />
  </div>
);

/* =====================================================================
 * A – "Nie mam czasu" (sound: tt_auto, drop at 3.32 s, pulse every 0.519 s)
 * ===================================================================== */
export const GYM_A_DURATION = f(12.0);
const A_DROP = 3.32;
const A_K = 0.519;
const ak = (i: number) => f(A_DROP + i * A_K);
const A_CLIPS: Clip[] = [
  {src: 'g_pushup_sil', at: 0.2, from: 0, pos: '37% 50%', zoom: [1.3, 1.1], filter: 'sepia(0.1) contrast(1.25) brightness(0.9) saturate(0.9)'},
  {src: 'g_tired', at: 1.0, from: ak(0), pos: '45% 50%', tr: 'punch', filter: DARK},
  {src: 'g_bar_blue', at: 0.6, from: ak(2), pos: '47% 50%', tr: 'whipL', filter: DARK},
  {src: 'g_climb_neon', at: 2.2, from: ak(4), pos: '50% 50%', tr: 'whipU', filter: DARK2},
  {src: 'g_kettle', at: 1.2, from: ak(6), pos: '47% 50%', tr: 'zoom'},
  {src: 'g_drop_blue', at: 1.4, from: ak(8), pos: '42% 50%', tr: 'punch', filter: DARK},
  {src: 'g_pullup', at: 1.6, from: ak(10), pos: '43% 50%', tr: 'whipR'},
  {src: 'g_ropes', at: 0.6, from: ak(12), pos: '48% 50%', tr: 'zoom', zoom: [1.08, 1.24]},
];
type Slice = {hours: number; from: number; color: string; glow?: boolean};
const A_SLICES: Slice[] = [
  {hours: 8, from: ak(0), color: 'rgba(255,255,255,0.55)'},
  {hours: 8, from: ak(2), color: 'rgba(255,255,255,0.55)'},
  {hours: 7, from: ak(4), color: '#fff'},
  {hours: 1, from: ak(6), color: ACCENT, glow: true},
];

const Ring: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < ak(0) || frame >= ak(10)) return null;
  const R = 150;
  const C = 2 * Math.PI * R;
  let acc = 0;
  const a = interpolate(frame, [ak(0), ak(0) + 6], [0, 1], {...clamp, easing: easeOut});
  return (
    <div style={{position: 'absolute', top: 400, left: '50%', marginLeft: -190, width: 380, height: 380, opacity: a, transform: `scale(${1.3 - a * 0.3})`}}>
      <svg width={380} height={380} style={{filter: 'drop-shadow(0 6px 30px rgba(0,0,0,0.7))'}}>
        <circle cx={190} cy={190} r={R} fill="rgba(0,0,0,0.4)" stroke="rgba(255,255,255,0.16)" strokeWidth={30} />
        {A_SLICES.map((s, i) => {
          const start = acc;
          acc += s.hours;
          if (frame < s.from) return null;
          const g = interpolate(frame, [s.from, s.from + 8], [0, 1], {...clamp, easing: easeOut});
          return (
            <circle
              key={i}
              cx={190}
              cy={190}
              r={R}
              fill="none"
              stroke={s.color}
              strokeWidth={s.glow ? 40 : 30}
              strokeDasharray={`${Math.max(0, (s.hours / 24) * C * g - 5)} ${C}`}
              strokeDashoffset={-(start / 24) * C}
              transform="rotate(-90 190 190)"
              style={s.glow ? {filter: `drop-shadow(0 0 14px ${ACCENT})`} : undefined}
            />
          );
        })}
      </svg>
      <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT, color: '#fff', fontWeight: 300, fontSize: 76, letterSpacing: -2}}>24 h</div>
    </div>
  );
};

export const GymCzas: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const fade = interpolate(frame, [durationInFrames - 7, durationInFrames], [1, 0], clamp);
  const pulse = usePulse(Array.from({length: 18}, (_, i) => ak(i)), 0.028);
  const hookOut = interpolate(frame, [ak(0) - 4, ak(0)], [1, 0], clamp);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: fade}}>
        <AbsoluteFill style={{transform: `scale(${pulse})`}}>
          <Seq clips={A_CLIPS} end={durationInFrames} />
        </AbsoluteFill>
        <Scrim />
        <Vignette strength={0.62} />

        {/* hook – on screen from frame 0 */}
        <AbsoluteFill style={{opacity: hookOut, fontFamily: FONT, color: '#fff', textAlign: 'center'}}>
          <div style={{position: 'absolute', top: 700, left: 50, right: 50, fontSize: 118, fontWeight: 800, letterSpacing: -4, lineHeight: 1.02, textShadow: '0 6px 50px rgba(0,0,0,0.9)', transform: `scale(${interpolate(frame, [0, ak(0)], [1, 1.07])})`}}>
            „Nie mam czasu
            <br />
            na trening.”
          </div>
        </AbsoluteFill>
        <Line text="Serio?" from={f(1.45)} to={ak(0) - 2} top={1010} size={120} weight={800} color={ACCENT} punch />
        <Line text="Policzmy." from={f(2.3)} to={ak(0) - 2} top={1160} size={64} weight={400} italic />

        <Ring />
        <Hit text="SEN" sub="8 h" from={ak(0)} to={ak(2)} top={900} />
        <Hit text="PRACA" sub="8 h" from={ak(2)} to={ak(4)} top={900} size={190} />
        <Hit text="ZOSTAJE" sub="8 h" from={ak(4)} to={ak(6)} top={900} size={170} />
        <Hit text="TRENING" sub="1 h" from={ak(6)} to={ak(8)} top={900} size={170} color={ACCENT} />
        <Hit text="4%" sub="Twojej doby" from={ak(8)} to={ak(10)} top={820} size={380} />
        <Hit text="Nie brakuje" from={ak(10)} to={ak(12)} top={800} size={130} />
        <Hit text="Ci czasu." from={ak(10) + 4} to={ak(12)} top={940} size={170} />
        <Hit text="Brakuje" from={ak(12)} to={durationInFrames} top={780} size={150} />
        <Hit text="decyzji." from={ak(13)} to={durationInFrames} top={930} size={220} color={ACCENT} />
        <Line text="Ile razy trenujesz w tygodniu? Napisz" from={ak(14)} to={durationInFrames} top={1250} size={50} weight={400} italic />

        <Flash at={ak(0)} strength={0.85} len={9} />
        <Flash at={ak(8)} strength={0.5} len={7} />
        <Flash at={ak(12)} strength={0.6} len={8} />
        <Bars progress={frame / durationInFrames} />
        <Grain opacity={0.14} />
      </AbsoluteFill>
      <Audio src={asset('AUDIO/tt_auto.wav')} volume={(fr) => interpolate(fr, [durationInFrames - 6, durationInFrames], [1, 0], clamp)} />
    </AbsoluteFill>
  );
};

/* =====================================================================
 * B – "5:00. Sala jest pusta." (sound: tt_run; phrases 5.17 / 9.37 / 13.64, beat from 17.064 every 0.528 s)
 * ===================================================================== */
export const GYM_B_DURATION = f(21.6);
const B_BEAT = 17.064;
const B_K = 0.528;
const bk = (i: number) => f(B_BEAT + i * B_K);
const B_CLIPS: Clip[] = [
  {src: 'g_silhouette', at: 0.2, from: 0, pos: '58% 50%', zoom: [1.28, 1.12], filter: 'contrast(1.2) brightness(0.85) saturate(0.75)'},
  {src: 'g_hoodie', at: 0.3, from: f(2.7), pos: '46% 50%', tr: 'zoom', filter: 'grayscale(0.85) contrast(1.3) brightness(0.62)'},
  {src: 'g_tired', at: 0.5, from: f(5.17), pos: '45% 50%', tr: 'whipU', filter: DARK},
  {src: 'g_rest', at: 0.5, from: f(7.3), pos: '38% 50%', tr: 'zoom', filter: 'grayscale(0.85) contrast(1.3) brightness(0.62)'},
  {src: 'g_wrap', at: 0.3, from: f(9.37), pos: '32% 50%', tr: 'whipL', filter: MID},
  {src: 'g_bag_v', at: 0.6, from: f(11.5), pos: '50% 30%', tr: 'zoom', zoom: [1.1, 1.22]},
  {src: 'g_skip', at: 0.5, from: f(13.64), pos: '50% 50%', tr: 'whipR', zoom: [1.3, 1.1]},
  {src: 'g_climb', at: 2.6, from: f(15.35), pos: '60% 50%', tr: 'zoom'},
  {src: 'g_bag', at: 2.2, from: bk(0), pos: '62% 50%', tr: 'punch', rate: 1.3},
  {src: 'g_ropes', at: 0.6, from: bk(1), pos: '48% 50%', tr: 'punch', rate: 1.3},
  {src: 'g_deadlift', at: 3.2, from: bk(2), pos: '40% 50%', tr: 'punch', rate: 1.3},
  {src: 'g_pullup', at: 2.0, from: bk(3), pos: '43% 50%', tr: 'punch', rate: 1.3},
  {src: 'g_hit', at: 3.6, from: bk(4), pos: '42% 50%', tr: 'punch', rate: 1.3},
  {src: 'g_pushup', at: 0.6, from: bk(5), pos: '48% 50%', tr: 'punch', rate: 1.3},
  {src: 'g_water', at: 2.4, from: bk(6), pos: '45% 50%', tr: 'zoom', zoom: [1.06, 1.2]},
];

export const GymPiata: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const fade = interpolate(frame, [durationInFrames - 10, durationInFrames], [1, 0], clamp);
  const pulse = usePulse(Array.from({length: 9}, (_, i) => bk(i)), 0.035);
  const clockOut = interpolate(frame, [f(4.7), f(5.17)], [1, 0], clamp);
  const colon = Math.floor(frame / 15) % 2 === 0 ? 1 : 0.3;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: fade}}>
        <AbsoluteFill style={{transform: `scale(${pulse})`}}>
          <Seq clips={B_CLIPS} end={durationInFrames} />
        </AbsoluteFill>
        <Scrim />
        <Vignette strength={0.62} />

        {/* hook clock – frame 0 */}
        <AbsoluteFill style={{alignItems: 'center', fontFamily: FONT, color: '#fff', opacity: clockOut}}>
          <div style={{position: 'absolute', top: 600, fontWeight: 800, fontSize: 400, letterSpacing: -18, lineHeight: 1, textShadow: '0 0 90px rgba(255,120,60,0.45), 0 8px 60px rgba(0,0,0,0.8)', transform: `scale(${interpolate(frame, [0, 8, f(5.1)], [1.25, 1, 1.08], {...clamp, easing: easeOut})})`}}>
            5<span style={{opacity: colon}}>:</span>00
          </div>
        </AbsoluteFill>
        <Line text="Oni jeszcze śpią." from={f(0.5)} to={f(2.6)} top={1040} size={84} weight={700} spacing={-2} />
        <Line text="Ty już stoisz przed salą." from={f(2.7) + 3} to={f(5.0)} top={1040} size={72} weight={700} spacing={-2} />
        <Line text="Nie masz ochoty." from={f(5.17) + 3} to={f(7.2)} top={1060} size={108} weight={800} spacing={-3} />
        <Line text="Nikt by nie zauważył," from={f(7.3) + 3} to={f(9.2)} top={1040} size={76} weight={700} spacing={-2} />
        <Line text="gdybyś został w łóżku." from={f(7.9)} to={f(9.2)} top={1140} size={64} weight={400} italic />
        <Line text="A i tak" from={f(9.37) + 3} to={f(13.45)} top={1010} size={110} weight={800} spacing={-3} />
        <Line text="owijasz ręce." from={f(10.1)} to={f(13.45)} top={1130} size={130} weight={800} spacing={-4} color={ACCENT} />
        <Line text="Sala jest pusta." from={f(13.64) + 3} to={bk(0) - 2} top={1040} size={112} weight={800} spacing={-4} />
        <Line text="Dlatego tu jesteś." from={f(15.35) + 3} to={bk(0) - 2} top={1180} size={66} weight={400} italic />
        <Hit text="TU" from={bk(0)} to={bk(2)} top={840} size={300} />
        <Hit text="WYGRYWASZ" from={bk(2)} to={bk(4)} top={900} size={150} />
        <Hit text="DZIEŃ." from={bk(4)} to={bk(6)} top={850} size={260} color={ACCENT} />
        <Hit text="Zanim inni" from={bk(6)} to={durationInFrames} top={800} size={140} />
        <Hit text="wstaną." from={bk(6) + 5} to={durationInFrames} top={950} size={220} />
        <Line text="O której Ty zaczynasz? Napisz" from={bk(7)} to={durationInFrames} top={1260} size={52} weight={400} italic />

        <Flash at={bk(0)} strength={0.8} len={9} />
        <Flash at={bk(6)} strength={0.55} len={8} />
        <Bars progress={frame / durationInFrames} />
        <Grain opacity={0.14} />
      </AbsoluteFill>
      <Audio src={asset('AUDIO/tt_run.wav')} volume={(fr) => interpolate(fr, [0, 3, durationInFrames - 14, durationInFrames], [0, 1, 1, 0], clamp)} />
    </AbsoluteFill>
  );
};

/* =====================================================================
 * C – "System" (sound: tt_edit; swell ~1.1 s, hits from 1.94 s every 0.731 s)
 * ===================================================================== */
export const GYM_C_DURATION = f(12.4);
const C_HIT = 1.94;
const C_K = 0.731;
const ck = (i: number) => f(C_HIT + i * C_K);
type H = {text: string; src: string; at: number; pos?: string; accent?: boolean; size?: number; tr?: Tr; rate?: number; filter?: string};
const HITS: H[] = [
  {text: 'NIE', src: 'g_bag', at: 2.0, pos: '62% 50%', tr: 'punch'},
  {text: 'CZEKAJ', src: 'g_wrap', at: 1.0, pos: '32% 50%', tr: 'whipL', size: 200, filter: MID},
  {text: 'NA', src: 'g_kettle_dark', at: 0.1, pos: '38% 50%', tr: 'zoom'},
  {text: 'MOTYWACJĘ.', src: 'g_bleed', at: 1.5, pos: '48% 50%', tr: 'punch', size: 140},
  {text: 'ZBUDUJ', src: 'g_deadlift', at: 2.8, pos: '40% 50%', accent: true, tr: 'whipU', size: 200},
  {text: 'SYSTEM.', src: 'g_overhead', at: 4.2, pos: '47% 50%', accent: true, tr: 'punch', size: 190},
  {text: 'Ta sama godzina.', src: 'g_rope_neon', at: 1.0, pos: '52% 50%', size: 110, tr: 'whipR', filter: DARK2},
  {text: 'Ta sama sala.', src: 'g_pullup', at: 1.6, pos: '43% 50%', size: 124, tr: 'zoom'},
  {text: 'Kolejne powtórzenie.', src: 'g_hang', at: 2.6, pos: '45% 50%', size: 96, tr: 'whipL'},
  {text: 'Codziennie.', src: 'g_ropes', at: 0.8, pos: '48% 50%', size: 160, tr: 'punch'},
];
const C_CLIPS: Clip[] = [
  {src: 'g_bag_v', at: 0.3, from: 0, pos: '50% 30%', zoom: [1.25, 1.08], filter: 'grayscale(0.8) contrast(1.3) brightness(0.5) blur(5px)'},
  ...HITS.map((h, i): Clip => ({src: h.src, at: h.at, from: ck(i), pos: h.pos, tr: h.tr, rate: h.rate ?? 1.25, filter: h.filter})),
  {src: 'g_water', at: 1.6, from: ck(10), pos: '45% 50%', tr: 'zoom', zoom: [1.05, 1.22]},
];

export const GymSystem: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const fade = interpolate(frame, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  const pulse = usePulse(Array.from({length: 14}, (_, i) => ck(i)), 0.03);
  const swell = interpolate(frame, [f(0.95), ck(0)], [0, 1], clamp);
  const typed = 'Motywacja'.slice(0, Math.max(3, Math.round(interpolate(frame, [0, f(0.55)], [3, 9], clamp))));
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: fade}}>
        <AbsoluteFill style={{transform: `scale(${pulse})`}}>
          <Seq clips={C_CLIPS} end={durationInFrames} />
        </AbsoluteFill>
        <Scrim />
        <Vignette strength={0.62} />

        {frame < ck(0) ? (
          <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', fontFamily: FONT, color: '#fff'}}>
            <div style={{fontSize: 156, fontWeight: 800, letterSpacing: -5 + swell * 60, opacity: 1 - swell * 0.9, filter: `blur(${swell * 22}px)`, transform: `scale(${1 + swell * 0.5})`, marginTop: -60, textShadow: '0 6px 50px rgba(0,0,0,0.8)'}}>
              {typed}
              <span style={{opacity: Math.floor(frame / 8) % 2 ? 0 : 1, fontWeight: 200}}>|</span>
            </div>
            <div style={{position: 'absolute', top: 1090, fontSize: 60, fontWeight: 400, fontStyle: 'italic', opacity: interpolate(frame, [f(0.4), f(0.65), f(1.0), f(1.3)], [0, 1, 1, 0], clamp)}}>znika po trzech dniach.</div>
          </AbsoluteFill>
        ) : null}

        {HITS.map((h, i) => (
          <Hit key={i} text={h.text} from={ck(i)} to={ck(i + 1)} top={h.size && h.size < 130 ? 900 : 860} size={h.size ?? 240} color={h.accent ? ACCENT : '#fff'} />
        ))}
        <Hit text="Motywacja przyjdzie" from={ck(10)} to={durationInFrames} top={790} size={92} />
        <Hit text="po drodze." from={ck(11)} to={durationInFrames} top={900} size={170} color={ACCENT} />
        <Line text="Zapisz na gorszy dzień." from={ck(12)} to={durationInFrames} top={1230} size={54} weight={400} italic />

        <Flash at={ck(0)} strength={0.85} len={9} />
        <Flash at={ck(4)} strength={0.5} len={7} />
        <Flash at={ck(10)} strength={0.6} len={8} />
        <Bars progress={frame / durationInFrames} />
        <Grain opacity={0.14} />
      </AbsoluteFill>
      <Audio src={asset('AUDIO/tt_edit.wav')} volume={(fr) => interpolate(fr, [durationInFrames - 10, durationInFrames], [1, 0], clamp)} />
    </AbsoluteFill>
  );
};

/* =====================================================================
 * Shorts (≤ 9 s) – hook text on frame 0, beat from the first second.
 * Sounds start mid-file so the first hit lands at ~1.0 s.
 * ===================================================================== */
type ShortHit = {text: string; from: number; to: number; size?: number; top?: number; color?: string; sub?: string; subSize?: number; subBold?: boolean};
type ShortCfg = {audio: string; offset: number; duration: number; beats: number[]; clips: Clip[]; hook: string[]; hookSize?: number; hookEnd: number; hits: ShortHit[]; cta: {text: string; from: number}; flashes: number[]};

const Short: React.FC<{cfg: ShortCfg}> = ({cfg}) => {
  const frame = useCurrentFrame();
  const pulse = usePulse(cfg.beats, 0.032);
  const fade = interpolate(frame, [cfg.duration - 6, cfg.duration], [1, 0], clamp);
  const hookOut = interpolate(frame, [cfg.hookEnd - 3, cfg.hookEnd], [1, 0], clamp);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: fade}}>
        <AbsoluteFill style={{transform: `scale(${pulse})`}}>
          <Seq clips={cfg.clips} end={cfg.duration} />
        </AbsoluteFill>
        <Scrim />
        <Vignette strength={0.62} />
        {frame < cfg.hookEnd ? (
          <div style={{position: 'absolute', top: 760, left: 50, right: 50, textAlign: 'center', fontFamily: FONT, color: '#fff', fontSize: cfg.hookSize ?? 112, fontWeight: 800, letterSpacing: -4, lineHeight: 1.04, opacity: hookOut, textShadow: '0 6px 50px rgba(0,0,0,0.95), 0 2px 6px rgba(0,0,0,0.7)', transform: `scale(${interpolate(frame, [0, cfg.hookEnd], [1, 1.06])})`}}>
            {cfg.hook.map((l, i) => (
              <div key={i} style={{color: i === cfg.hook.length - 1 && cfg.hook.length > 1 ? ACCENT : '#fff'}}>{l}</div>
            ))}
          </div>
        ) : null}
        {cfg.hits.map((h, i) => (
          <Hit key={i} text={h.text} from={h.from} to={h.to} size={h.size} top={h.top} color={h.color} sub={h.sub} subSize={h.subSize} subBold={h.subBold} />
        ))}
        <Line text={cfg.cta.text} from={cfg.cta.from} to={cfg.duration} top={1250} size={52} weight={400} italic />
        {cfg.flashes.map((fl, i) => (
          <Flash key={i} at={fl} strength={i === 0 ? 0.85 : 0.5} len={8} />
        ))}
        <Bars progress={frame / cfg.duration} />
        <Grain opacity={0.14} />
      </AbsoluteFill>
      <Audio src={asset(cfg.audio)} startFrom={f(cfg.offset)} volume={(fr) => interpolate(fr, [0, 2, cfg.duration - 6, cfg.duration], [0, 1, 1, 0], clamp)} />
    </AbsoluteFill>
  );
};

// tt_edit shifted by 0.9 s → hits at 1.04 + k·0.731 ; tt_auto shifted by 2.3 s → pulses at 1.02 + k·0.519
const eh = (i: number) => f(1.04 + i * 0.731);
const ap = (i: number) => f(1.02 + i * 0.519);
const EDIT_BEATS = Array.from({length: 11}, (_, i) => eh(i));
const AUTO_BEATS = Array.from({length: 15}, (_, i) => ap(i));
export const SHORT_EDIT_DURATION = eh(10);
export const SHORT_AUTO_DURATION = ap(14);
const VERT = 'grayscale(0.78) sepia(0.16) contrast(1.25) brightness(0.9)';

const NIKT: ShortCfg = {
  audio: 'AUDIO/tt_edit.wav', offset: 0.9, duration: SHORT_EDIT_DURATION, beats: EDIT_BEATS,
  hook: ['Nikt nie przyjdzie', 'Cię uratować.'], hookEnd: eh(0),
  clips: [
    {src: 'g_bag_v', at: 0.6, from: 0, pos: '50% 30%', zoom: [1.22, 1.08], filter: VERT},
    {src: 'g_bleed', at: 1.5, from: eh(0), pos: '48% 50%', tr: 'punch'},
    {src: 'g_hit', at: 3.4, from: eh(1), pos: '42% 50%', tr: 'whipL', rate: 1.25},
    {src: 'g_ropes', at: 0.8, from: eh(2), pos: '48% 50%', tr: 'zoom', rate: 1.25},
    {src: 'g_water', at: 2.0, from: eh(3), pos: '45% 50%', tr: 'punch'},
    {src: 'g_pushup', at: 0.6, from: eh(4), pos: '48% 50%', tr: 'whipU', rate: 1.25},
    {src: 'g_hoodie', at: 1.6, from: eh(5), pos: '46% 50%', tr: 'zoom', filter: 'grayscale(0.85) contrast(1.3) brightness(0.7)'},
    {src: 'g_deadlift', at: 2.8, from: eh(6), pos: '40% 50%', tr: 'whipR', rate: 1.25},
    {src: 'g_overhead', at: 4.2, from: eh(7), pos: '47% 50%', tr: 'punch', rate: 1.25},
    {src: 'g_ropes', at: 1.6, from: eh(8), pos: '48% 50%', tr: 'zoom', zoom: [1.06, 1.22]},
  ],
  hits: [
    {text: 'NIKT', from: eh(0), to: eh(1), size: 280},
    {text: 'NIE ZROBI', from: eh(1), to: eh(2), size: 170},
    {text: 'TEGO', from: eh(2), to: eh(3), size: 280},
    {text: 'ZA CIEBIE.', from: eh(3), to: eh(4), size: 170, color: ACCENT},
    {text: 'Wstań.', from: eh(4), to: eh(5), size: 230},
    {text: 'Idź.', from: eh(5), to: eh(6), size: 280},
    {text: 'Zrób', from: eh(6), to: eh(7), size: 280},
    {text: 'swoje.', from: eh(7), to: eh(8), size: 250},
    {text: 'Dziś.', from: eh(8), to: SHORT_EDIT_DURATION, size: 330, color: ACCENT, top: 800},
  ],
  cta: {text: 'Zapisz na dzień, w którym odpuszczasz.', from: eh(9)},
  flashes: [eh(0), eh(4), eh(8)],
};

const JUTRO: ShortCfg = {
  audio: 'AUDIO/tt_auto.wav', offset: 2.3, duration: SHORT_AUTO_DURATION, beats: AUTO_BEATS,
  hook: ['„Zacznę', 'od jutra.”'], hookSize: 150, hookEnd: ap(0),
  clips: [
    {src: 'g_tired', at: 1.0, from: 0, pos: '45% 50%', zoom: [1.22, 1.1], filter: DARK},
    {src: 'g_rest', at: 0.5, from: ap(0), pos: '38% 50%', tr: 'punch', filter: 'grayscale(0.85) contrast(1.3) brightness(0.7)'},
    {src: 'g_silhouette', at: 1.0, from: ap(2), pos: '58% 50%', tr: 'whipL', filter: 'contrast(1.2) brightness(0.85) saturate(0.6)'},
    {src: 'g_kettle', at: 1.2, from: ap(4), pos: '47% 50%', tr: 'zoom'},
    {src: 'g_pullup', at: 1.6, from: ap(6), pos: '43% 50%', tr: 'punch', rate: 1.25},
    {src: 'g_hang', at: 2.6, from: ap(7), pos: '45% 50%', tr: 'punch', rate: 1.25},
    {src: 'g_drop_blue', at: 1.4, from: ap(8), pos: '42% 50%', tr: 'whipU', filter: DARK},
    {src: 'g_ropes', at: 0.6, from: ap(10), pos: '48% 50%', tr: 'zoom', zoom: [1.06, 1.22]},
  ],
  hits: [
    {text: 'ROK TEMU', from: ap(0), to: ap(2), size: 180},
    {text: 'MÓWIŁEŚ', from: ap(2), to: ap(4), size: 190},
    {text: 'TO SAMO.', from: ap(4), to: ap(6), size: 190, color: ACCENT},
    {text: 'Jutro', from: ap(6), to: ap(7), size: 280},
    {text: 'nie', from: ap(7), to: ap(8), size: 320},
    {text: 'istnieje.', from: ap(8), to: ap(10), size: 220},
    {text: 'Jest tylko', from: ap(10), to: SHORT_AUTO_DURATION, size: 150, top: 790},
    {text: 'dziś.', from: ap(11), to: SHORT_AUTO_DURATION, size: 320, color: ACCENT, top: 920},
  ],
  cta: {text: 'Co zrobisz dziś? Napisz', from: ap(12)},
  flashes: [ap(0), ap(6), ap(10)],
};

const DOSC: ShortCfg = {
  audio: 'AUDIO/tt_edit.wav', offset: 0.9, duration: SHORT_EDIT_DURATION, beats: EDIT_BEATS,
  hook: ['Masz dość?'], hookSize: 180, hookEnd: eh(0),
  clips: [
    {src: 'g_water', at: 0.4, from: 0, pos: '45% 50%', zoom: [1.2, 1.08]},
    {src: 'g_pushup', at: 2.0, from: eh(0), pos: '48% 50%', tr: 'punch', rate: 1.25},
    {src: 'g_bar_blue', at: 0.6, from: eh(1), pos: '47% 50%', tr: 'whipR', filter: DARK},
    {src: 'g_climb', at: 2.6, from: eh(2), pos: '60% 50%', tr: 'whipU', rate: 1.25},
    {src: 'g_bag', at: 3.6, from: eh(3), pos: '62% 50%', tr: 'punch', rate: 1.25},
    {src: 'g_deadlift', at: 3.4, from: eh(4), pos: '40% 50%', tr: 'zoom', rate: 1.25},
    {src: 'g_overhead', at: 3.4, from: eh(5), pos: '47% 50%', tr: 'punch', rate: 1.25},
    {src: 'g_pullup', at: 3.0, from: eh(6), pos: '43% 50%', tr: 'whipL', rate: 1.25},
    {src: 'g_hit', at: 2.4, from: eh(7), pos: '42% 50%', tr: 'punch', rate: 1.25},
    {src: 'g_bleed', at: 3.0, from: eh(8), pos: '48% 50%', tr: 'zoom', zoom: [1.06, 1.22]},
  ],
  hits: [
    {text: 'DOBRZE.', from: eh(0), to: eh(1), size: 220},
    {text: 'TERAZ', from: eh(1), to: eh(2), size: 260},
    {text: 'ZACZYNA SIĘ', from: eh(2), to: eh(3), size: 150},
    {text: 'TRENING.', from: eh(3), to: eh(4), size: 200, color: ACCENT},
    {text: 'Ostatnie', from: eh(4), to: eh(5), size: 220},
    {text: 'powtórzenie', from: eh(5), to: eh(6), size: 160},
    {text: 'robi', from: eh(6), to: eh(7), size: 300},
    {text: 'różnicę.', from: eh(7), to: eh(8), size: 220, color: ACCENT},
    {text: 'Kończ,', from: eh(8), to: SHORT_EDIT_DURATION, size: 190, top: 780},
    {text: 'gdy zrobione.', from: eh(8) + 5, to: SHORT_EDIT_DURATION, size: 150, top: 960, color: ACCENT},
  ],
  cta: {text: 'Wyślij komuś, kto odpuszcza.', from: eh(9)},
  flashes: [eh(0), eh(4), eh(8)],
};

const ZASADY: ShortCfg = {
  audio: 'AUDIO/tt_auto.wav', offset: 2.3, duration: SHORT_AUTO_DURATION, beats: AUTO_BEATS,
  hook: ['3 zasady ludzi,', 'którzy nie odpuszczają'], hookSize: 100, hookEnd: ap(0),
  clips: [
    {src: 'g_wrap', at: 0.6, from: 0, pos: '32% 50%', zoom: [1.22, 1.1], filter: MID},
    {src: 'g_deadlift', at: 2.6, from: ap(0), pos: '40% 50%', tr: 'punch'},
    {src: 'g_overhead', at: 4.0, from: ap(2), pos: '47% 50%', tr: 'punch', rate: 1.25},
    {src: 'g_skip', at: 0.5, from: ap(3), pos: '50% 50%', tr: 'whipL'},
    {src: 'g_climb', at: 2.6, from: ap(5), pos: '60% 50%', tr: 'punch', rate: 1.25},
    {src: 'g_bag_v', at: 0.6, from: ap(6), pos: '50% 30%', tr: 'whipU', filter: VERT},
    {src: 'g_bag', at: 2.2, from: ap(8), pos: '62% 50%', tr: 'punch', rate: 1.25},
    {src: 'g_ropes', at: 0.6, from: ap(9), pos: '48% 50%', tr: 'zoom', zoom: [1.06, 1.22]},
  ],
  hits: [
    {text: '1', from: ap(0), to: ap(3), size: 380, top: 700, color: ACCENT, sub: 'Bez wymówek.', subSize: 120, subBold: true},
    {text: '2', from: ap(3), to: ap(6), size: 380, top: 700, color: ACCENT, sub: 'Bez publiczności.', subSize: 110, subBold: true},
    {text: '3', from: ap(6), to: ap(9), size: 380, top: 700, color: ACCENT, sub: 'Bez „od jutra”.', subSize: 120, subBold: true},
    {text: 'Którą', from: ap(9), to: SHORT_AUTO_DURATION, size: 190, top: 790},
    {text: 'łamiesz?', from: ap(10), to: SHORT_AUTO_DURATION, size: 210, top: 970, color: ACCENT},
  ],
  cta: {text: 'Napisz 1, 2 albo 3', from: ap(11)},
  flashes: [ap(0), ap(3), ap(6), ap(9)],
};

export const GymNikt: React.FC = () => <Short cfg={NIKT} />;
export const GymJutro: React.FC = () => <Short cfg={JUTRO} />;
export const GymDosc: React.FC = () => <Short cfg={DOSC} />;
export const GymZasady: React.FC = () => <Short cfg={ZASADY} />;
