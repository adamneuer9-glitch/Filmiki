import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, Flash, Grain, Vignette, asset, clamp, easeOut, vid} from './common';

/** REEL 3 – "Dzień 1". Beat-cut montage on a 117 BPM phonk track. 30 fps. */
export const DZ_FPS = 30;
const MUSIC_OFFSET = 4.12; // seconds skipped at the start of the track
const K = 0.5125; // seconds between kicks
const DROP = 4.1; // first drop (video time)
const BREAK = DROP + 15 * K; // 11.79
const DROP2 = 12.31;
export const DZ_DURATION = Math.round(19 * DZ_FPS);
const f = (s: number) => Math.round(s * DZ_FPS);
const kick = (i: number) => f(DROP + i * K);
const kick2 = (i: number) => f(DROP2 + i * K);

const GRIT = 'contrast(1.28) saturate(0.45) brightness(0.86)';
const EPIC = 'contrast(1.15) saturate(1.3) brightness(0.95) sepia(0.22)';

type CutDef = {src: string; at: number; pos?: string; rate?: number; day: number};
const CUTS: CutDef[] = [
  {src: 'legs', at: 0.6, day: 2},
  {src: 'boxer', at: 1.0, pos: '62% 50%', day: 5},
  {src: 'bike', at: 0.5, pos: '60% 50%', day: 9},
  {src: 'boxer_f', at: 0.8, pos: '38% 50%', day: 14},
  {src: 'jogger', at: 0.4, pos: '55% 50%', day: 21},
  {src: 'face', at: 1.0, pos: '45% 50%', day: 30},
  {src: 'steps', at: 1.0, day: 45},
  {src: 'keyboard_v', at: 0.5, day: 66},
  {src: 'legs', at: 3.2, day: 90},
  {src: 'boxer', at: 4.0, pos: '62% 50%', day: 127},
  {src: 'rock', at: 1.0, pos: '40% 50%', day: 170},
  {src: 'boxer_f', at: 4.0, pos: '38% 50%', day: 220},
  {src: 'jogger', at: 3.0, pos: '65% 50%', day: 280},
  {src: 'climb', at: 1.0, pos: '38% 50%', day: 340},
];

const Cut: React.FC<{src: string; from: number; to: number; at: number; pos?: string; filter: string; rate?: number; zoom?: [number, number]; punch?: number}> = ({src, from, to, at, pos = '50% 50%', filter, rate = 1, zoom = [1.08, 1.16], punch = 0.16}) => {
  const frame = useCurrentFrame();
  if (frame < from || frame >= to) return null;
  const l = frame - from;
  const p = interpolate(l, [0, 7], [1, 0], {...clamp, easing: easeOut});
  const scale = interpolate(frame, [from, to], zoom) + p * punch;
  const shake = p * 10;
  return (
    <AbsoluteFill
      style={{
        transform: `translate(${Math.sin(l * 2.4) * shake}px, ${Math.cos(l * 3.1) * shake}px) scale(${scale})`,
        filter: `${filter} blur(${p * 7}px)`,
      }}
    >
      <OffthreadVideo src={vid(src)} muted startFrom={Math.round(at * DZ_FPS)} playbackRate={rate} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos}} />
    </AbsoluteFill>
  );
};

const Line: React.FC<{text: string; from: number; to: number; top: number; size?: number; weight?: number; spacing?: number; color?: string}> = ({text, from, to, top, size = 64, weight = 500, spacing = 0, color = '#fff'}) => {
  const frame = useCurrentFrame();
  if (frame < from || frame > to) return null;
  const a = interpolate(frame, [from, from + 8], [0, 1], {...clamp, easing: easeOut});
  const o = interpolate(frame, [to - 4, to], [1, 0], clamp);
  return (
    <div
      style={{
        position: 'absolute',
        top,
        width: '100%',
        textAlign: 'center',
        fontFamily: FONT,
        fontSize: size,
        fontWeight: weight,
        letterSpacing: spacing,
        color,
        opacity: a * o,
        transform: `translateY(${(1 - a) * 26}px)`,
        filter: `blur(${(1 - a) * 8}px)`,
        textShadow: '0 4px 40px rgba(0,0,0,0.8), 0 1px 4px rgba(0,0,0,0.6)',
      }}
    >
      {text}
    </div>
  );
};

