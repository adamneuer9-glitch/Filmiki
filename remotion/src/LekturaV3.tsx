import React from 'react';
import {AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, continueRender, delayRender, Easing} from 'remotion';
import '@fontsource/anton/index.css';
import '@fontsource/inter/800.css';

// Lektury v3 (6.12): kinetyczna typografia zamiast pustego ciemnego tła.
// Hook od 1. klatki (bez wejścia z czerni), tekst słowo po słowie, zmiana koloru tła i emoji przy każdym zdaniu,
// wstrząs + błysk przy cięciu, pasek postępu, na końcu zapowiedź kolejnej części (pętla/seria).
const fh = delayRender('fonts-lv3');
Promise.all(['110px Anton', '800 40px Inter'].map((f) => document.fonts.load(f, 'ŁŚŻĄĘĆŃÓŹ AZ'))).then(() => continueRender(fh));

type Word = [string, number, number];
export type Sentence = {t: number; end: number; words: Word[]; emoji: string; key: string; chip?: string};
export type LV3Props = {
  audio: string; total: number; title: string; part: string; tag: string;
  hook: string[]; hookEnd: number; sentences: Sentence[]; palette: string[]; endText: string; mainEmoji: string;
};
export const lv3Defaults: LV3Props = {audio: '', total: 10, title: 'LEKTURA', part: '1/3', tag: 'NIE CZYTAŁEŚ? MASZ 20 SEKUND',
  hook: ['HOOK'], hookEnd: 1.5, sentences: [], palette: ['#1d4ed8', '#be123c', '#047857'], endText: 'CZĘŚĆ 2 ➜ JUTRO', mainEmoji: '📚'};
export const lv3Duration = (p: LV3Props) => Math.ceil(p.total * 30);

const ANTON = 'Anton, sans-serif';
const INTER = 'Inter, sans-serif';
const YEL = '#FFD233';
const RED = '#FF3B4E';
const CX = 485; // środek treści (prawa strona = przyciski TikToka)
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const STROKE = '0 0 0 #000, 6px 6px 0 #000, -3px -3px 0 #000, 3px -3px 0 #000, -3px 3px 0 #000, 0 14px 30px rgba(0,0,0,.55)';

const useT = () => {const f = useCurrentFrame(); const {fps} = useVideoConfig(); return {f, fps, s: f / fps};};

const curIdx = (ss: Sentence[], s: number) => {let k = 0; ss.forEach((x, i) => {if (s >= x.t - 0.02) k = i;}); return k;};

// ---------- tło: kolor zmienia się przy każdym zdaniu, wielkie rozmyte emoji dryfują ----------
const Bg: React.FC<{p: LV3Props}> = ({p}) => {
  const {s} = useT();
  const k = curIdx(p.sentences, s);
  const c = p.palette[k % p.palette.length];
  const c2 = p.palette[(k + 1) % p.palette.length];
  const em = p.sentences[k]?.emoji || p.mainEmoji;
  return (
    <AbsoluteFill style={{background: `radial-gradient(110% 70% at 30% 25%, ${c} 0%, #0b0b12 78%)`, overflow: 'hidden'}}>
      <div style={{position: 'absolute', inset: 0, background: `radial-gradient(80% 50% at 85% 90%, ${c2}88 0%, transparent 70%)`}} />
      {[0, 1, 2].map((i) => (
        <div key={i} style={{position: 'absolute', left: [-120, 640, 120][i] + Math.sin(s * 0.6 + i) * 40,
          top: [1420, 120, 1650][i] + Math.cos(s * 0.5 + i * 2) * 50, fontSize: [520, 420, 300][i], opacity: 0.16,
          filter: 'blur(6px)', transform: `rotate(${(i - 1) * 18 + s * 6}deg)`}}>{em}</div>
      ))}
      {/* ziarno / paski dla tekstury */}
      <div style={{position: 'absolute', inset: 0, background: 'repeating-linear-gradient(0deg, rgba(255,255,255,.025) 0 2px, transparent 2px 6px)'}} />
    </AbsoluteFill>
  );
};

