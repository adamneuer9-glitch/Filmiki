import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, spring, staticFile} from 'remotion';
import {VT3DProps, ANTON, INTER, YEL, GREEN, PINK, TEAL, CX, EXTRUDE, useT, ease, Background, Scene, Flash, Flip3D, Price, Phone, FlipCard, QueryCard, Stamp} from './VT3D';

// VintedTips v3 – poprawki po ocenie 3 modeli (Sonnet/Haiku/Opus):
// klatka 0 = pełna obietnica (marka + cena), bohater = zaszyfrowane słowo na środku, max 3 elementy w hooku,
// bez powiększania słabego zdjęcia, bez podwójnej ceny, bez „dowód na końcu”, nowe zdarzenie co ~1 s,
// ciemne tło zamiast przypadkowych B-rolli, czytelne napisy i CTA, nic ważnego w dolnych 20%.
export type VT3D3Props = VT3DProps & {say: number; l1: string; l2: string};

const GLYPHS = 'ABCDEFGHIJKLMNOPRSTUWZ#%&@$';
const nn = (x: string) => x.toLowerCase().normalize('NFKD').replace(/[^a-z0-9]/g, '');
const fit = (txt: string, max: number, w = 720) => Math.min(max, w / (0.47 * txt.length));

// nagłówek: CAŁY widoczny od klatki 0, tylko szybki „pop” 1.15 → 1
const Headline: React.FC<{l1: string; l2: string; y: number}> = ({l1, l2, y}) => {
  const {f, fps, s} = useT();
  const p = spring({frame: f, fps, config: {damping: 14, stiffness: 260}});
  const p2 = spring({frame: f - 3, fps, config: {damping: 12, stiffness: 240}});
  const s1 = fit(l1, 100), s2 = fit(l2, 150);
  const line = (txt: string, size: number, color: string, k: number, ex: string): React.ReactNode => (
    <div style={{fontFamily: ANTON, fontSize: size, lineHeight: 1.02, color, textTransform: 'uppercase', whiteSpace: 'nowrap', textAlign: 'center',
      transform: `scale(${1.15 - 0.15 * k})`, textShadow: EXTRUDE(ex, 9)}}>{txt}</div>
  );
  return (
    <div style={{position: 'absolute', top: y, left: 0, width: 1000, transform: `translateY(${Math.sin(s * 2.2) * 4}px)`}}>
      {line(l1, s1, 'white', p, '#000')}
      {line(l2, s2, YEL, p2, '#5a4300')}
    </div>
  );
};

