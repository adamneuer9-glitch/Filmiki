import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Img, Loop, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import '@fontsource/anton/index.css';
import '@fontsource/inter/800.css';
import '@fontsource/inter/600.css';
import {continueRender, delayRender} from 'remotion';

// czekaj z renderem, aż czcionki (łacińskie + polskie znaki) się załadują
const fontHandle = delayRender('fonts');
Promise.all(['104px Anton', '800 40px Inter', '600 34px Inter'].map((f) => document.fonts.load(f, 'ŁŚŻĄĘĆŃÓŹ AZ'))).then(() => continueRender(fontHandle));

// Jedno zdanie lektora: plik audio, start i koniec w sekundach, punkt na ekranie (opcjonalnie)
type Line = {audio: string; start: number; end: number; text: string; point?: string};
type Chapter = {title: [string, string]; color: string; start: number; end: number; media: {src: string; kind: 'video' | 'image'; dur?: number}[]; lines: Line[]};
export type Props = {chapters: Chapter[]; total: number; music?: string; handle: string; intro: [string, string]};

export const explainerSchemaDefaults: Props = {chapters: [], total: 10, handle: '@vint3dziaarzz', intro: ['', '']};
export const calcDuration = (p: Props) => Math.max(30, Math.round(p.total * 30));

const Phone: React.FC<{media: Chapter['media']; dur: number}> = ({media, dur}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const per = Math.max(1, Math.ceil((dur * fps) / media.length));
  const idx = Math.min(media.length - 1, Math.floor(frame / per));
  const local = frame - idx * per;
  const m = media[idx];
  const zoom = interpolate(local, [0, per], [1.0, 1.06]);
  const enter = spring({frame, fps, config: {damping: 14}});
  return (
    <div style={{position: 'absolute', right: 230, top: 60, width: 520, height: 924, borderRadius: 46, overflow: 'hidden',
      border: '9px solid #2a2a30', boxShadow: '0 30px 80px rgba(0,0,0,.7)', transform: `translateY(${(1 - enter) * 80}px) rotate(${(1 - enter) * 3}deg)`, opacity: enter}}>
      <div style={{width: '100%', height: '100%', transform: `scale(${zoom})`}}>
        {m.kind === 'video'
          ? <Sequence from={idx * per} layout="none"><Loop durationInFrames={Math.max(1, Math.floor((m.dur ?? 4) * fps) - 2)} layout="none">
              <OffthreadVideo src={staticFile(m.src)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
            </Loop></Sequence>
          : <Img src={staticFile(m.src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'top'}} />}
      </div>
    </div>
  );
};

const Backdrop: React.FC<{media: Chapter['media']}> = ({media}) => {
  const m = media[0];
  return (
    <AbsoluteFill style={{filter: 'blur(40px) brightness(0.32) saturate(1.2)', transform: 'scale(1.2)'}}>
      {m.kind === 'video'
        ? <Loop durationInFrames={Math.max(1, Math.floor((m.dur ?? 4) * 30) - 2)} layout="none"><OffthreadVideo src={staticFile(m.src)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} /></Loop>
        : <Img src={staticFile(m.src)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />}
    </AbsoluteFill>
  );
};

const ChapterView: React.FC<{c: Chapter; i: number; n: number}> = ({c, i, n}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps + c.start;
  const s = spring({frame, fps, config: {damping: 13}});
  const flash = interpolate(frame, [0, 6], [0.6, 0], {extrapolateRight: 'clamp'});
  const cur = c.lines.find((l) => t >= l.start && t < l.end + 0.3);
  return (
    <AbsoluteFill>
      <Backdrop media={c.media} />
      <Phone media={c.media} dur={c.end - c.start} />
      <div style={{position: 'absolute', left: 110, top: 110}}>
        <div style={{display: 'inline-block', background: c.color, color: '#0b0b0d', fontFamily: 'Inter', fontWeight: 800, fontSize: 30,
          padding: '10px 26px', borderRadius: 40, transform: `scale(${s})`, transformOrigin: 'left'}}>ROZDZIAŁ {i + 1}/{n}</div>
        <div style={{fontFamily: 'Anton', fontSize: 104, lineHeight: 1.02, marginTop: 26, color: 'white', textTransform: 'uppercase',
          transform: `translateX(${(1 - s) * -80}px)`, opacity: s, textShadow: '0 6px 0 #000, 0 0 40px rgba(0,0,0,.6)'}}>
          {c.title[0]}<br /><span style={{color: c.color}}>{c.title[1]}</span>
        </div>
        <div style={{marginTop: 34}}>
          {c.lines.filter((l) => l.point && t >= l.start).map((l, k) => {
            const p = spring({frame: frame - Math.round((l.start - c.start) * fps), fps, config: {damping: 12}});
            const active = t >= l.start && t < l.end + 0.3;
            return (
              <div key={k} style={{display: 'flex', alignItems: 'center', gap: 18, marginBottom: 18, transform: `translateX(${(1 - p) * -120}px)`, opacity: p}}>
                <div style={{width: 46, height: 46, borderRadius: 23, background: c.color, color: '#0b0b0d', fontFamily: 'Inter', fontWeight: 800,
                  fontSize: 28, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>✓</div>
                <div style={{fontFamily: 'Inter', fontWeight: 800, fontSize: 40, color: 'white', background: active ? 'rgba(255,255,255,.08)' : 'transparent',
                  padding: '8px 18px', borderRadius: 14, border: active ? `3px solid ${c.color}` : '3px solid transparent'}}>{l.point}</div>
              </div>
            );
          })}
        </div>
      </div>
      {cur && (
        <div style={{position: 'absolute', left: 110, bottom: 90, width: 1060, fontFamily: 'Inter', fontWeight: 600, fontSize: 34, color: '#ececf0',
          textShadow: '0 3px 6px #000', lineHeight: 1.3}}>{cur.text}</div>
      )}
      {c.lines.map((l, k) => (
        <Sequence key={k} from={Math.round((l.start - c.start) * fps)}><Audio src={staticFile(l.audio)} /></Sequence>
      ))}
      <AbsoluteFill style={{background: 'white', opacity: i > 0 ? flash : 0}} />
    </AbsoluteFill>
  );
};

export const Explainer: React.FC<Props> = ({chapters, total, music, handle, intro}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const introOn = t < 4.5;
  const ip = spring({frame, fps, config: {damping: 12}});
  const iout = interpolate(t, [3.9, 4.5], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const col = chapters.find((c) => t >= c.start && t < c.end)?.color ?? '#ffd600';
  return (
    <AbsoluteFill style={{background: '#0d0d11'}}>
      {chapters.map((c, i) => (
        <Sequence key={i} from={Math.round(c.start * fps)} durationInFrames={Math.max(1, Math.round((c.end - c.start) * fps))}>
          <ChapterView c={c} i={i} n={chapters.length} />
        </Sequence>
      ))}
      {introOn && (
        <div style={{position: 'absolute', left: 90, top: 720, background: '#e8202c', padding: '18px 34px', borderRadius: 18,
          transform: `scale(${ip * iout})`, transformOrigin: 'left', boxShadow: '0 10px 30px rgba(0,0,0,.5)'}}>
          <div style={{fontFamily: 'Anton', fontSize: 58, color: 'white', lineHeight: 1.05}}>{intro[0]}<br />{intro[1]}</div>
        </div>
      )}
      <div style={{position: 'absolute', left: 110, right: 110, bottom: 36, height: 8, borderRadius: 4, background: 'rgba(255,255,255,.15)'}}>
        <div style={{width: `${Math.min(100, (t / total) * 100)}%`, height: '100%', borderRadius: 4, background: col}} />
      </div>
      <div style={{position: 'absolute', right: 110, bottom: 56, fontFamily: 'Inter', fontWeight: 600, fontSize: 28, color: '#9a9aa4'}}>{handle}</div>
      {music && <Audio src={staticFile(music)} volume={0.06} loop />}
    </AbsoluteFill>
  );
};
