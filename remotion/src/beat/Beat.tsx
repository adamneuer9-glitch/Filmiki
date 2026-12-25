import React from 'react';
import {AbsoluteFill, Audio, Easing, interpolate, random, staticFile, useCurrentFrame} from 'remotion';
import '@fontsource/barlow-condensed/latin-ext-900.css';
import '@fontsource/barlow-condensed/latin-900.css';
import '@fontsource/playfair-display/latin-ext-600.css';
import '@fontsource/playfair-display/latin-600.css';
import '@fontsource/inter/800.css';
import '@fontsource/inter/600.css';

/**
 * Rolki „w rytm” (25.12.2026): mechanika z @cctemplatessz (scenka → błysk → cięcia w bit, napisy końcowe,
 * tunel z liter, słowa w bit, mem, ekran ładowania), ale własne rysunki, teksty i muzyka (tools/beat_muzyka.py).
 * 30 fps, bit = całkowita liczba klatek. Treść trzymamy w x 80–920, y 230–1450.
 */
export const BEAT_FPS = 30;
export const B_OLOWKI = 780, B_TUNEL = 600, B_SLOWA = 720, B_MOZG = 448, B_LADOWANIE = 450;
const C = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const out = Easing.bezier(0.16, 1, 0.3, 1);
const io = Easing.bezier(0.65, 0, 0.35, 1);
const ip = (f: number, a: number[], b: number[], easing?: (n: number) => number) => interpolate(f, a, b, {...C, easing});
const ANTON = '"Barlow Condensed", sans-serif', INTER = 'Inter, sans-serif', SERIF = '"Playfair Display", serif';
const Snd: React.FC<{n: string}> = ({n}) => <Audio src={staticFile(`beat/${n}.mp3`)} />;
const Flash: React.FC<{at: number; len?: number; c?: string}> = ({at, len = 9, c = '#fff'}) => {
  const f = useCurrentFrame();
  return f < at - 4 || f > at + len ? null : <AbsoluteFill style={{background: c, opacity: ip(f, [at - 4, at, at + len], [0, 1, 0])}} />;
};
const Vig = () => <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, transparent 45%, rgba(0,0,0,.55) 100%)'}} />;
/** Uderzenie na każdym cięciu: szybki zoom + drganie. */
const hit = (l: number, k = 1) => `scale(${1 + 0.16 * k * Math.exp(-l / 2.6)}) rotate(${Math.sin(l * 2.2) * 1.6 * k * Math.exp(-l / 3)}deg)`;
const T: React.FC<{children: React.ReactNode; y: number; size: number; c?: string; font?: string; w?: number; x?: number; style?: React.CSSProperties}> = ({children, y, size, c = '#fff', font = ANTON, w = 840, x = 80, style}) => (
  <div style={{position: 'absolute', left: x, width: w, top: y, textAlign: 'center', color: c, fontFamily: font, fontWeight: font === ANTON ? 900 : undefined, fontSize: size, lineHeight: 1.12, whiteSpace: 'pre-line', ...style}}>{children}</div>
);

