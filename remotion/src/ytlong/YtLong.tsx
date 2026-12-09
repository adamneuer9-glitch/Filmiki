import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import '@fontsource/anton/400.css';
import '@fontsource/inter/800.css';
import '@fontsource/inter/900.css';

/**
 * Długi film YouTube 16:9 sklejony z pionowych rolek z głosem właściciela.
 * Rolka na środku (608x1080), z boku numer i tytuł rozdziału, rozmyte tło z tej samej rolki,
 * cięcie z "whoosh" + błysk między rozdziałami, plansza końcowa.
 */

export const YTL_FPS = 30;
const FPS = YTL_FPS;
const YEL = '#FFD23F';
const RED = '#FF2D2D';
const ANTON = 'Anton, Impact, sans-serif';
const INTER = 'Inter, system-ui, sans-serif';
const EMOJI = '"Noto Color Emoji", sans-serif';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const OUTRO = 5 * FPS;

export type Ch = {src: string; dur: number; title: string; tag?: string};
export type YtLongProps = {title: string; sub: string; chapters: Ch[]; outro: string};

const frames = (c: Ch) => Math.round(c.dur * FPS);
export const ytlDuration = (p: YtLongProps) => p.chapters.reduce((a, c) => a + frames(c), 0) + OUTRO;

const VW = 608;
const VX = (1920 - VW) / 2;

const Chapter: React.FC<{c: Ch; i: number; n: number; title: string}> = ({c, i, n, title}) => {
  const f = useCurrentFrame();
  const p = spring({frame: f, fps: FPS, config: {damping: 14, stiffness: 260, mass: 0.6}});
  const flash = interpolate(f, [0, 2, 9], [i === 0 ? 0 : 0.9, i === 0 ? 0 : 0.5, 0], cl);
  const len = frames(c);
  const prog = f / len;
  return (
    <AbsoluteFill style={{background: '#0b0b0d', overflow: 'hidden'}}>
      <OffthreadVideo
        src={staticFile(c.src)}
        muted
        style={{position: 'absolute', left: -60, top: -540, width: 2040, height: 3627, filter: 'blur(50px) brightness(.32) saturate(1.4)'}}
      />
      {/* rolka */}
      <div style={{position: 'absolute', left: VX, top: 0, width: VW, height: 1080, boxShadow: '0 0 90px rgba(0,0,0,.8)', transform: `scale(${interpolate(p, [0, 1], [0.94, 1])})`}}>
        <OffthreadVideo src={staticFile(c.src)} style={{width: VW, height: 1080}} />
        <div style={{position: 'absolute', left: 0, bottom: 0, height: 8, width: VW * prog, background: YEL}} />
      </div>
      {/* lewy panel: rozdział */}
      <div style={{position: 'absolute', left: 70, top: 300, width: 520, transform: `translateX(${interpolate(p, [0, 1], [-80, 0])}px)`, opacity: p}}>
        <div style={{fontFamily: INTER, fontWeight: 900, fontSize: 30, color: YEL, letterSpacing: 4}}>
          SPOSÓB {i + 1} / {n}
        </div>
        <div style={{fontFamily: ANTON, fontSize: 78, lineHeight: 1.05, color: '#fff', textTransform: 'uppercase', marginTop: 16, textShadow: '0 6px 0 rgba(0,0,0,.6)'}}>
          {c.title}
        </div>
        {c.tag && (
          <div style={{display: 'inline-block', marginTop: 26, background: RED, color: '#fff', fontFamily: INTER, fontWeight: 900, fontSize: 30, padding: '8px 20px', borderRadius: 12}}>
            {c.tag}
          </div>
        )}
      </div>
      {/* lista rozdziałów */}
      <div style={{position: 'absolute', left: 70, top: 840, display: 'flex', gap: 12}}>
        {Array.from({length: n}).map((_, k) => (
          <div key={k} style={{width: 46, height: 10, borderRadius: 5, background: k < i ? '#ffffff88' : k === i ? YEL : '#ffffff22'}} />
        ))}
      </div>
      {/* prawy panel: tytuł filmu */}
      <div style={{position: 'absolute', left: VX + VW + 70, top: 300, width: 500}}>
        <div style={{fontFamily: ANTON, fontSize: 64, lineHeight: 1.08, color: '#fff', textTransform: 'uppercase'}}>{title}</div>
        <div style={{marginTop: 40, display: 'inline-block', background: '#fff', color: '#111', fontFamily: INTER, fontWeight: 900, fontSize: 28, padding: '10px 20px', borderRadius: 12}}>
          <span style={{fontFamily: EMOJI}}>📎</span> Wzory pism: link w opisie
        </div>
      </div>
      <AbsoluteFill style={{background: '#fff', opacity: flash, pointerEvents: 'none'}} />
    </AbsoluteFill>
  );
};

