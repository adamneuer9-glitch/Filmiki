import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, Grain, LightLeak, Shot, Vignette, asset, clamp, easeOut, vid} from './common';

/** REEL 1 – "23:47". Cinematic voice-over piece. 30 fps. */
export const NOC_FPS = 30;
const VO0 = 0.5; // voice starts here (s)
export const NOC_DURATION = Math.round(24.2 * NOC_FPS);
const f = (s: number) => Math.round(s * NOC_FPS);
const v = (s: number) => f(s + VO0); // voice time -> frame

type W = [string, number]; // word, start (voice time)
type Phrase = {words: W[]; end: number; big?: boolean; strike?: number; y?: number};
const PHRASES: Phrase[] = [
  {words: [['Leżysz', 2.8], ['z', 3.16], ['telefonem', 3.32]], end: 3.98},
  {words: [['i', 4.0], ['obiecujesz', 4.08], ['sobie:', 4.68]], end: 5.45},
  {words: [['od', 5.52], ['jutra.', 5.68]], end: 6.7, big: true},
  {words: [['A', 6.8], ['jutro…', 6.88]], end: 7.7},
  {words: [['znowu', 7.76], ['to', 8.08], ['samo.', 8.28]], end: 9.1},
  {words: [['To', 9.2], ['nie', 9.36], ['lenistwo.', 9.52]], end: 10.42, big: true, y: 900},
  {words: [['Twój', 10.48], ['mózg', 10.8], ['po', 11.12], ['prostu', 11.28], ['wybiera', 11.6]], end: 11.95},
  {words: [['to,', 12.0], ['co', 12.4], ['łatwe', 12.56], ['teraz.', 13.0]], end: 13.8},
  {words: [['Dlatego', 13.92], ['nie', 14.32], ['zaczynaj', 14.44]], end: 15.0},
  {words: [['od', 15.04], ['jutra.', 15.16]], end: 15.86, big: true, strike: 15.42},
  {words: [['Zacznij', 15.92], ['od', 16.32], ['dwóch', 16.52], ['minut.', 16.8]], end: 17.45},
  {words: [['Dziś.', 17.49]], end: 18.3, big: true},
  {words: [['Bo', 18.4], ['najtrudniejszy', 18.53]], end: 19.6},
  {words: [['jest', 19.64], ['tylko', 19.84], ['pierwszy', 20.16], ['krok.', 20.56]], end: 21.5},
];

const Caption: React.FC<{p: Phrase}> = ({p}) => {
  const frame = useCurrentFrame();
  const start = v(p.words[0][1]);
  const end = v(p.end);
  if (frame < start - 1 || frame > end) return null;
  const out = interpolate(frame, [end - 4, end], [1, 0], clamp);
  return (
    <div
      style={{
        position: 'absolute',
        left: 90,
        right: 90,
        top: p.y ?? 1200,
        textAlign: 'center',
        fontFamily: FONT,
        fontWeight: p.big ? 700 : 400,
        fontStyle: p.big ? 'normal' : 'italic',
        fontSize: p.big ? 120 : 78,
        letterSpacing: p.big ? -3 : 0.2,
        lineHeight: 1.15,
        color: '#fff',
        textShadow: '0 4px 40px rgba(0,0,0,0.75), 0 1px 3px rgba(0,0,0,0.6)',
        opacity: out,
      }}
    >
      <span style={{position: 'relative', display: 'inline-block'}}>
        {p.words.map(([w, t], i) => {
          const a = interpolate(frame, [v(t) - 1, v(t) + 6], [0, 1], {...clamp, easing: easeOut});
          return (
            <span
              key={i}
              style={{
                display: 'inline-block',
                marginRight: i < p.words.length - 1 ? (p.big ? 26 : 16) : 0,
                opacity: a,
                transform: `translateY(${(1 - a) * 22}px)`,
                filter: `blur(${(1 - a) * 8}px)`,
              }}
            >
              {w}
            </span>
          );
        })}
        {p.strike !== undefined ? (
          <span
            style={{
              position: 'absolute',
              left: -10,
              top: '54%',
              height: 8,
              borderRadius: 4,
              background: '#ff5a3c',
              width: `${interpolate(frame, [v(p.strike), v(p.strike) + 7], [0, 104], {...clamp, easing: easeOut})}%`,
              boxShadow: '0 0 30px rgba(255,90,60,0.8)',
            }}
          />
        ) : null}
      </span>
    </div>
  );
};