// ================================================================ 1. OŁÓWKI: 2026 żegna się z 2027 → cięcia + napisy końcowe
const Pencil: React.FC<{x: number; y: number; len: number; year: string; old?: boolean; mood: 'smile' | 'sad' | 'closed'; tear?: number; tilt?: number; arm?: number; dir?: 1 | -1; op?: number; bob?: number}> =
  ({x, y, len, year, old, mood, tear = 0, tilt = 0, arm = 0, dir = 1, op = 1, bob = 0}) => {
    const w = 150, body = old ? ['#c98a2b', '#e0a640', '#b0741d'] : ['#f2b01e', '#ffd257', '#d99412'];
    const ey = -len + 95, arm0 = -len * 0.5 + 40, ax = dir * (75 + 120 * arm), ay = arm0 + 70 - 90 * arm;
    return (
      <g transform={`translate(${x} ${y + bob}) rotate(${tilt})`} opacity={op}>
        <ellipse cx={0} cy={86} rx={95} ry={16} fill="rgba(0,0,0,.45)" />
        <path d="M-32 0 L-36 78 M32 0 L36 78" stroke="#2a1c14" strokeWidth={13} strokeLinecap="round" />
        <path d="M-36 78 h-24 M36 78 h24" stroke="#2a1c14" strokeWidth={15} strokeLinecap="round" />
        <path d={`M${-dir * 70} ${arm0} q ${-dir * 45} 40 ${-dir * 32} 100`} stroke="#2a1c14" strokeWidth={13} fill="none" strokeLinecap="round" />
        <rect x={-w / 2} y={-len} width={50} height={len - 40} fill={body[0]} />
        <rect x={-25} y={-len} width={50} height={len - 40} fill={body[1]} />
        <rect x={25} y={-len} width={50} height={len - 40} fill={body[2]} />
        <rect x={-w / 2} y={-42} width={w} height={26} fill="#b9bcc6" /><rect x={-w / 2} y={-34} width={w} height={5} fill="#80838e" />
        <rect x={-w / 2} y={-18} width={w} height={34} rx={12} fill={old ? '#b06a70' : '#ff8d98'} />
        <path d={`M${-w / 2} ${-len} l25 14 l25 -14 l25 14 l25 -14 l25 14 l25 -14 L${old ? 30 : 13} ${-len - (old ? 62 : 118)} L${old ? -34 : -13} ${-len - (old ? 54 : 118)} Z`} fill="#f0cf9e" />
        <path d={old ? `M-34 ${-len - 54} L30 ${-len - 62} L22 ${-len - 74} L-20 ${-len - 72} Z` : `M-13 ${-len - 118} L13 ${-len - 118} L0 ${-len - 160} Z`} fill="#2b2b33" />
        {old && <path d={`M-75 ${-len + 200} l22 10 l-22 12 M75 ${-len + 40} l-18 8 l18 10 M-20 ${-len + 28} l14 9`} stroke="#6d430f" strokeWidth={6} fill="none" />}
        {[-32, 32].map((e) => mood === 'closed'
          ? <path key={e} d={`M${e - 17} ${ey} q17 14 34 0`} stroke="#22140c" strokeWidth={7} fill="none" strokeLinecap="round" />
          : <g key={e}><circle cx={e} cy={ey} r={21} fill="#fff" /><circle cx={e + dir * 6} cy={ey + 3} r={11} fill="#22140c" /><circle cx={e + dir * 6 + 4} cy={ey - 1} r={4} fill="#fff" /></g>)}
        {old && [-32, 32].map((e) => <path key={'b' + e} d={`M${e - 16} ${ey + 30} q16 9 32 0`} stroke="#7a4b12" strokeWidth={5} fill="none" />)}
        <path d={mood === 'sad' ? `M-20 ${ey + 60} q20 -20 40 0` : `M-20 ${ey + 48} q20 22 40 0`} stroke="#22140c" strokeWidth={7} fill="none" strokeLinecap="round" />
        {tear > 0 && tear < 1 && <path d={`M${32} ${ey + 24 + tear * 90} q12 20 0 26 q-12 -6 0 -26`} fill="#7cc8ff" opacity={1 - tear * 0.6} />}
        <text x={0} y={-Math.max(68, len * 0.28)} textAnchor="middle" fontFamily="Barlow Condensed" fontWeight={900} fontSize={58} fill="#4a2b0a">{year}</text>
        <path d={`M${dir * 70} ${arm0} Q ${dir * (100 + 60 * arm)} ${arm0 + 60 - 20 * arm} ${ax + dir * 20} ${ay}`} stroke="#2a1c14" strokeWidth={13} fill="none" strokeLinecap="round" />
      </g>
    );
  };