// BOHATER: pasek wyszukiwania z zaszyfrowanym słowem – odszyfrowanie dokładnie, gdy lektor je mówi
const SecretBar: React.FC<{word: string; reveal: number; y: number; t0: number; locks: number[]; zoom: number}> = ({word, reveal, y, t0, locks, zoom}) => {
  const {f, s, fps} = useT();
  const k = Math.floor(f / 2);
  const lockN = locks.filter((x) => s >= x).length; // litery „wskakują” po jednej co ~1,3 s: widać postęp zagadki
  const lastLock = Math.max(-9, ...locks.filter((x) => s >= x));
  const teaseN = 0;
  const n = Math.max(lockN, Math.min(word.length, Math.floor((s - reveal) * 24)));
  const done = s >= reveal && n >= word.length;
  const vis = (i: number) => i === 0 || i === word.length - 1 || i <= lockN || i < Math.floor((s - reveal) * 24) + 1 && s >= reveal; // 1. i ostatnia litera (np. Ė) od klatki 0
  const chars = word.toUpperCase().split('').map((c, i) => (vis(i) ? c : '_')); void k; void GLYPHS; void n;
  const tDone = reveal + word.length / 24;
  const flash = Math.max(0, 1 - Math.abs(s - tDone) / 0.25);
  const pin = spring({frame: f - t0 * fps, fps, config: {damping: 11, stiffness: 170}});
  const tension = done ? 0 : ease(s, reveal - 1.6, reveal); // drżenie narasta przed odszyfrowaniem
  const jx = Math.sin(f * 2.7) * 6 * tension, jy = Math.cos(f * 3.1) * 4 * tension;
  const caret = Math.floor(s * 3) % 2 === 0;
  const col = done ? GREEN : YEL;
  return (
    <div style={{position: 'absolute', left: CX - 370, top: y, width: 740,
      transformOrigin: '50% 60%', transform: `translate(${jx}px, ${jy}px) scale(${(0.8 + 0.2 * pin) * (1 + 0.1 * flash + 0.1 * Math.sin(Math.PI * ease(s, zoom, zoom + 0.6)) + (teaseN ? 0.05 : 0) + 0.08 * Math.max(0, 1 - (s - lastLock) / 0.2))})`}}>
      <div style={{position: 'absolute', top: -66, left: 8, fontFamily: ANTON, fontSize: done ? 56 : 48, color: col, textShadow: EXTRUDE('#000', 5), whiteSpace: 'nowrap'}}>{done ? '✓ TO SŁOWO:' : 'ZGADNIESZ TO SŁOWO?'}</div>
      {!done ? <span style={{position: 'absolute', top: -62, right: 8, fontFamily: ANTON, fontSize: 36, color: '#111', background: YEL, borderRadius: 30, padding: '2px 16px', whiteSpace: 'nowrap'}}>
          BRAKUJE {word.length - word.split('').filter((_, i) => vis(i)).length}</span> : null}
      <div style={{height: 124, borderRadius: 62, background: '#F4F5F7', display: 'flex', alignItems: 'center', padding: '0 36px', gap: 22,
        boxShadow: `0 0 0 ${done ? 8 : 6}px ${col}, 0 0 ${60 + 80 * (done ? flash : tension)}px ${done ? 'rgba(34,197,94,.7)' : 'rgba(255,210,51,.55)'}, 0 30px 80px rgba(0,0,0,.7)`}}>
        {done ? (
          <svg style={{flexShrink: 0}} width="62" height="62" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill={GREEN} /><path d="M6.5 12.5l3.5 3.5 7.5-8" stroke="white" strokeWidth="2.8" fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
        ) : (
          <svg style={{flexShrink: 0}} width="62" height="62" viewBox="0 0 24 24"><rect x="4" y="10.5" width="16" height="11" rx="2.5" fill="#111" /><path d="M7.5 10.5V7.5a4.5 4.5 0 0 1 9 0v3" stroke="#111" strokeWidth="2.6" fill="none" /><circle cx="12" cy="16" r="1.8" fill={YEL} /></svg>
        )}
        <span style={{fontFamily: 'ui-monospace, Menlo, Consolas, monospace', fontWeight: 800, fontSize: Math.min(76, (540 / word.length - 8) / 0.6), color: '#111', letterSpacing: 8, whiteSpace: 'nowrap'}}>
          {chars.map((c, i) => <span key={i} style={{color: vis(i) ? (done ? '#111' : '#b45309') : '#9ca3af', display: 'inline-block',
            transform: `scale(${i === lockN && s - lastLock < 0.25 ? 1.35 - (s - lastLock) * 1.4 : 1})`}}>{c}</span>)}
          {!done && caret ? <span style={{color: TEAL}}>|</span> : null}
        </span>
      </div>
    </div>
  );
};