// ---------- pasek postępu + chipy ----------
const Top: React.FC<{p: LV3Props}> = ({p}) => {
  const {s} = useT();
  const pr = Math.min(1, s / Math.max(1, p.total - 0.8));
  return (
    <>
      <div style={{position: 'absolute', left: 110, top: 252, width: 860, height: 14, borderRadius: 7, background: 'rgba(255,255,255,.18)'}} />
      <div style={{position: 'absolute', left: 110, top: 252, width: 860 * pr, height: 14, borderRadius: 7, background: YEL, boxShadow: `0 0 18px ${YEL}`}} />
      <div style={{position: 'absolute', left: 110, top: 290, display: 'flex', gap: 14}}>
        <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 34, color: '#111', background: '#fff', padding: '8px 20px', borderRadius: 14}}>📖 {p.title}</div>
        <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 34, color: '#fff', background: RED, padding: '8px 18px', borderRadius: 14}}>{p.part}</div>
      </div>
    </>
  );
};

// ---------- HOOK: od 1. klatki, wielkie słowa wbijane ze wstrząsem ----------
const Hook: React.FC<{p: LV3Props}> = ({p}) => {
  const {f, fps, s} = useT();
  if (s > p.hookEnd + 0.25) return null;
  const out = interpolate(s, [p.hookEnd, p.hookEnd + 0.25], [1, 0], clamp);
  const shake = s < 0.5 ? Math.sin(f * 2.3) * 14 * (1 - s / 0.5) : 0;
  return (
    <AbsoluteFill style={{opacity: out, transform: `translate(${shake}px, ${-shake / 2}px) scale(${1 + (1 - out) * 0.3})`}}>
      <div style={{position: 'absolute', left: 110, width: 860, top: 420, display: 'flex', justifyContent: 'center'}}>
        <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 40, color: '#fff', background: RED, padding: '10px 26px', borderRadius: 16,
          transform: `rotate(-2deg) scale(${1 + 0.25 * (1 - spring({frame: f, fps, config: {damping: 9, mass: 0.5}}))})`, boxShadow: '0 10px 30px rgba(0,0,0,.5)'}}>{p.tag}</div>
      </div>
      <div style={{position: 'absolute', left: 110, width: 860, top: 530, textAlign: 'center'}}>
        {p.hook.map((l, i) => {
          // cały hook widoczny już w klatce 0 (miniatura + pierwsze wrażenie), linie „wbijają się” z przesunięciem
          const sp = spring({frame: f + 3 - i * 3, fps, config: {damping: 10, mass: 0.45}});
          const fs = Math.min(150, Math.floor(1500 / Math.max(6, l.length)));
          return (
            <div key={i} style={{fontFamily: ANTON, fontSize: fs, lineHeight: 1.08, color: i === p.hook.length - 1 ? YEL : '#fff', textShadow: STROKE,
              transform: `scale(${1.15 - 0.15 * sp})`}}>{l}</div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------- emoji sceny ----------
const Emoji: React.FC<{p: LV3Props}> = ({p}) => {
  const {f, fps, s} = useT();
  if (s < p.hookEnd) return null;
  const k = curIdx(p.sentences, s);
  const sc = p.sentences[k];
  const st = Math.round(Math.max(sc.t, p.hookEnd) * fps);
  const sp = spring({frame: f - st, fps, config: {damping: 8, mass: 0.6}});
  return (
    <div style={{position: 'absolute', left: CX - 150, top: 430, width: 300, textAlign: 'center', fontSize: 230,
      transform: `scale(${sp}) rotate(${Math.sin(s * 3) * 6}deg) translateY(${Math.sin(s * 4) * 10}px)`, filter: 'drop-shadow(0 18px 30px rgba(0,0,0,.55))'}}>
      {sc.emoji}
    </div>
  );
};

// ---------- tekst: słowa zdania pojawiają się z lektorem, słowo-klucz na żółtym tle ----------
const Words: React.FC<{p: LV3Props}> = ({p}) => {
  const {f, fps, s} = useT();
  if (s < p.hookEnd) return null;
  const k = curIdx(p.sentences, s);
  const sc = p.sentences[k];
  // pokazujemy max 7 słów: okno przesuwa się z lektorem
  const said = sc.words.filter((w) => w[1] <= s + 0.04);
  const win = said.length > 7 ? said.slice(said.length - ((said.length - 1) % 7) - 1) : said;
  const st = Math.round(sc.t * fps);
  const swipe = interpolate(f - st, [0, 5], [120, 0], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <div style={{position: 'absolute', left: 110, width: 750, top: 800, minHeight: 600, display: 'flex', flexWrap: 'wrap', alignContent: 'flex-start',
      justifyContent: 'center', gap: '6px 18px', transform: `translateX(${swipe}px)`}}>
      {sc.chip && (
        <div style={{width: '100%', textAlign: 'center', marginBottom: 10}}>
          <span style={{fontFamily: INTER, fontWeight: 800, fontSize: 44, color: '#111', background: YEL, padding: '6px 22px', borderRadius: 14}}>{sc.chip}</span>
        </div>
      )}
      {win.map((w, i) => {
        const wf = Math.round(w[1] * fps);
        const sp = spring({frame: f - wf, fps, config: {damping: 11, mass: 0.35}});
        const isKey = sc.key && w[0].toLowerCase().replace(/[^\p{L}]/gu, '').startsWith(sc.key);
        const active = s >= w[1] && s <= w[2] + 0.05;
        const txt = w[0].toUpperCase();
        return (
          <span key={i + w[0] + w[1]} style={{fontFamily: ANTON, fontSize: txt.length > 11 ? 92 : 108, lineHeight: 1.12, color: isKey ? '#111' : active ? YEL : '#fff',
            background: isKey ? YEL : 'transparent', padding: isKey ? '0 14px' : 0, borderRadius: 12, textShadow: isKey ? 'none' : STROKE,
            transform: `scale(${0.6 + 0.4 * sp}) rotate(${isKey ? -2 : 0}deg)`, display: 'inline-block'}}>{txt}</span>
        );
      })}
    </div>
  );
};

// ---------- błysk przy cięciu ----------
const Flash: React.FC<{p: LV3Props}> = ({p}) => {
  const {s} = useT();
  const cut = p.sentences.map((x) => x.t).filter((t) => t > 0.3 && s >= t && s - t < 0.12)[0];
  if (cut === undefined) return null;
  return <AbsoluteFill style={{background: '#fff', opacity: 0.35 * (1 - (s - cut) / 0.12)}} />;
};

// ---------- koniec: zapowiedź następnej części ----------
const End: React.FC<{p: LV3Props}> = ({p}) => {
  const {f, fps, s} = useT();
  const st = p.total - 1.0;
  if (s < st) return null;
  const sp = spring({frame: f - Math.round(st * fps), fps, config: {damping: 9}});
  return (
    <AbsoluteFill style={{background: `rgba(10,10,16,${0.75 * sp})`}}>
      <div style={{position: 'absolute', left: 110, width: 750, top: 760, textAlign: 'center', transform: `scale(${sp})`}}>
        <div style={{fontFamily: ANTON, fontSize: 120, color: YEL, textShadow: STROKE, lineHeight: 1.05}}>{p.endText}</div>
      </div>
    </AbsoluteFill>
  );
};

export const LekturaV3: React.FC<LV3Props> = (p) => {
  const {f, s} = useT();
  const k = curIdx(p.sentences, s);
  const t0 = p.sentences[k]?.t ?? 0;
  const since = s - t0;
  // „punch” kamery przy każdym cięciu + lekki ciągły zoom
  const punch = k > 0 && since < 0.25 ? 0.06 * (1 - since / 0.25) : 0;
  const shake = k > 0 && since < 0.15 ? Math.sin(f * 2.1) * 8 : 0;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{transform: `scale(${1.02 + punch + 0.01 * Math.sin(s)}) translate(${shake}px, 0)`}}>
        <Bg p={p} />
        <Emoji p={p} />
        <Words p={p} />
        <Hook p={p} />
      </AbsoluteFill>
      <Top p={p} />
      <Flash p={p} />
      <End p={p} />
      {p.audio ? <Audio src={staticFile(p.audio)} /> : null}
    </AbsoluteFill>
  );
};