const CARDS: [string, string, string][] = [
  ['#5b21b6', '📚', '„W TYM ROKU\nSIĘ UCZĘ”'], ['#ea580c', '🛌', '3 DNI PÓŹNIEJ'], ['#0f766e', '😳', '„DZISIAJ JEST\nKARTKÓWKA?!”'],
  ['#be123c', '🌙', 'STRESZCZENIE\nO 23:58'], ['#4d7c0f', '🙏', '„PODNIESIE MI\nPANI NA 3?”'], ['#1d4ed8', '🚌', 'SPÓŹNIENIE\nNR 47'],
  ['#a21caf', '📱', '„WYŚLIJ MI\nMATMĘ”'], ['#b45309', '🥪', 'PRZERWA:\nCAŁE 10 MINUT'], ['#0e7490', '🧍', '„KTO CHĘTNY\nDO TABLICY?”'],
  ['#9f1239', '👀', 'NAGLE WSZYSCY\nPATRZĄ W PODŁOGĘ'], ['#3730a3', '😂', 'ŚMIECH, KIEDY\nNIE WOLNO'], ['#166534', '🫶', 'I TA JEDNA\nEKIPA'],
];
const CREDITS = ['KLASA 2026', 'Film, na który\nnikt się nie zapisał', 'W roli głównej\nTY', 'W pozostałych rolach\nostatnia ławka', 'Reżyseria\nplan lekcji', 'Scenariusz\nkartkówka z zaskoczenia', 'Kostiumy\nta sama bluza', 'Muzyka\ndzwonek na przerwę', 'Zdjęcia\nzadania z grupy klasowej', 'Efekty specjalne\n„zapomniałem zeszytu”', 'Konsultant naukowy\nstreszczenie', 'Podczas kręcenia\nucierpiała tylko średnia', 'Ciąg dalszy\n2027'];
export const Olowki: React.FC = () => {
  const f = useCurrentFrame(), D = 240;
  const near = ip(f, [30, 85], [0, 1], io), hug = ip(f, [75, 100], [0, 1], io), gone = ip(f, [150, 192], [0, 1]);
  const oldX = 270 + near * 185, cam = 1 + 0.05 * ip(f, [0, 190], [0, 1]) + 0.42 * ip(f, [196, 232], [0, 1], io);
  const k = Math.min(11, Math.floor((f - D) / 40)), l = (f - D) % 20, [bg, em, tx] = CARDS[Math.max(0, k)];
  return (
    <AbsoluteFill style={{background: '#0d0b12'}}>
      <Snd n="olowki" />
      {f < D && (
        <AbsoluteFill style={{transform: `scale(${cam})`, transformOrigin: '620px 760px'}}>
          <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 42%, #6b4423 0%, #2c1a10 48%, #120a08 100%)'}} />
          <svg width={1080} height={1920} style={{position: 'absolute'}}>
            {[...Array(22)].map((_, i) => { const p = random('d' + i); return <circle key={i} cx={random('x' + i) * 1080} cy={(1500 * p - f * (0.6 + p) + 3000) % 1500} r={4 + 12 * random('r' + i)} fill="#ffcf87" opacity={0.08 + 0.12 * p} />; })}
            <rect x={0} y={1236} width={1080} height={700} fill="#3a2212" /><rect x={0} y={1236} width={1080} height={8} fill="#7a4d29" />
            <Pencil x={735 - hug * 60} y={1160} len={560} year="2027" mood={f > 205 ? 'smile' : f > 150 ? 'sad' : hug > 0.5 ? 'closed' : 'smile'} dir={-1} arm={hug * (1 - gone)} tilt={-4 * hug * (1 - gone)} tear={ip(f, [168, 205], [0, 1])} bob={Math.sin(f / 9) * 3} />
            <Pencil x={oldX} y={1160} len={310} year="2026" old mood={hug > 0.5 && f < 135 ? 'closed' : f > 135 ? 'smile' : 'sad'} dir={1} arm={hug * (1 - gone)} tilt={5 * hug * (1 - gone)} op={1 - gone} bob={-Math.abs(Math.sin(f / 5)) * 14 * (near > 0 && near < 1 ? 1 : 0)} />
            {gone > 0 && [...Array(70)].map((_, i) => { const a = random('a' + i), b = random('b' + i), t = Math.max(0, gone * 1.5 - b * 0.5); return <path key={i} d="M0 0 q14 -16 28 0 q-14 8 -28 0" fill={a > 0.5 ? '#e0a640' : '#f0cf9e'} opacity={t > 0 ? Math.max(0, 1 - t) : 0} transform={`translate(${oldX - 80 + a * 160 - t * 260 * a} ${1130 - b * 290 - t * 420}) rotate(${t * 500 * a})`} />; })}
          </svg>
          <Vig />
        </AbsoluteFill>
      )}
      {f < 196 && <T y={300} size={82} style={{textShadow: '0 6px 30px #000', opacity: ip(f, [180, 195], [1, 0])}}>{f < 100 ? '2026 MUSI JUŻ IŚĆ' : '„TERAZ TWOJA KOLEJ”'}</T>}
      {f >= D && f < 720 && (
        <AbsoluteFill style={{background: bg}}>
          <AbsoluteFill style={{transform: hit((f - D) % 40, 1), background: `radial-gradient(circle at 36% 45%, transparent 30%, rgba(0,0,0,.6) 100%)`}}>
            <div style={{position: 'absolute', left: 60, width: 590, top: 560, textAlign: 'center', fontSize: 270, lineHeight: 1.1, transform: `scale(${1 + 0.1 * Math.exp(-l / 4)}) rotate(${(k % 2 ? 1 : -1) * 5}deg)`}}>{em}</div>
            <T x={60} w={590} y={900} size={tx.length > 24 ? 74 : 86} style={{textShadow: '0 5px 0 rgba(0,0,0,.35)'}}>{tx}</T>
          </AbsoluteFill>
          <div style={{position: 'absolute', left: 640, top: 0, width: 440, height: 1920, background: 'linear-gradient(90deg, transparent, rgba(0,0,0,.85) 45%)'}} />
          <div style={{position: 'absolute', left: 672, width: 268, top: 1250 - (f - D) * 4.6, textAlign: 'center', fontFamily: INTER, fontWeight: 600, color: '#fff', fontSize: 27, lineHeight: 1.35}}>
            {CREDITS.map((c, i) => { const [a, ...r] = c.split('\n'); return <div key={i} style={{marginBottom: 62, whiteSpace: 'pre-line'}}>{i === 0 ? <b style={{fontSize: 42, color: '#ffd84d', fontFamily: ANTON, fontWeight: 900}}>{c}</b> : i === 1 ? c : <><span style={{opacity: 0.65, fontSize: 23}}>{a}</span>{'\n'}<b style={{fontWeight: 800}}>{r.join('\n')}</b></>}</div>; })}
          </div>
        </AbsoluteFill>
      )}
      {f >= 720 && <AbsoluteFill style={{background: '#ffd84d'}}><div style={{transform: hit(f - 720)}}><T y={600} size={150} c="#17130a">{'OZNACZ\nSWOJĄ KLASĘ'}</T><T y={1010} size={52} c="#17130a" font={INTER} style={{fontWeight: 800}}>i widzimy się w 2027</T></div></AbsoluteFill>}
      <Flash at={D} /><Flash at={720} len={6} />
    </AbsoluteFill>
  );
};