// ogłoszenie jak w Vinted: małe zdjęcie (bez powiększania), tytuł sprzedającego z ZAKRYTYM słowem
const Listing: React.FC<{src: string; seller: string; word: string; reveal: number; y: number; beats: number[]; focus: number; price: number; cu: boolean}> = ({src, seller, word, reveal, y, beats, focus, price, cu}) => {
  const {f, fps, s} = useT();
  const p = spring({frame: f + 7, fps, config: {damping: 14, stiffness: 120}});
  let shake = 0; let whip = 0;
  beats.forEach((t, i) => { const d = s - t; if (d > 0 && d < 0.4) { shake += Math.sin(d * 60) * 16 * (1 - d / 0.4); whip += (i % 2 ? 1 : -1) * 10 * Math.sin((d / 0.4) * Math.PI); } });
  const done = s >= reveal + word.length / 24;
  const w = 680, ph = 470;
  const hl = ease(s, focus, focus + 0.25); // podświetlenie tytułu, gdy lektor mówi „w tytule”
  const toks = seller.split(' ');
  return (
    <div style={{position: 'absolute', left: CX - w / 2, top: y, width: w, perspective: 1300}}>
      <div style={{background: 'white', borderRadius: 34, overflow: 'hidden', boxShadow: '0 0 0 4px rgba(255,255,255,.9), 0 0 60px rgba(255,255,255,.25), 24px 34px 0 rgba(0,0,0,.55), 0 40px 120px rgba(0,0,0,.6)',
        transform: `translateX(${shake}px) translateZ(${(1 - p) * -600}px) rotateY(${(1 - p) * 35 + Math.sin(s * 1.2) * 4 + whip}deg) rotateX(${Math.cos(s * 0.9) * 3}deg) rotateZ(${-2 + whip * 0.2}deg) scale(${1 + 0.04 * ease(s, 0, 6)})`}}>
        <div style={{height: ph, overflow: 'hidden', position: 'relative'}}>
          <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', filter: cu ? 'blur(10px) brightness(.8)' : 'brightness(1.2) contrast(1.12) saturate(1.15)'}} />
          <div style={{position: 'absolute', top: -300, bottom: -300, width: 160, left: -400 + ((s * 0.8) % 2.2) * 700, transform: 'rotate(20deg)', background: 'linear-gradient(90deg, transparent, rgba(255,255,255,.35), transparent)'}} />
        </div>
        <div style={{padding: '22px 28px 26px', display: 'flex', flexWrap: 'wrap', gap: 12, alignItems: 'center',
          background: hl > 0 ? `rgba(255,210,51,${0.18 * hl})` : 'white', outline: hl > 0 ? `${6 * hl}px solid ${YEL}` : 'none', outlineOffset: -6}}>
          {toks.map((tk, i) => {
            const secret = nn(tk).startsWith(nn(word).slice(0, 4));
            if (!secret) return <span key={i} style={{fontFamily: INTER, fontWeight: 700, fontSize: 40, color: '#111'}}>{tk}</span>;
            if (done) return <span key={i} style={{fontFamily: INTER, fontWeight: 800, fontSize: 40, color: 'white', background: GREEN, borderRadius: 10, padding: '0 10px'}}>{tk}</span>;
            return <span key={i} style={{fontFamily: INTER, fontWeight: 900, fontSize: 40, color: '#111', background: YEL, borderRadius: 10, padding: '0 16px', letterSpacing: 4, zIndex: 2, position: 'relative', transformOrigin: '0% 50%', marginLeft: 6, marginRight: cu ? 24 : 0,
              boxShadow: `0 0 0 ${3 + 3 * hl}px #111`, transform: `scale(${1 + 0.06 * Math.sin(f * 0.5) + 0.35 * Math.max(0, 1 - Math.abs(s - 1.8) / 0.15) + (cu ? 0.12 : 0)}) rotate(${12 * Math.max(0, 1 - Math.abs(s - 1.8) / 0.15) * Math.sin(f * 3)}deg)`, display: 'inline-block'}}>???</span>;
          })}
          <div style={{width: '100%', fontFamily: INTER, fontWeight: 800, fontSize: 46, color: TEAL, marginTop: 2}}>{price},00 zł</div>
        </div>
      </div>
    </div>
  );
};

const Badge: React.FC<{t0: number; t1: number; y: number}> = ({t0, t1, y}) => {
  const {f, fps, s} = useT();
  const p = spring({frame: f - t0 * fps, fps, config: {damping: 10, stiffness: 200}});
  const o = 1 - ease(s, t1, t1 + 0.2);
  if (s < t0 - 0.05 || o <= 0) return null;
  return (
    <div style={{position: 'absolute', left: 0, width: 1000, top: y, display: 'flex', justifyContent: 'center', opacity: o, transform: `scale(${p})`}}>
      <div style={{background: GREEN, borderRadius: 50, padding: '12px 30px', fontFamily: ANTON, fontSize: 40, color: 'white', whiteSpace: 'nowrap', textShadow: '0 3px 0 rgba(0,0,0,.3)',
        boxShadow: '0 20px 50px rgba(34,197,94,.45)'}}>✓ DOWÓD: MOJE ZAMÓWIENIE NA KOŃCU</div>
    </div>
  );
};

// strzałka od tytułu ogłoszenia do paska: „to słowo jest tu”
const Pointer: React.FC<{t0: number; t1: number; y: number}> = ({t0, t1, y}) => {
  const {s} = useT();
  const o = ease(s, t0, t0 + 0.2) * (1 - ease(s, t1, t1 + 0.2));
  if (o <= 0) return null;
  return (
    <div style={{position: 'absolute', left: 0, width: 1000, textAlign: 'center', top: y, opacity: o, transform: `translateY(${Math.sin(s * 10) * 8}px)`, fontFamily: ANTON, fontSize: 46, color: YEL,
      textShadow: EXTRUDE('#000', 5), whiteSpace: 'nowrap'}}>↑ WSZYSTKO PRZEZ 1 SŁOWO W TYTULE</div>
  );
};