/** Hook: the clock. */
const Clock: React.FC = () => {
  const frame = useCurrentFrame();
  const flip = f(0.55);
  const out = interpolate(frame, [f(3.0), f(3.4)], [1, 0], clamp);
  if (out <= 0) return null;
  const inP = interpolate(frame, [0, 8], [0, 1], {...clamp, easing: easeOut});
  const minute = frame < flip ? '46' : '47';
  const flipP = interpolate(frame, [flip, flip + 7], [0, 1], {...clamp, easing: easeOut});
  const colon = Math.floor(frame / 15) % 2 === 0 ? 1 : 0.25;
  const scale = interpolate(frame, [0, f(3.4)], [1, 1.1]);
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', opacity: out * inP}}>
      <div style={{transform: `scale(${scale})`, textAlign: 'center', marginTop: -160}}>
        <div
          style={{
            fontFamily: FONT,
            fontWeight: 200,
            fontSize: 330,
            letterSpacing: -14,
            color: '#fff',
            lineHeight: 1,
            textShadow: '0 0 80px rgba(150,180,255,0.55)',
            fontVariantNumeric: 'tabular-nums',
          }}
        >
          23<span style={{opacity: colon}}>:</span>
          <span style={{display: 'inline-block', transform: `translateY(${(1 - flipP) * (frame < flip ? 0 : -40)}px)`, opacity: frame < flip ? 1 : flipP}}>
            {minute}
          </span>
        </div>
        <div
          style={{
            marginTop: 26,
            fontFamily: FONT,
            fontWeight: 400,
            fontSize: 34,
            letterSpacing: 12,
            color: 'rgba(255,255,255,0.75)',
            opacity: interpolate(frame, [flip + 6, flip + 16], [0, 1], clamp),
          }}
        >
          ZNOWU NIE ŚPISZ
        </div>
      </div>
    </AbsoluteFill>
  );
};