// ================================================================ 2. TUNEL z liter + odliczanie do matury + lektury w bit
const Tunnel: React.FC<{text: string; f: number; fg: string; bg: string}> = ({text, f, fg, bg}) => (
  <AbsoluteFill style={{background: bg}}>
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      {[...Array(13)].map((_, i) => {
        const p = ((i + f / 13) % 13) / 13, r = 26 * Math.pow(52, p), id = `t${i}`, per = 2 * Math.PI * r, fs = r * 0.3;
        const n = Math.max(1, Math.round(per / (text.length * fs * 0.5)));
        return (
          <g key={i} transform={`translate(500 880) scale(1 1.12) rotate(${f * (i % 2 ? 0.9 : -0.9) + i * 40})`} opacity={ip(p, [0, 0.15, 0.95, 1], [0, 1, 1, 0])}>
            <path id={id} d={`M ${-r} 0 A ${r} ${r} 0 1 1 ${r} 0 A ${r} ${r} 0 1 1 ${-r} 0`} fill="none" />
            <text fontFamily="Barlow Condensed" fontWeight={900} fontSize={fs} fill={fg} textLength={per * 0.985} lengthAdjust="spacingAndGlyphs"><textPath href={`#${id}`}>{(text + ' • ').repeat(n)}</textPath></text>
          </g>
        );
      })}
      <circle cx={500} cy={880} r={36} fill={bg} />
    </svg>
  </AbsoluteFill>
);
const LEKT = ['LALKA', 'WESELE', 'DZIADY CZ. III', 'ZBRODNIA I KARA', 'PAN TADEUSZ', 'ANTYGONA', 'MAKBET', 'PRZEDWIOŚNIE', 'FERDYDURKE', 'TANGO'];
const LC = ['#ff3b5c', '#ffd21f', '#1fd1ff', '#8b5cff', '#35e08a', '#ff8a1f', '#ff4fd8', '#5b8cff', '#c6ff3d', '#ff5a3c'];
export const Tunel: React.FC<{dni: number; data: string}> = ({dni, data}) => {
  const f = useCurrentFrame(), n = Math.round(ip(f, [120, 165], [365, dni], out)), li = Math.floor((f - 240) / 30), l = (f - 240) % 30;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Snd n="tunel" />
      {f < 60 && <Tunnel text="ŻEGNAJ 2026" f={f} fg="#fff" bg="#000" />}
      {f >= 60 && f < 120 && <Tunnel text="WITAJ 2027" f={f * 1.6} fg="#000" bg="#fff" />}
      {f >= 120 && f < 240 && (
        <>
          <Tunnel text="MATURA 2027" f={f * 2} fg="#5a0f1d" bg="#0b0506" />
          <div style={{transform: hit((f - 120) % 15, 0.35), transformOrigin: '500px 880px'}}>
            <T y={480} size={92}>MATURA ZA</T>
            <T y={560} size={430} c="#ff3b5c" style={{textShadow: '0 0 70px rgba(255,59,92,.8)', lineHeight: 1.2}}>{n}</T>
            <T y={1090} size={92}>DNI</T><T y={1225} size={34} font={INTER} c="#ffffffcc" style={{fontWeight: 600}}>{data}</T>
          </div>
        </>
      )}
      {f >= 240 && f < 540 && (
        <AbsoluteFill style={{background: LC[li]}}>
          <div style={{transform: hit(l, 1.2), transformOrigin: '500px 850px'}}>
            {[-3, -2, -1, 0, 1, 2, 3].map((r) => <T key={r} y={720 + r * 205} size={LEKT[li].length > 11 ? 122 : 172} c={r === 0 ? '#0b0b10' : 'transparent'} style={{WebkitTextStroke: r === 0 ? undefined : '3px rgba(11,11,16,.45)', whiteSpace: 'nowrap', transform: r === 0 ? undefined : `translateX(${(r % 2 ? 1 : -1) * l * 7}px)`}}>{LEKT[li]}</T>)}
          </div>
          <div style={{position: 'absolute', left: 80, top: 262, background: '#0b0b10', color: '#fff', fontFamily: INTER, fontWeight: 800, fontSize: 40, padding: '14px 30px', borderRadius: 50}}>Liczysz przeczytane? {li + 1}/10</div>
        </AbsoluteFill>
      )}
      {f >= 540 && <AbsoluteFill style={{background: '#0b0506'}}><div style={{transform: hit(f - 540)}}><T y={540} size={150}>{'ILE MASZ\nZ 10?'}</T><T y={950} size={58} c="#ff8fa1" font={INTER} style={{fontWeight: 800}}>{'Napisz szczerze\nw komentarzu'}</T></div></AbsoluteFill>}
      <Flash at={120} c="#ff3b5c" /><Flash at={240} /><Flash at={540} len={6} />
    </AbsoluteFill>
  );
};