const HookGlow: React.FC = () => {
  const {s} = useT();
  return <AbsoluteFill style={{background: `radial-gradient(60% 28% at ${50 + Math.sin(s * 0.8) * 8}% 40%, rgba(255,210,51,.20) 0%, transparent 70%)`}} />;
};

const Caps: React.FC<{words: VT3DProps['words']; from: number; to: number}> = ({words, from, to}) => {
  const {s} = useT();
  if (s < from || s >= to) return null;
  const chunks: VT3DProps['words'][] = []; let cur: VT3DProps['words'] = [];
  words.forEach((w, i) => { cur.push(w); const n = words[i + 1]; if (!n || /[.?!,:]$/.test(w[0]) || cur.length >= 3 || n[1] - w[2] > 0.3) { chunks.push(cur); cur = []; } });
  const c = chunks.find((ch) => s >= ch[0][1] - 0.05 && s < ch[ch.length - 1][2] + 0.15);
  if (!c) return null;
  const p = ease(s, c[0][1] - 0.05, c[0][1] + 0.08);
  return (
    <div style={{position: 'absolute', left: 0, width: 1000, top: 1330, display: 'flex', justifyContent: 'center', gap: 26, transform: `scale(${0.85 + 0.15 * p})`}}>
      {c.map(([w, a, b], i) => {
        const on = s >= a && s < b + 0.05;
        return <span key={i} style={{fontFamily: ANTON, fontSize: 70, color: on ? YEL : 'white', textTransform: 'uppercase', textShadow: EXTRUDE('#000', 6), display: 'inline-block',
          transform: on ? 'scale(1.08) translateY(-4px)' : 'none'}}>{w.replace(/[.,:]$/, '')}</span>;
      })}
    </div>
  );
};