const Outro: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame();
  const p = spring({frame: f, fps: FPS, config: {damping: 12, stiffness: 220}});
  return (
    <AbsoluteFill style={{background: '#0b0b0d', alignItems: 'center', justifyContent: 'center', textAlign: 'center'}}>
      <div style={{transform: `scale(${interpolate(p, [0, 1], [1.3, 1])})`, opacity: p}}>
        <div style={{fontFamily: ANTON, fontSize: 110, color: '#fff', textTransform: 'uppercase', lineHeight: 1.05, whiteSpace: 'pre-line'}}>{text}</div>
        <div style={{marginTop: 50, display: 'inline-block', background: RED, color: '#fff', fontFamily: INTER, fontWeight: 900, fontSize: 48, padding: '16px 40px', borderRadius: 16}}>
          SUBSKRYBUJ <span style={{fontFamily: EMOJI}}>🔔</span>
        </div>
        <div style={{marginTop: 30, fontFamily: INTER, fontWeight: 800, fontSize: 34, color: '#bbb'}}>Wzory pism i poradnik: link w opisie</div>
      </div>
    </AbsoluteFill>
  );
};

export const YtLong: React.FC<YtLongProps> = ({title, chapters, outro}) => {
  let at = 0;
  const seqs = chapters.map((c, i) => {
    const from = at;
    at += frames(c);
    return (
      <Sequence key={i} from={from} durationInFrames={frames(c)}>
        <Chapter c={c} i={i} n={chapters.length} title={title} />
        {i > 0 && <Audio src={staticFile('sfx2/whoosh.wav')} volume={0.25} />}
      </Sequence>
    );
  });
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {seqs}
      <Sequence from={at}>
        <Outro text={outro} />
        <Audio src={staticFile('sfx2/hit.wav')} volume={0.3} />
      </Sequence>
    </AbsoluteFill>
  );
};

const d = (id: string, dur: number, t: string, tag?: string): Ch => ({src: `ytl/${id}.mp4`, dur, title: t, tag});

export const YTL_BAN: YtLongProps = {
  title: 'Ban na Vinted? Darmowy sposób, który odblokował kilkanaście kont',
  sub: '',
  outro: 'Napisz w komentarzu,\nza co dostałeś bana',
  chapters: [
    d('a1', 17.0, 'Odblokowałem kilkanaście kont'),
    d('a2', 21.166, 'Ban? Bezpłatna pomoc', 'ZA DARMO'),
    d('a3', 16.7, 'Nie pisz odwołania na szybko'),
    d('a4', 25.1, 'Na odwołanie masz 6 miesięcy'),
    d('a5', 16.333, 'Odrzucili odwołanie? To nie koniec'),
    d('a6', 23.55, 'Blokada za komercję, a nie masz firmy'),
  ],
};

export const YTL_KASA: YtLongProps = {
  title: 'Vinted zablokował mi prawie 2800 zł. Tak odzyskałem kasę',
  sub: '',
  outro: 'Ile Vinted trzyma\nTwojej kasy? Napisz',
  chapters: [
    d('b1', 23.466, '2800 zł zablokowane', 'ODBLOKOWANE PO 3 TYG.'),
    d('b2', 9.5, '2776 zł i bank na Litwie'),
    d('b3', 12.376, 'Ban, a kasa w portfelu'),
    d('b4', 18.5, '3 dowody, zanim stracisz dostęp'),
    d('b5', 21.8, 'Środki wstrzymane – co napisać'),
    d('b6', 25.666, 'Błąd przy wypłacie w kółko'),
  ],
};

export const YTL_ZASADY: YtLongProps = {
  title: 'Sprzedajesz dużo na Vinted? Zrób to, zanim dostaniesz bana',
  sub: '',
  outro: 'Która zasada\nCię zaskoczyła?',
  chapters: [
    d('c1', 23.266, 'Dużo sprzedaży bez banów'),
    d('c2', 16.7, 'Dowód wysyłki dla supportu'),
    d('c3', 11.333, 'Oryginał usunięty jako podróbka'),
    d('c4', 10.9, 'Udowodnij oryginał w 30 sekund'),
    d('c5', 9.636, 'Ogłoszenie utknęło na sprawdzaniu'),
    d('c6', 15.533, 'DAC7: Vinted wysyła dane do skarbówki'),
    d('c7', 21.9, 'Czy płacisz podatek od Vinted?'),
  ],
};