// ================================================================ 3. SŁOWA w bit na miękkim gradiencie
const W: [string, number][] = [['nie', 1], ['wszystko', 1], ['w tym roku', 1], ['się udało', 3], ['były', 1], ['gorsze', 1], ['oceny', 2], ['gorsze', 1], ['dni', 3],
  ['i noce', 1], ['kiedy', 1], ['było', 1], ['za dużo', 3], ['ale', 2], ['dalej', 1], ['tu jesteś', 3], ['i to', 1], ['też', 1], ['się', 1], ['liczy', 4]];
const PAL = [['#e9c9a8', '#c98f63', '#a5583f'], ['#3b4d6b', '#7a5a7e', '#c9828a'], ['#1c2a33', '#31555a', '#a5694a'], ['#5a2742', '#a8455a', '#f0a07a'], ['#f4dcc0', '#f0b48c', '#d97c6a']];
export const Slowa: React.FC = () => {
  const f = useCurrentFrame(), B = 18; let b = 0, w = '', s = 0, d = 1, i = -1;
  for (let j = 0; j < W.length; j++) { if (f >= b * B) { w = W[j][0]; s = b * B; d = W[j][1] * B; i = j; } b += W[j][1]; }
  const end = b * B, sec = i < 4 ? 0 : i < 9 ? 1 : i < 13 ? 2 : i < 16 ? 3 : 4, P = PAL[sec], l = f - s, dark = sec === 0 || sec === 4;
  const key = w === 'liczy' || w === 'tu jesteś' || w === 'się udało';
  return (
    <AbsoluteFill style={{background: P[1]}}>
      <Snd n="slowa" />
      {[0, 1, 2].map((q) => <div key={q} style={{position: 'absolute', width: 1300, height: 1300, borderRadius: 1300, left: 540 - 650 + Math.sin(f / 50 + q * 2.1) * 430, top: 880 - 650 + Math.cos(f / 62 + q * 2.4) * 620, background: `radial-gradient(circle, ${P[q]} 0%, transparent 66%)`, opacity: 0.95}} />)}
      {f < end && w && <T x={60} w={880} y={760} size={key ? 178 : 150} font={SERIF} c={dark ? '#23140d' : '#fff6ea'} style={{fontWeight: 600, filter: `blur(${10 * Math.exp(-l / 1.8)}px)`, letterSpacing: ip(l, [0, d], [2, key ? 14 : 7]), whiteSpace: 'nowrap', transform: `scale(${(1.18 - 0.18 * ip(l, [0, 7], [0, 1], out)) * (w.length > 8 ? 0.94 : 1)})`, opacity: ip(l, [0, 3], [0.2, 1])}}>{w}</T>}
      {f >= end && <div style={{opacity: ip(f, [end, end + 10], [0, 1])}}><T y={700} size={76} font={SERIF} c="#23140d" style={{fontWeight: 600, lineHeight: 1.35}}>{'wyślij to komuś,\nkto miał ciężki rok'}</T></div>}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 46% 45%, transparent 50%, rgba(20,8,8,.42) 100%)'}} />
      {[4, 9, 13, 16].map((j) => { const at = (0 + W.slice(0, j).reduce((a, x) => a + x[1], 0)) * B; return <Flash key={j} at={at} len={7} c="#ffe9d0" />; })}
    </AbsoluteFill>
  );
};