/** DZIEŃ + big number, punches on every cut. */
const DayCounter: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < kick(0) || frame >= f(BREAK)) return null;
  const idx = Math.min(14, Math.floor((frame / DZ_FPS - DROP) / K + 1e-6));
  const day = idx === 0 ? 1 : CUTS[idx - 1].day;
  const l = frame - kick(idx);
  const p = interpolate(l, [0, 6], [1, 0], {...clamp, easing: easeOut});
  return (
    <AbsoluteFill style={{alignItems: 'center', fontFamily: FONT, color: '#fff'}}>
      <div style={{position: 'absolute', top: 1180, textAlign: 'center', transform: `scale(${1 + p * 0.22})`}}>
        <div style={{fontSize: 44, fontWeight: 500, letterSpacing: 26, marginRight: -26, opacity: 0.9}}>DZIEŃ</div>
        <div style={{fontSize: 300, fontWeight: 800, letterSpacing: -12, lineHeight: 0.95, fontVariantNumeric: 'tabular-nums', textShadow: '0 10px 60px rgba(0,0,0,0.7)'}}>{day}</div>
      </div>
    </AbsoluteFill>
  );
};

const Multiplier: React.FC<{from: number; to: number}> = ({from, to}) => {
  const frame = useCurrentFrame();
  if (frame < from || frame > to) return null;
  const a = interpolate(frame, [from, from + 6], [0, 1], {...clamp, easing: easeOut});
  const o = interpolate(frame, [to - 4, to], [1, 0], clamp);
  const val = interpolate(frame, [from, from + 34], [1, 37.8], {...clamp, easing: easeOut});
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', fontFamily: FONT, color: '#fff', opacity: a * o}}>
      <div style={{textAlign: 'center', marginTop: -80, transform: `scale(${1.3 - a * 0.3})`}}>
        <div style={{fontSize: 290, fontWeight: 800, letterSpacing: -12, lineHeight: 1, fontVariantNumeric: 'tabular-nums', textShadow: '0 10px 80px rgba(0,0,0,0.65)'}}>
          {val.toFixed(1).replace('.', ',')}
          <span style={{fontSize: 200}}>×</span>
        </div>
        <div style={{fontSize: 68, fontWeight: 600, marginTop: 10, textShadow: '0 4px 40px rgba(0,0,0,0.8)'}}>po roku.</div>
      </div>
    </AbsoluteFill>
  );
};