export const VT3D3: React.FC<VT3D3Props> = (p) => {
  const {s, fps} = useT();
  const t = p.t;
  const tDone = p.say + p.word.length / 24;
  const hookEnd = tDone + 0.55;
  const s1 = p.words.find((w) => /[.]$/.test(w[0]))?.[2] ?? 2.9; // koniec 1. zdania
  const tytul = p.words.find((w) => /^tytu/i.test(w[0]))?.[1] ?? s1 + 1.4;
  const CU = s >= 1.2 && s < 2.6; // twarde cięcie na zbliżenie zakrytego słowa w tytule
  const nl = Math.min(3, Math.max(1, p.word.length - 5)); const st = (p.say - 0.8 - 0.9) / Math.max(1, nl - 1) * (nl > 1 ? 1 : 0);
  void st; const locks = [0.75, 2.6, ...Array.from({length: Math.max(0, nl - 2)}, (_, i) => 2.6 + ((i + 1) * (p.say - 3.4)) / (nl - 1))].slice(0, nl);
  const beats = [s1 + 0.25, p.say - 0.9].filter((x) => x < p.say - 0.3);
  const cuts = [hookEnd, t.sp, t.dow, t.cta];
  return (
    <AbsoluteFill style={{background: '#06060a'}}>
      <Background bg={[]} />
      {s < hookEnd + 0.4 ? <HookGlow /> : null}
      {/* 1. HOOK: 3 elementy – obietnica, zaszyfrowane słowo, ogłoszenie */}
      <Scene a={0} b={hookEnd}>
        <AbsoluteFill style={{perspective: 1600}}><AbsoluteFill style={{transformOrigin: CU ? `${CX}px 1300px` : '50% 45%',
          transform: CU ? `translateY(${-430 - 10 * ease(s, 1.2, 2.6)}px) scale(${1.1 + 0.04 * ease(s, 1.2, 2.6)}) rotateZ(-1deg)` : `scale(${1.08 - 0.08 * ease(s, 0, 0.27) + 0.07 * ease(s, 0.27, hookEnd)}) rotateX(${7 - 7 * ease(s, 0, hookEnd)}deg) rotateZ(${Math.sin(s * 0.9) * 0.8}deg)`}}>
        <Headline l1={p.l1} l2={p.l2} y={250} />
        <SecretBar word={p.word} reveal={p.say} y={600} t0={-0.15} locks={locks} zoom={99} />
        <Listing src={p.photo} seller={p.seller} word={p.word} reveal={p.say} y={760} beats={beats} focus={1.2} price={p.price} cu={CU} />
        <Badge t0={3.3} t1={tytul - 0.15} y={1385} />
        <Pointer t0={tytul - 0.1} t1={p.say - 0.2} y={1390} />
        </AbsoluteFill></AbsoluteFill>
        {CU ? (
          <>
            <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(6,6,10,.96) 0%, rgba(6,6,10,.85) 28%, rgba(6,6,10,0) 38%)'}} />
            <div style={{position: 'absolute', top: 270, left: 0, width: 1000, textAlign: 'center', fontFamily: ANTON, fontSize: 112, lineHeight: 1.05, color: 'white', textShadow: EXTRUDE('#000', 9),
              transform: `scale(${1.12 - 0.12 * ease(s, 1.2, 1.32)})`}}>TO SŁOWO<br /><span style={{color: YEL}}>ZROBIŁO CENĘ ↓</span></div>
            <SecretBar word={p.word} reveal={p.say} y={1130} t0={-1} locks={locks} zoom={99} />
          </>
        ) : null}
      </Scene>
      {/* 2. ZNACZENIE */}
      <Scene a={hookEnd} b={t.sp} dir={-1}>
        <Flip3D text="WPISZ NA VINTED" t0={hookEnd} size={84} color="white" y={265} />
        <Phone t0={hookEnd - 0.2} word={p.word} photo={p.photo} bg={[p.photo, p.photo, p.photo]} />
        {s >= t.po - 0.4 ? <AbsoluteFill style={{transformOrigin: `${CX}px 1300px`, transform: 'scale(0.84)'}}><FlipCard t0={t.po} front={p.word} label={`po ${p.lang}:`} back={p.meaning} y={1150} /></AbsoluteFill> : null}
      </Scene>
      {/* 3. DLACZEGO */}
      <Scene a={t.sp} b={t.dow}>
        {s < t.wiec + 0.4 ? (
          <AbsoluteFill style={{transform: `rotateX(${ease(s, t.wiec, t.wiec + 0.4) * 70}deg)`, opacity: 1 - ease(s, t.wiec, t.wiec + 0.4), perspective: 1200}}>
            <QueryCard t0={t.sp} label="SPRZEDAJĄCY PISZE:" q={p.seller} y={480} col={PINK} from={1} />
            {s >= t.pl - 0.05 ? <QueryCard t0={t.pl} label="POLACY SZUKAJĄ:" q={p.pl} y={880} col={TEAL} from={-1} /> : null}
          </AbsoluteFill>
        ) : null}
        {s >= t.wiec ? (
          <>
            <Flip3D text="WIDZI MAŁO KTO" t0={t.wiec + 0.1} size={118} color={PINK} y={560} ex="#3b0016" />
            <Flip3D text="= mniej konkurencji" t0={t.wiec + 0.4} size={76} color="white" font={INTER} y={920} stagger={0.05} />
          </>
        ) : null}
      </Scene>
      {/* 4. DOWÓD */}
      <Scene a={t.dow} b={t.cta} dir={-1}>
        <Stamp t0={t.dow} text="DOWÓD" y={260} />
        <div style={{position: 'absolute', left: CX - 390, top: 560, width: 780, perspective: 1300}}>
          <Img src={staticFile(p.card)} style={{width: 780, borderRadius: 26, boxShadow: `0 0 0 5px ${GREEN}, 0 40px 90px rgba(0,0,0,.7)`,
            transform: `rotateX(${(1 - ease(s, t.dow + 0.15, t.dow + 0.55)) * 70 + 8}deg) translateY(${(1 - ease(s, t.dow + 0.15, t.dow + 0.55)) * 300}px) scale(${1 + 0.05 * ease(s, t.dow + 0.5, t.cta)})`}} />
          <div style={{fontFamily: INTER, fontWeight: 700, fontSize: 38, color: '#e5e7eb', textAlign: 'center', marginTop: 26, opacity: ease(s, t.dow + 0.5, t.dow + 0.8)}}>↑ moje prawdziwe zamówienie z Vinted</div>
        </div>
        
      </Scene>
      {/* 5. CTA: dymek + jedna czytelna linia */}
      <Scene a={t.cta} b={p.total + 1}>
        <Flip3D text="NAPISZ" t0={t.cta} size={170} color="white" y={330} />
        <CTA t0={t.cta + 0.2} />
      </Scene>
      <Flash at={[...cuts, tDone]} />
      {[1.2, 2.6].some((x) => s >= x && s < x + 2 / fps) ? <AbsoluteFill style={{background: 'white'}} /> : null}
      <Sequence from={Math.round(1.8 * fps)}><Audio src={staticFile('vt3d/tick.wav')} volume={0.6} /></Sequence>
      <Caps words={p.words} from={hookEnd} to={t.cta - 0.05} />
      <div style={{position: 'absolute', top: 0, left: 0, height: 10, width: `${(s / p.total) * 100}%`, background: `linear-gradient(90deg, ${TEAL}, ${YEL})`}} />
      <Audio src={staticFile(p.voice)} />
      <Audio src={staticFile('vt3d/subhit.wav')} volume={0.7} />
      <Sequence from={Math.round(0.9 * fps)}><Audio src={staticFile('vt3d/pop.wav')} volume={0.45} /></Sequence>
      {locks.map((x, i) => <Sequence key={'l' + i} from={Math.round(x * fps)}><Audio src={staticFile('vt3d/tick.wav')} volume={0.55} /></Sequence>)}
      {[1.2, 2.6].map((x, i) => <Sequence key={'c' + i} from={Math.round(x * fps)}><Audio src={staticFile('vt3d/whoosh.wav')} volume={0.4} /></Sequence>)}
      <Sequence from={Math.round(Math.max(0, p.say - 1.6) * fps)}><Audio src={staticFile('vt3d/riser.wav')} volume={0.3} /></Sequence>
      <Sequence from={Math.round(tDone * fps)}><Audio src={staticFile('vt3d/ding.wav')} volume={0.6} /></Sequence>
      {beats.map((c, i) => <Sequence key={'b' + i} from={Math.round(c * fps)}><Audio src={staticFile('vt3d/pop.wav')} volume={0.4} /></Sequence>)}
      {cuts.map((c, i) => <Sequence key={i} from={Math.max(0, Math.round((c - 0.12) * fps))}><Audio src={staticFile('vt3d/whoosh.wav')} volume={0.35} /></Sequence>)}
      <Sequence from={Math.round(t.dow * fps)}><Audio src={staticFile('vt3d/subhit.wav')} volume={0.5} /></Sequence>
    </AbsoluteFill>
  );
};