// ================================================================ 4. MÓZG o 3 w nocy: tańczące postacie z lektur
const Man: React.FC<{x: number; y: number; s?: number; c: string; f: number; k: 'cyl' | 'chochol' | 'crown' | 'braid' | 'axe'; ph?: number}> = ({x, y, s = 1, c, f, k, ph = 0}) => {
  const t = ((f - 56) / 14 + ph) * Math.PI, a = Math.sin(t), up = -Math.abs(Math.sin(t)) * 46, L = {stroke: c, strokeWidth: 20, strokeLinecap: 'round' as const, fill: 'none'};
  return (
    <g transform={`translate(${x} ${y + up * s}) scale(${s}) rotate(${a * 9})`}>
      <path d={`M0 -150 L${-46 - 24 * a} -76 L${-30 - 44 * a} 0 M0 -150 L${46 - 24 * a} -76 L${30 - 44 * a} 0`} {...L} />
      {k === 'chochol' ? <><path d="M-78 -120 Q-60 -330 0 -350 Q60 -330 78 -120 Z" fill="#e6b84a" />{[...Array(9)].map((_, i) => <path key={i} d={`M${-64 + i * 16} -118 L${-34 + i * 8.5} -325`} stroke="#a87a1c" strokeWidth={5} />)}<path d="M-66 -205 h132" stroke="#8a5a12" strokeWidth={12} /></>
        : <path d="M0 -290 L0 -150" {...L} />}
      <path d={`M0 -265 L${-72} ${-250 - 80 * a} L${-112} ${-300 - 90 * a} M0 -265 L${72} ${-250 + 80 * a} L${112} ${-300 + 90 * a}`} {...L} stroke={k === 'chochol' ? '#a87a1c' : c} />
      <circle cx={0} cy={-338} r={48} fill={k === 'chochol' ? '#d9a836' : c} />
      <circle cx={-16} cy={-342} r={7} fill="#111" /><circle cx={16} cy={-342} r={7} fill="#111" /><path d="M-18 -322 q18 20 36 0" stroke="#111" strokeWidth={6} fill="none" />
      {k === 'cyl' && <><rect x={-60} y={-388} width={120} height={14} rx={6} fill="#15151c" stroke="#fff" strokeWidth={3} /><rect x={-38} y={-462} width={76} height={78} fill="#15151c" stroke="#fff" strokeWidth={3} /></>}
      {k === 'crown' && <path d="M-44 -378 L-52 -440 L-22 -408 L0 -452 L22 -408 L52 -440 L44 -378 Z" fill="#ffd84d" />}
      {k === 'braid' && <path d="M-44 -362 Q-84 -300 -66 -236 M44 -362 Q84 -300 66 -236" stroke="#7a3d12" strokeWidth={18} fill="none" strokeLinecap="round" />}
      {k === 'chochol' && <path d="M-40 -372 L-20 -430 L-6 -380 L8 -436 L22 -380 L44 -420 L36 -368" stroke="#e6b84a" strokeWidth={10} fill="none" />}
    </g>
  );
};
export const Mozg: React.FC = () => {
  const f = useCurrentFrame(), B = 14, on = f >= 56, b = Math.floor((f - 56) / B), l = f % B;
  const cols = ['#ff2e93', '#2ee6ff', '#ffd21f', '#7cff4d', '#a04dff'], c = cols[((b % 5) + 5) % 5], sc = on ? Math.floor(b / 4) : 0, blink = f % 70 < 4 && !on;
  const cast: [number, number, number, string, any][] = [[500, 1120, 1.12, '#ffd9b0', 'chochol'], [235, 1140, 0.86, '#f0f0f6', 'cyl'], [770, 1140, 0.86, '#ff9ecb', 'braid'], [330, 830, 0.55, '#8fd0ff', 'crown'], [690, 830, 0.55, '#b6ffb0', 'cyl']];
  const show = [1, 3, 5][Math.min(2, sc)];
  return (
    <AbsoluteFill style={{background: '#0b1024'}}>
      <Snd n="mozg" />
      <AbsoluteFill style={{background: on ? `radial-gradient(circle at 46% 42%, ${c}66 0%, #0b1024 62%)` : 'radial-gradient(circle at 78% 20%, #24305e 0%, #0b1024 60%)'}} />
      <svg width={1080} height={1920} style={{position: 'absolute', transform: on ? `scale(${1 + 0.05 * Math.exp(-l / 3)})` : undefined}}>
        {on && [0, 1, 2, 3].map((i) => <path key={i} d={`M${160 + i * 230} 420 L${40 + i * 230 + Math.sin(f / 9 + i) * 210} 1100 L${260 + i * 230 + Math.sin(f / 9 + i) * 210} 1100 Z`} fill={cols[(b + i + 5) % 5]} opacity={0.2} />)}
        {on && cast.slice(0, show).reverse().map((p, i) => <Man key={p[4] + i} x={p[0]} y={p[1]} s={p[2] * ip(f - (56 + Math.max(0, [0, 1, 1, 2, 2][cast.indexOf(p)]) * 56), [0, 6], [0, 1], out)} c={p[3]} k={p[4]} f={f} ph={cast.indexOf(p) % 2} />)}
        <g transform="translate(0 110)"><rect x={0} y={1110} width={1080} height={820} fill="#1c2550" /><rect x={90} y={1130} width={330} height={150} rx={60} fill="#e8ecff" />
        <circle cx={250} cy={1170} r={88} fill="#ffdcb5" />
        <path d="M166 1150 Q180 1070 250 1078 Q330 1072 336 1150 Q300 1112 250 1116 Q200 1112 166 1150" fill="#3a2417" />
        {[218, 284].map((x) => blink ? <path key={x} d={`M${x - 20} 1170 h40`} stroke="#222" strokeWidth={7} /> : <g key={x}><circle cx={x} cy={1168} r={on ? 27 : 22} fill="#fff" stroke="#c98" strokeWidth={3} /><circle cx={x + (on ? Math.sin(f / 7) * 8 : 0)} cy={1168 - (on ? 9 : 0)} r={9} fill="#111" /></g>)}
        <path d="M232 1220 h38" stroke="#8a4a3a" strokeWidth={8} strokeLinecap="round" />
        <path d="M60 1250 Q300 1200 560 1230 Q820 1190 1080 1240 V1920 H60 Z" fill="#4358c9" /><path d="M60 1250 Q300 1200 560 1230 Q820 1190 1080 1240 V1300 Q820 1250 560 1290 Q300 1260 60 1310 Z" fill="#dfe5ff" /></g>
      </svg>
      <T x={40} w={920} y={236} size={58} font={INTER} style={{fontWeight: 800, textShadow: '0 4px 18px #000', lineHeight: 1.2}}>{'Ja, noc przed sprawdzianem:\n„idę spać”'}</T>
      {on && <T y={400} size={88} c="#ffd84d" style={{textShadow: '0 4px 18px #000', transform: `scale(${1 + 0.12 * Math.exp(-l / 3)})`}}>MÓJ MÓZG O 3:07</T>}
    </AbsoluteFill>
  );
};

