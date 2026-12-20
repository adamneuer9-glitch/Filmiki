import React from 'react';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame, spring, interpolate} from 'remotion';
import {ANTON, INTER, EXTRUDE} from './VT3D';

export type Msg = {me?: boolean; text: string; sep?: boolean};
export type CzatProps = {name: string; avatar: string; msgs: Msg[]; lyric: {t: number; w: string}[]; music: string; vol?: number; seconds: number; bg?: [string, string]};
export const CZAT_FPS = 30;

const PINK = '#ff3d77';
const Bubble: React.FC<{m: Msg}> = ({m}) => {
  if (m.sep) return <div style={{display: 'flex', alignItems: 'center', gap: 16, margin: '14px 0', color: '#ff5c8a', fontFamily: INTER, fontWeight: 700, fontSize: 26}}>
    <div style={{flex: 1, height: 2, background: '#ff5c8a'}} />Nowe wiadomości<div style={{flex: 1, height: 2, background: '#ff5c8a'}} /></div>;
  return <div style={{display: 'flex', justifyContent: m.me ? 'flex-end' : 'flex-start', margin: '7px 0'}}>
    <div style={{maxWidth: 540, background: m.me ? 'linear-gradient(180deg,#14b8c4,#0b8f9a)' : '#ffffff', color: m.me ? 'white' : '#111',
      fontFamily: INTER, fontWeight: 500, fontSize: 36, lineHeight: 1.25, padding: '16px 24px', borderRadius: 34,
      borderBottomRightRadius: m.me ? 10 : 34, borderBottomLeftRadius: m.me ? 34 : 10, boxShadow: '0 4px 14px rgba(0,0,0,.18)'}}>{m.text}</div></div>;
};

export const Czat: React.FC<CzatProps> = ({name, avatar, msgs, lyric, music, vol = 0.9, bg = ['#0f2027', '#2c5364']}) => {
  const f = useCurrentFrame(); const t = f / CZAT_FPS;
  return (
    <AbsoluteFill style={{background: `linear-gradient(160deg, ${bg[0]} 0%, ${bg[1]} 100%)`}}>
      {/* lyric/reaction text, słowo po słowie */}
      <div style={{position: 'absolute', top: 255, left: 110, width: 750, textAlign: 'center', height: 190, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', alignContent: 'center', gap: '0 18px'}}>
        {lyric.filter((l) => t >= l.t).map((l, i) => {
          const k = spring({frame: f - Math.round(l.t * CZAT_FPS), fps: CZAT_FPS, config: {damping: 11, stiffness: 220}});
          return <span key={i} style={{fontFamily: ANTON, fontSize: 84, lineHeight: 1.05, color: PINK, textShadow: EXTRUDE('#3b0016', 6), transform: `scale(${k})`, display: 'inline-block'}}>{l.w}</span>;
        })}
      </div>
      {/* telefon / czat */}
      <div style={{position: 'absolute', left: 110, width: 750, top: 470, background: 'rgba(245,246,248,.97)', borderRadius: 44, overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,.45)'}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 18, padding: '20px 26px', background: 'white', borderBottom: '1px solid #e5e7eb'}}>
          <span style={{fontFamily: INTER, fontSize: 40, color: '#0b8f9a'}}>‹</span>
          <div style={{width: 64, height: 64, borderRadius: 32, background: '#d1d5db', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 34}}>{avatar}</div>
          <div><div style={{fontFamily: INTER, fontWeight: 700, fontSize: 34, color: '#111'}}>{name}</div>
            <div style={{fontFamily: INTER, fontSize: 24, color: '#6b7280'}}>aktywna teraz</div></div>
        </div>
        <div style={{padding: '18px 22px 26px'}}>{msgs.map((m, i) => <Bubble key={i} m={m} />)}</div>
      </div>
      <Audio src={staticFile(music)} volume={vol} />
    </AbsoluteFill>
  );
};