const CTA: React.FC<{t0: number}> = ({t0}) => {
  const {f, fps, s} = useT();
  const p = spring({frame: f - t0 * fps, fps, config: {damping: 8, stiffness: 150}});
  const o = ease(s, t0 + 0.5, t0 + 0.8);
  return (
    <>
      <div style={{position: 'absolute', left: CX - 360, top: 600, width: 720, height: 380, perspective: 1200}}>
        <div style={{width: '100%', height: '100%', transform: `scale(${p * (1 + 0.04 * Math.sin(s * 6))}) rotateY(${Math.sin(s * 2) * 10}deg)`, position: 'relative'}}>
          <div style={{position: 'absolute', inset: 0, borderRadius: 70, background: `linear-gradient(135deg, ${PINK}, #ff7a45)`, boxShadow: '0 40px 100px rgba(255,61,127,.5), inset 0 -14px 0 rgba(0,0,0,.18)',
            display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: ANTON, fontSize: 170, color: 'white', textShadow: EXTRUDE('#9b0d3d', 8)}}>SŁOWA</div>
          <div style={{position: 'absolute', left: 90, bottom: -70, width: 0, height: 0, borderLeft: '60px solid transparent', borderRight: '60px solid transparent', borderTop: '90px solid #ff5a62'}} />
        </div>
      </div>
      <div style={{position: 'absolute', left: 0, width: 1000, top: 1110, textAlign: 'center', opacity: o, transform: `translateY(${(1 - o) * 30}px)`,
        fontFamily: INTER, fontWeight: 800, fontSize: 50, color: YEL, whiteSpace: 'nowrap', textShadow: EXTRUDE('#000', 4)}}>a wyślę Ci całą listę słów</div>
      <div style={{position: 'absolute', left: 0, width: 1000, top: 1210, textAlign: 'center', opacity: o, fontFamily: INTER, fontWeight: 700, fontSize: 44, color: 'white',
        whiteSpace: 'nowrap'}}>💬 w komentarzu</div>
    </>
  );
};