// ================================================================ 5. ŁADOWANIE 2027 → błąd
const ROWS: [string, string, string, number][] = [['Zaległości z 2026', 'przeniesiono 100%', '#7cff9b', 2], ['Motywacja', 'nie znaleziono', '#ff6b7d', 5], ['Sen', 'za mało miejsca', '#ffcf4d', 8], ['„Od jutra się uczę”', 'plik już istnieje (365)', '#ff6b7d', 11], ['Ekipa z ostatniej ławki', 'gotowe', '#7cff9b', 14]];
export const Ladowanie: React.FC = () => {
  const f = useCurrentFrame(), B = 15, b = f / B, st = [0, 7, 14, 26, 31, 44, 48, 57, 66, 71, 80, 88, 93, 97, 99, 99, 99, 99, 99, 99], p = st[Math.min(19, Math.floor(b))], pr = st[Math.max(0, Math.min(19, Math.floor(b)) - 1)];
  const pc = ip(f % B, [0, 5], [pr, p], out), D = 300, sh = f > 225 && f < D ? (f - 225) / 75 : 0, gx = f >= D && f % 15 < 3;
  return (
    <AbsoluteFill style={{background: '#08090d'}}>
      <Snd n="ladowanie" />
      {f < D && (
        <AbsoluteFill style={{background: 'radial-gradient(circle at 46% 35%, #1b2340 0%, #08090d 62%)', transform: `translate(${Math.sin(f * 2.7) * 9 * sh}px, ${Math.cos(f * 3.3) * 9 * sh}px) scale(${1 + 0.06 * sh})`}}>
          <T y={330} size={104}>{'ŁADOWANIE 2027' + '.'.repeat(Math.floor(b) % 4)}</T>
          <div style={{position: 'absolute', left: 90, top: 510, width: 820, height: 92, border: '6px solid #fff', borderRadius: 26, padding: 9, boxSizing: 'border-box'}}><div style={{width: `${pc}%`, height: '100%', borderRadius: 14, background: p >= 99 ? '#ff4d63' : 'linear-gradient(90deg,#3d7bff,#48f0c8)'}} /></div>
          <T y={625} size={96} c={p >= 99 ? '#ff4d63' : '#fff'}>{Math.round(pc)}%</T>
          {ROWS.map(([n, s, c, at], i) => f >= at * B && <div key={n} style={{position: 'absolute', left: 90, top: 800 + i * 118, width: 820, fontFamily: INTER, fontSize: 42, color: '#fff', fontWeight: 600, opacity: ip(f - at * B, [0, 4], [0, 1]), transform: `translateX(${ip(f - at * B, [0, 7], [70, 0], out)}px)`}}>{n}<div style={{color: c, fontWeight: 800, fontSize: 40, opacity: f >= (at + 1) * B ? 1 : 0}}>{s}</div></div>)}
        </AbsoluteFill>
      )}
      {f >= D && (
        <AbsoluteFill style={{background: Math.floor((f - D) / 30) % 2 ? '#d90f33' : '#1230e0'}}>
          <div style={{transformOrigin: '500px 820px', transform: hit((f - D) % 30, 1) + (gx ? ' translateX(10px) skewX(-4deg)' : '')}}>
            <T y={330} size={230} style={{textShadow: gx ? '12px 0 #0ff, -12px 0 #f0f' : undefined}}>:(</T>
            <T y={630} size={120}>{'2027 NIE DZIAŁA\nBEZ KAWY I EKIPY'}</T>
            <div style={{position: 'absolute', left: 130, top: 1010, width: 340, padding: '30px 0', background: '#fff', color: '#111', textAlign: 'center', fontFamily: INTER, fontWeight: 800, fontSize: 38, borderRadius: 20}}>Od jutra</div>
            <div style={{position: 'absolute', left: 520, top: 1010, width: 340, padding: '30px 0', background: '#fff', color: '#111', textAlign: 'center', fontFamily: INTER, fontWeight: 800, fontSize: 38, borderRadius: 20}}>Od poniedziałku</div>
            <T y={1165} size={44} font={INTER} style={{fontWeight: 800}}>Co klikasz?</T>
          </div>
        </AbsoluteFill>
      )}
      <Flash at={D} len={6} />
    </AbsoluteFill>
  );
};