export const Dzien1: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const fade = interpolate(frame, [durationInFrames - 10, durationInFrames], [1, 0], clamp);
  const introDim = interpolate(frame, [0, 10, f(DROP) - 4, f(DROP)], [0, 0.62, 0.7, 1], clamp);
  const introZoom = interpolate(frame, [0, f(DROP)], [1.22, 1.1]);
  const inBreak = frame >= f(BREAK) && frame < f(DROP2);
  const bars = interpolate(frame, [f(DROP) - 3, f(DROP) + 3], [150, 0], clamp);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: fade}}>
        {/* intro: runner in the blocks, launches exactly on the drop */}
        {frame < kick(1) ? (
          <AbsoluteFill style={{transformOrigin: '50% 22%', transform: `scale(${frame < f(DROP) ? introZoom : interpolate(frame, [f(DROP), f(DROP) + 7], [1.34, 1.14], {...clamp, easing: easeOut})})`, filter: `${GRIT} brightness(${introDim})`}}>
            <OffthreadVideo src={vid('start')} muted startFrom={Math.round((6.72 - DROP) * DZ_FPS)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: `${interpolate(frame, [0, f(1.9), f(3.9)], [94, 68, 55], clamp)}% 50%`}} />
          </AbsoluteFill>
        ) : null}
        {CUTS.map((c, i) => (
          <Cut key={i} src={c.src} at={c.at} pos={c.pos} from={kick(i + 1)} to={i === CUTS.length - 1 ? f(BREAK) : kick(i + 2)} filter={GRIT} rate={c.rate} />
        ))}
        {/* second drop – the payoff, in colour */}
        <Cut src="climb" at={12.2} pos="38% 50%" from={f(DROP2)} to={kick2(4)} filter={EPIC} zoom={[1.2, 1.05]} punch={0.22} />
        <Cut src="snow" at={1} from={kick2(4)} to={kick2(8)} filter={EPIC} zoom={[1.05, 1.2]} punch={0.2} />
        <Cut src="sunrays" at={1} from={kick2(8)} to={durationInFrames} filter={`${EPIC} brightness(0.78)`} zoom={[1.05, 1.25]} punch={0.2} />

        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.35) 0%, rgba(0,0,0,0) 28%, rgba(0,0,0,0.25) 60%, rgba(0,0,0,0.6) 100%)'}} />
        <Vignette strength={0.7} />
        {inBreak ? <AbsoluteFill style={{background: '#000'}} /> : null}

        {/* cinematic bars that snap open on the drop */}
        <div style={{position: 'absolute', top: 0, left: 0, right: 0, height: bars, background: '#000'}} />
        <div style={{position: 'absolute', bottom: 0, left: 0, right: 0, height: bars, background: '#000'}} />

        {/* intro copy */}
        <Line text="DZIEŃ 1" from={4} to={f(DROP) - 2} top={1090} size={46} weight={500} spacing={24} />
        <Line text="Nikt nie patrzy." from={f(0.5)} to={f(2.05)} top={1170} size={104} weight={800} spacing={-3} />
        <Line text="Nikt nie klaszcze." from={f(2.1)} to={f(3.25)} top={1170} size={104} weight={800} spacing={-3} />
        <Line text="I tak zaczynasz." from={f(3.3)} to={f(DROP) - 1} top={1170} size={104} weight={800} spacing={-3} />

        <DayCounter />

        {/* break */}
        {inBreak ? (
          <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', fontFamily: FONT, color: '#fff'}}>
            <div style={{textAlign: 'center', marginTop: -80}}>
              <div style={{fontSize: 44, fontWeight: 500, letterSpacing: 26, marginRight: -26}}>DZIEŃ</div>
              <div style={{fontSize: 380, fontWeight: 800, letterSpacing: -16, lineHeight: 0.95}}>365</div>
            </div>
          </AbsoluteFill>
        ) : null}

        <Line text="1% lepiej" from={f(DROP2) + 2} to={kick2(4) - 1} top={600} size={170} weight={800} spacing={-6} />
        <Line text="każdego dnia" from={f(DROP2) + 12} to={kick2(4) - 1} top={800} size={78} weight={500} />
        <Multiplier from={kick2(4)} to={kick2(8) - 1} />
        <Line text="Dzień 1" from={kick2(8) + 1} to={durationInFrames} top={690} size={190} weight={800} spacing={-7} />
        <Line text="jest dziś." from={kick2(9)} to={durationInFrames} top={910} size={120} weight={800} spacing={-4} />
        <Line text="Zapisz. Wróć za rok." from={kick2(10)} to={durationInFrames} top={1150} size={52} weight={400} />

        <Flash at={f(DROP)} strength={0.75} len={9} />
        <Flash at={f(DROP2)} strength={0.9} len={10} />
        {[4, 8, 12].map((i) => (
          <Flash key={i} at={kick(i)} strength={0.22} len={5} />
        ))}
        <Grain opacity={0.13} />
      </AbsoluteFill>
      <Audio src={asset('AUDIO/music_phonk.mp3')} startFrom={Math.round(MUSIC_OFFSET * DZ_FPS)} volume={(fr) => interpolate(fr, [0, 6, durationInFrames - 14, durationInFrames], [0, 1, 1, 0], clamp)} />
      <Sequence from={f(DROP) - 30}>
        <Audio src={asset('AUDIO/sfx_riser.wav')} volume={0.4} />
      </Sequence>
    </AbsoluteFill>
  );
};
