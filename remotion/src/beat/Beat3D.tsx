import React from 'react';
import {AbsoluteFill, Audio, Easing, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import '@fontsource/barlow-condensed/latin-ext-900.css';
import '@fontsource/barlow-condensed/latin-900.css';
import '@fontsource/playfair-display/500.css';
import '@fontsource/playfair-display/latin-ext-500.css';
import '@fontsource/inter/800.css';
import '@fontsource/inter/600.css';
import '@fontsource/inter/latin-ext-800.css';
import '@fontsource/inter/latin-ext-600.css';

/** Rolki 3D (26.12.2026): sceny z Blendera (tools/b3d), montaż, napisy, przecieki światła i dźwięk tutaj. */
export const B3_KLASA = 620, B3_STOS = 600;
const C = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const, out = Easing.bezier(0.16, 1, 0.3, 1);
const ip = (f: number, a: number[], b: number[], easing?: (n: number) => number) => interpolate(f, a, b, {...C, easing});
const BAR = '"Barlow Condensed", sans-serif', INT = 'Inter, sans-serif';
const Clip: React.FC<{n: string}> = ({n}) => <OffthreadVideo muted src={staticFile(`b3d/${n}.mp4`)} style={{width: '100%', height: '100%'}} />;
/** Przeciek światła jak z kliszy: pomarańczowe plamy + krótki biały szczyt na cięciu. */
const Leak: React.FC<{at: number; pre?: number; post?: number; h?: number}> = ({at, pre = 14, post = 12, h = 22}) => {
  const f = useCurrentFrame(); if (f < at - pre || f > at + post) return null;
  const k = ip(f, [at - pre, at, at + post], [0, 1, 0]), m = f - at;
  return (
    <AbsoluteFill style={{mixBlendMode: 'screen'}}>
      <AbsoluteFill style={{opacity: k, background: `radial-gradient(ellipse 70% 60% at ${95 - (m + pre) * 3}% ${22 + m}%, hsl(${h} 100% 55%) 0%, transparent 70%), radial-gradient(ellipse 60% 70% at ${(m + pre) * 3}% ${80 - m * 1.4}%, hsl(${h - 14} 100% 45%) 0%, transparent 72%)`}} />
      <AbsoluteFill style={{background: '#fff3df', opacity: ip(f, [at - 4, at, at + 6], [0, 0.95, 0])}} />
    </AbsoluteFill>
  );
};
const Vig: React.FC<{k?: number}> = ({k = 0.5}) => <AbsoluteFill style={{background: `radial-gradient(ellipse 75% 70% at 50% 45%, transparent 55%, rgba(0,0,0,${k}) 100%)`}} />;
const JOKES = ['„W tym roku\nsię uczę”', '3 dni później', '„Dzisiaj jest\nkartkówka?!”', 'Streszczenie\no 23:58', 'Spóźnienie\nnr 47', '„Kto chętny\ndo tablicy?”', 'Śmiech, kiedy\nnie wolno', 'I ta jedna ekipa'];
const CREDITS = [['', 'KLASA 2026'], ['', 'Film, na który\nnikt się nie zapisał'], ['W roli głównej', 'Ty'], ['W pozostałych rolach', 'ostatnia ławka'], ['Reżyseria', 'plan lekcji'], ['Scenariusz', 'kartkówka\nz zaskoczenia'], ['Kostiumy', 'ta sama bluza'], ['Muzyka', 'dzwonek na przerwę'], ['Efekty specjalne', '„zapomniałem\nzeszytu”'], ['Konsultant naukowy', 'streszczenie'], ['Ucierpiała tylko', 'średnia'], ['Ciąg dalszy', '2027']];
export const Klasa3D: React.FC = () => {
  const f = useCurrentFrame(), D = 240, E = 560, k = Math.min(7, Math.max(0, Math.floor((f - D) / 40))), l = (f - D) % 40, punch = 1 + 0.07 * Math.exp(-l / 4);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Audio src={staticFile('beat/olowki3d.mp3')} />
      <Sequence durationInFrames={D}><Clip n="zegnaj" /></Sequence>
      {f < D && <div style={{position: 'absolute', top: 262, width: '100%', textAlign: 'center', fontFamily: INT, fontWeight: 600, fontSize: 46, letterSpacing: 1, color: '#fff', textShadow: '0 2px 18px rgba(0,0,0,.8)', opacity: ip(f, [0, 6, 78, 92], [1, 1, 1, 0])}}>2026 musi już iść…</div>}
      {f < D && <div style={{position: 'absolute', top: 262, width: '100%', textAlign: 'center', fontFamily: INT, fontWeight: 600, fontSize: 46, letterSpacing: 1, color: '#fff', textShadow: '0 2px 18px rgba(0,0,0,.8)', opacity: ip(f, [118, 130, 200, 214], [0, 1, 1, 0])}}>„Teraz twoja kolej”</div>}
      {f >= D && (
        <>
          <Sequence from={D} durationInFrames={E - D}><AbsoluteFill style={{transform: `scale(${punch})`}}><Clip n="wspomnienia" /></AbsoluteFill></Sequence>
          {f < E && <>
            <AbsoluteFill style={{background: 'linear-gradient(90deg, transparent 46%, rgba(0,0,0,.72) 74%, rgba(0,0,0,.92) 100%)', opacity: k === 2 ? 0.15 : 1}} />
            <div style={{position: 'absolute', left: 112, top: 236, width: 560, whiteSpace: 'pre-line', fontFamily: BAR, fontWeight: 900, fontSize: 78, lineHeight: 1.04, color: '#fff', textShadow: '0 3px 0 rgba(0,0,0,.35), 0 6px 30px rgba(0,0,0,.7)', opacity: ip(l, [0, 3], [0, 1]), transform: `translateY(${ip(l, [0, 9], [26, 0], out)}px)`}}>{JOKES[k]}</div>
            <div style={{position: 'absolute', left: 560, width: 360, top: 0, height: 1920, perspective: 900, overflow: 'hidden', opacity: k === 2 ? 0 : 1}}>
              <div style={{position: 'absolute', width: '100%', top: 1180 - (f - D) * 5.1, textAlign: 'center', transform: `rotateY(-24deg) rotateZ(${-5 + (f - D) * 0.022}deg)`, color: '#fff', fontFamily: INT, whiteSpace: 'pre-line'}}>
                {CREDITS.map(([a, b], i) => <div key={i} style={{marginBottom: 58}}>{a && <div style={{fontSize: 24, fontWeight: 600, opacity: 0.72, marginBottom: 6}}>{a}</div>}<div style={{fontSize: i ? 32 : 46, fontWeight: 800, lineHeight: 1.22, color: i ? '#fff' : '#ffd24d'}}>{b}</div></div>)}
              </div>
            </div>
          </>}
          {f >= E && <Sequence from={E}><AbsoluteFill style={{transform: `scale(${1.04 + (f - E) * 0.0012})`}}><Clip n="ekipa" /></AbsoluteFill><AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.78) 0%, rgba(0,0,0,.15) 42%, transparent 60%)'}} />
            <div style={{position: 'absolute', top: 262, left: 100, width: 880, textAlign: 'center', fontFamily: BAR, fontWeight: 900, fontSize: 118, lineHeight: 1, color: '#fff', whiteSpace: 'pre-line', textShadow: '0 8px 40px #000', transform: `scale(${1 + 0.1 * Math.exp(-(f - E) / 4)})`}}>{'OZNACZ\nSWOJĄ EKIPĘ'}</div></Sequence>}
        </>
      )}
      <Vig /><Leak at={D} pre={20} post={14} />{[1, 2, 3, 4, 5, 6, 7].map((j) => <AbsoluteFill key={j} style={{background: '#fff', mixBlendMode: 'screen', opacity: f >= D + j * 40 ? 0.4 * Math.exp(-(f - D - j * 40) / 2) : 0}} />)}<Leak at={E} pre={8} post={12} h={30} />
    </AbsoluteFill>
  );
};
export const Stos3D: React.FC<{dni: number; data: string}> = ({dni, data}) => {
  const f = useCurrentFrame(), n = Math.round(ip(f, [120, 162], [365, dni], out)), p = (f - 120) % 15, bk = Math.min(10, Math.floor((f - 240) / 30) + 1), l = (f - 240) % 30;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Audio src={staticFile('beat/tunel3d.mp3')} />
      <Sequence durationInFrames={240}><Clip n="tunel" /></Sequence>
      {f >= 120 && f < 240 && <>
        <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 46%, rgba(5,0,2,.93) 22%, rgba(5,0,2,.5) 48%, transparent 78%)'}} />
        <div style={{position: 'absolute', top: 480, width: '100%', textAlign: 'center', color: '#fff', fontFamily: BAR, fontWeight: 900, transform: `scale(${1 + 0.035 * Math.exp(-p / 3)})`}}>
          <div style={{fontSize: 92, letterSpacing: 4}}>MATURA ZA</div>
          <div style={{fontSize: 470, lineHeight: 0.98, background: 'linear-gradient(180deg,#fff 15%,#ff7d8f 60%,#ff2447 100%)', WebkitBackgroundClip: 'text', color: 'transparent', filter: 'drop-shadow(0 0 46px rgba(255,40,75,.75))', fontVariantNumeric: 'tabular-nums'}}>{n}</div>
          <div style={{fontSize: 92, letterSpacing: 4}}>DNI</div><div style={{fontFamily: INT, fontWeight: 600, fontSize: 32, opacity: 0.75, marginTop: 26}}>{data}</div>
        </div></>}
      <Sequence from={234}><AbsoluteFill style={{opacity: f >= 240 ? 1 : 0}}><Clip n="stos" /></AbsoluteFill></Sequence>
      {f >= 240 && f < 540 && <div style={{position: 'absolute', left: 112, top: 250, display: 'flex', alignItems: 'baseline', gap: 18, fontFamily: BAR, fontWeight: 900, color: '#fff', textShadow: '0 4px 26px rgba(0,0,0,.8)'}}><span style={{fontSize: 150, lineHeight: 1, display: 'inline-block', transform: `scale(${1 + 0.22 * Math.exp(-l / 3)})`, transformOrigin: '0 100%'}}>{bk}</span><span style={{fontSize: 62, opacity: 0.85}}>/ 10 · znasz?</span></div>}
      {f >= 540 && <><AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.86) 0%, rgba(0,0,0,.3) 34%, transparent 50%)', opacity: ip(f, [540, 548], [0, 1])}} /><div style={{position: 'absolute', top: 250, width: '100%', textAlign: 'center', fontFamily: BAR, fontWeight: 900, fontSize: 132, lineHeight: 1, color: '#fff', textShadow: '0 8px 40px #000', transform: `scale(${1 + 0.12 * Math.exp(-(f - 540) / 4)})`}}>ILE MASZ Z 10?<div style={{fontFamily: INT, fontWeight: 600, fontSize: 40, marginTop: 20}}>Napisz szczerze w komentarzu</div></div></>}
      <Vig k={0.4} />{[60, 120].map((a) => <AbsoluteFill key={a} style={{background: a === 60 ? '#fff' : '#ff2447', opacity: f >= a ? 0.85 * Math.exp(-(f - a) / 2.5) : 0}} />)}<Leak at={240} pre={10} />
    </AbsoluteFill>
  );
};
// ================================================================ SŁOWA: małe, eleganckie litery na rozmytych przeciekach światła
export const B3_SLOWA = 720;
const WS: [string, number][] = [['nie', 1], ['wszystko', 1], ['w tym roku', 1], ['się udało', 3], ['były', 1], ['gorsze', 1], ['oceny', 2], ['gorsze', 1], ['dni', 3], ['i noce', 1], ['kiedy', 1], ['było', 1], ['za dużo', 3], ['ale', 2], ['dalej', 1], ['tu jesteś', 3], ['i to', 1], ['też', 1], ['się', 1], ['liczy', 4]];
/** tło, 3 kolory plam, kolor liter; zmiana na początku każdej części zdania */
const LK: [number, string, string[], string][] = [[0, '#e9dcc8', ['#ffffff', '#d9b48a', '#c79a78'], '#2a1c14'], [4, '#0d0c10', ['#5a2a1c', '#c96a35', '#2a2f4a'], '#f7efe4'], [9, '#1c0d18', ['#7a2b4c', '#d9775a', '#3a1b44'], '#f9ece6'], [13, '#1d2114', ['#7d7f3f', '#e2b45c', '#3b4a30'], '#fbf4e2'], [16, '#efe2cc', ['#fffaf0', '#f0b98a', '#e2a07c'], '#2a1c14']];
export const Slowa3: React.FC = () => {
  const f = useCurrentFrame(), B = 18, st: number[] = []; let b = 0; for (const x of WS) { st.push(b * B); b += x[1]; }
  const end = b * B, i = f >= end ? WS.length : st.filter((s) => f >= s).length - 1, li = LK.filter((x) => i >= x[0]).length - 1, L = LK[li], cut = st[L[0]], l = i < WS.length ? f - st[i] : f - end, dl = i < WS.length ? WS[i][1] * B : 100, word = i < WS.length ? WS[i][0] : 'wyślij to komuś,\nkto miał ciężki rok', light = L[3] === '#2a1c14';
  const px = [0.0, 0.35, -0.25][i % 3] * 90, big = dl >= 54;
  return (
    <AbsoluteFill style={{background: L[1]}}>
      <Audio src={staticFile('beat/slowa.mp3')} />
      <AbsoluteFill style={{transform: `scale(${1.15 + 0.0009 * (f - cut)})`}}>
        {L[2].map((c, q) => { const a = f / (58 + q * 13) + q * 2.2 + li * 1.7; return <div key={q} style={{position: 'absolute', left: 540 + Math.cos(a) * 420 - 380, top: 960 + Math.sin(a * 0.8 + q) * 760 - 620, width: 760, height: 1240, borderRadius: '50%', background: c, opacity: light ? 0.75 : 0.62, filter: 'blur(150px)', transform: `rotate(${28 * q - 30 + Math.sin(a) * 25}deg)`}} />; })}
        <div style={{position: 'absolute', left: -300 + ((f * 7) % 1700), top: -200, width: 170, height: 2400, background: light ? '#fff' : L[2][1], opacity: light ? 0.35 : 0.3, filter: 'blur(80px)', transform: 'rotate(17deg)'}} />
      </AbsoluteFill>
      <div style={{position: 'absolute', left: 60, width: 880, top: 0, height: 1720, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `translateX(${i < WS.length ? px : 0}px)`}}>
        <div style={{fontFamily: '"Playfair Display", serif', fontWeight: 500, fontSize: i >= WS.length ? 66 : big ? 112 : 92, lineHeight: 1.4, textAlign: 'center', whiteSpace: 'pre', color: L[3], letterSpacing: interpolate(l, [0, dl], [0, big ? 9 : 4]), textShadow: light ? 'none' : '0 0 34px rgba(255,220,180,.45)'}}>
          {word.split('').map((c, j) => { const k = ip(l - j * 0.7, [0, 7], [0, 1], out); return c === '\n' ? <br key={j} /> : <span key={j} style={{display: 'inline-block', whiteSpace: 'pre', opacity: k, filter: k < 1 ? `blur(${(1 - k) * 14}px)` : undefined, transform: `translateY(${(1 - k) * 16}px)`}}>{c}</span>; })}
        </div>
      </div>
      <svg width="1080" height="1920" style={{position: 'absolute', opacity: light ? 0.16 : 0.2, mixBlendMode: 'overlay'}}><filter id="gr"><feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="2" seed={f % 24} /><feColorMatrix type="saturate" values="0" /></filter><rect width="1080" height="1920" filter="url(#gr)" /></svg>
      <Vig k={light ? 0.22 : 0.6} />{LK.slice(1).map((x, j) => <Leak key={j} at={st[x[0]]} pre={9} post={11} h={[20, 345, 38, 28][j]} />)}
    </AbsoluteFill>
  );
};