/** 2-minute timer ring. */
const Timer: React.FC<{from: number; to: number}> = ({from, to}) => {
  const frame = useCurrentFrame();
  if (frame < from || frame > to) return null;
  const a = interpolate(frame, [from, from + 10], [0, 1], {...clamp, easing: easeOut});
  const out = interpolate(frame, [to - 6, to], [1, 0], clamp);
  const secs = 120 - Math.floor((frame - from) / NOC_FPS);
  const R = 250;
  const C = 2 * Math.PI * R;
  const prog = interpolate(frame, [from, to], [0, 0.06]);
  return (
    <AbsoluteFill style={{alignItems: 'center', opacity: a * out}}>
      <div style={{position: 'absolute', top: 430, width: 600, height: 600, transform: `scale(${0.9 + a * 0.1})`}}>
        <svg width={600} height={600} style={{position: 'absolute', filter: 'drop-shadow(0 0 30px rgba(255,255,255,0.35))'}}>
          <circle cx={300} cy={300} r={R} fill="rgba(0,0,0,0.25)" stroke="rgba(255,255,255,0.22)" strokeWidth={6} />
          <circle
            cx={300}
            cy={300}
            r={R}
            fill="none"
            stroke="#fff"
            strokeWidth={8}
            strokeLinecap="round"
            strokeDasharray={C}
            strokeDashoffset={C * (1 - a * (1 - prog))}
            transform="rotate(-90 300 300)"
          />
        </svg>
        <div
          style={{
            position: 'absolute',
            inset: 0,
            display: 'flex',
            justifyContent: 'center',
            alignItems: 'center',
            fontFamily: FONT,
            fontWeight: 200,
            fontSize: 170,
            letterSpacing: -6,
            color: '#fff',
            fontVariantNumeric: 'tabular-nums',
          }}
        >
          {Math.floor(secs / 60)}:{String(secs % 60).padStart(2, '0')}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{from: number}> = ({from}) => {
  const frame = useCurrentFrame();
  if (frame < from) return null;
  const a = (d: number) => interpolate(frame, [from + d, from + d + 12], [0, 1], {...clamp, easing: easeOut});
  const bob = Math.sin((frame - from) / 6) * 8;
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', fontFamily: FONT, color: '#fff', textAlign: 'center'}}>
      <div style={{marginTop: -120}}>
        <div style={{fontWeight: 700, fontSize: 132, letterSpacing: -4, lineHeight: 1.02, opacity: a(0), transform: `translateY(${(1 - a(0)) * 30}px)`, textShadow: '0 6px 60px rgba(0,0,0,0.6)'}}>
          2 minuty.
          <br />
          Dziś.
        </div>
        <div style={{marginTop: 54, fontWeight: 300, fontStyle: 'italic', fontSize: 62, opacity: a(10) * 0.95, textShadow: '0 3px 30px rgba(0,0,0,0.7)'}}>
          Od czego zaczniesz? Napisz
        </div>
        <svg width={70} height={70} viewBox="0 0 24 24" style={{marginTop: 26, opacity: a(16), transform: `translateY(${bob}px)`}}>
          <path d="M12 4v15M5 13l7 7 7-7" stroke="#fff" strokeWidth={2} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        </svg>
      </div>
    </AbsoluteFill>
  );
};

const NIGHT = 'contrast(1.12) saturate(0.85) brightness(0.82)';
const WARM = 'contrast(1.1) saturate(1.1) brightness(0.92) sepia(0.12)';

export const Noc2347: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const hookBlur = interpolate(frame, [0, f(2.6), f(3.4)], [16, 14, 0], clamp);
  const hookDim = interpolate(frame, [0, f(2.8), f(3.4)], [0.7, 0.75, 1], clamp);
  const fadeOut = interpolate(frame, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  const musicVol = (fr: number) =>
    interpolate(fr, [0, f(0.4), f(21.6), f(22.4), durationInFrames - 20, durationInFrames], [0.9, 0.55, 0.55, 1, 1, 0], clamp);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: fadeOut}}>
        {/* A – hook + phone in bed */}
        <Shot src={vid('bed_phone')} from={0} to={v(5.45) + 7} startAt={0.5} zoom={[1.05, 1.3]} pos="52% 50%" filter={`${NIGHT} blur(${hookBlur}px) brightness(${hookDim})`} hard />
        <Shot src={vid('phone_hands')} from={v(5.45)} to={v(6.75) + 7} startAt={1} zoom={[1.2, 1.3]} filter={NIGHT} />
        <Shot src={vid('waking')} from={v(6.75)} to={v(7.72) + 7} startAt={0.5} zoom={[1.1, 1.16]} filter="contrast(1.05) saturate(0.6) brightness(0.8)" />
        <Shot src={vid('rain_traffic')} from={v(7.72)} to={v(9.12) + 7} startAt={1} zoom={[1.08, 1.18]} filter={NIGHT} />
        <Shot src={vid('city_neon')} from={v(9.12)} to={v(10.44) + 7} startAt={1} zoom={[1.3, 1.2]} pos="30% 50%" filter={`${NIGHT} blur(8px) brightness(0.85)`} />
        <Shot src={vid('study')} from={v(10.44)} to={v(11.96) + 7} startAt={1} zoom={[1.06, 1.16]} pos="45% 50%" filter={WARM} />
        <Shot src={vid('timelapse')} from={v(11.96)} to={v(13.86) + 7} startAt={1} zoom={[1.1, 1.25]} filter={NIGHT} />
        <Shot src={vid('sunrise')} from={v(13.86)} to={v(15.88) + 7} startAt={0.5} zoom={[1.12, 1.04]} pos="56% 50%" filter={WARM} />
        <Shot src={vid('steps')} from={v(15.88)} to={v(18.34) + 7} startAt={0.5} zoom={[1.1, 1.2]} filter="contrast(1.15) brightness(0.62)" />
        <Shot src={vid('run_back')} from={v(18.34)} to={v(19.62) + 7} startAt={1} zoom={[1.1, 1.18]} filter={WARM} />
        <Shot src={vid('sunrays')} from={v(19.62)} to={durationInFrames} startAt={0.5} zoom={[1.05, 1.22]} filter={`${WARM} brightness(${interpolate(frame, [v(21.3), v(22)], [1, 0.6], clamp)}) blur(${interpolate(frame, [v(21.3), v(22)], [0, 8], clamp)}px)`} />

        <LightLeak at={v(13.86)} len={16} />
        <LightLeak at={v(19.62)} len={14} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.25) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0.35) 62%, rgba(0,0,0,0.55) 100%)'}} />
        <Vignette strength={0.6} />

        <Clock />
        <Timer from={v(15.92)} to={v(18.3)} />
        {PHRASES.map((p, i) => (
          <Caption key={i} p={p.words[0][0] === 'Zacznij' || p.words[0][0] === 'Dziś.' ? {...p, y: 1130} : p} />
        ))}
        <EndCard from={v(21.55)} />
        <Grain opacity={0.1} />
      </AbsoluteFill>

      <Audio src={asset('AUDIO/music_cinematic.mp3')} volume={musicVol} />
      <Sequence from={f(VO0)}>
        <Audio src={asset('AUDIO/vo_2347.mp3')} volume={1} />
      </Sequence>
      <Sequence from={f(0.55)}>
        <Audio src={asset('AUDIO/sfx_tick.wav')} volume={0.7} />
      </Sequence>
      <Sequence from={v(9.2) - 2}>
        <Audio src={asset('AUDIO/sfx_subhit.wav')} volume={0.8} />
      </Sequence>
      <Sequence from={v(13.86) - 8}>
        <Audio src={asset('AUDIO/sfx_whoosh.wav')} volume={0.35} />
      </Sequence>
      <Sequence from={v(17.49) - 2}>
        <Audio src={asset('AUDIO/sfx_subhit.wav')} volume={0.7} />
      </Sequence>
    </AbsoluteFill>
  );
};
