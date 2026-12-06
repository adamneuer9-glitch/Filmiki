import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, spring, staticFile} from 'remotion';
import {VT3DProps, ANTON, INTER, YEL, GREEN, PINK, TEAL, CX, EXTRUDE, useT, ease, Scene, Flash, Flip3D, Price, Phone, FlipCard, QueryCard, Bars, Stamp, Captions, CTABubble} from './VT3D';

// VintedTips v2 montażu 3D – nastawiony na zatrzymanie widza w 1.–3. s:
// ruch od 1. klatki, otwarta pętla (zaszyfrowane słowo odszyfrowane dokładnie, gdy lektor je mówi),
// zmiana obrazu co ~1 s, tekst zsynchronizowany z głosem, zapowiedź dowodu, prawdziwe ujęcia B-roll.
export type VT3D2Props = VT3DProps & {say: number; broll: {hook: string; word: string; why: string; proof: string; cta: string}};

const GLYPHS = 'ABCDEFGHIJKLMNOPRSTUWZ#%&@$';

const Broll: React.FC<{src: string; a: number; b: number; dim?: number; blur?: number}> = ({src, a, b, dim = 0.55, blur = 6}) => {
  const {s, fps} = useT();
  if (s < a - 0.3 || s > b + 0.4) return null;
  const o = ease(s, a - 0.25, a + 0.1) * (1 - ease(s, b, b + 0.35));
  const z = 1.08 + 0.12 * ease(s, a, b + 0.4);
  return (
    <AbsoluteFill style={{opacity: o}}>
      <Sequence from={Math.max(0, Math.round((a - 0.3) * fps))} layout="none">
        <OffthreadVideo src={staticFile(src)} muted style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})`, filter: `blur(${blur}px) saturate(1.15)`}} />
      </Sequence>
      <AbsoluteFill style={{background: `linear-gradient(180deg, rgba(5,5,10,${dim + 0.2}) 0%, rgba(5,5,10,${dim}) 40%, rgba(5,5,10,${dim + 0.25}) 100%)`}} />
    </AbsoluteFill>
  );
};

// pasek wyszukiwania z zaszyfrowanym słowem; odszyfrowanie litera po literze w chwili, gdy lektor mówi słowo
const Decrypt: React.FC<{word: string; reveal: number; y: number}> = ({word, reveal, y}) => {
  const {f, s, fps} = useT();
  const k = Math.floor(f / 2);
  const n = Math.max(0, Math.min(word.length, Math.floor((s - reveal) * 22)));
  const chars = word.split('').map((c, i) => (i < n ? c : GLYPHS[(k * 7 + i * 13) % GLYPHS.length]));
  const done = n >= word.length;
  const flash = Math.max(0, 1 - Math.abs(s - reveal - word.length / 22) / 0.2);
  const pulse = 1 + 0.03 * Math.sin(s * 9);
  const pin = spring({frame: f + 6, fps, config: {damping: 12}});
  return (
    <div style={{position: 'absolute', left: CX - 380, top: y, width: 760, transform: `scale(${pin * (done ? 1 + 0.08 * flash : pulse)})`}}>
      <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 34, color: done ? GREEN : YEL, marginLeft: 14, marginBottom: 10, letterSpacing: 2}}>{done ? '✓ TO SŁOWO:' : '🔒 TO SŁOWO:'}</div>
      <div style={{height: 104, borderRadius: 52, background: '#F2F3F5', display: 'flex', alignItems: 'center', padding: '0 34px', gap: 20,
        boxShadow: done ? `0 0 0 6px ${GREEN}, 0 0 60px rgba(34,197,94,${0.4 + flash * 0.5})` : `0 0 0 4px ${YEL}, 0 20px 60px rgba(0,0,0,.6)`}}>
        <svg width="44" height="44" viewBox="0 0 24 24"><circle cx="10" cy="10" r="7" stroke="#6b7280" strokeWidth="2.6" fill="none" /><line x1="15.5" y1="15.5" x2="21" y2="21" stroke="#6b7280" strokeWidth="2.6" strokeLinecap="round" /></svg>
        <span style={{fontFamily: 'ui-monospace, Menlo, monospace', fontWeight: 800, fontSize: 56, color: '#111', letterSpacing: 6}}>
          {chars.map((c, i) => <span key={i} style={{filter: i < n ? 'none' : 'blur(5px)', color: i < n ? '#111' : '#555'}}>{c}</span>)}
        </span>
      </div>
    </div>
  );
};

// zdjęcie produktu na pełnej mocy: wjazd od 1. klatki, ciągły najazd, „punch-in” w detal co ~1 s, wstrząs przy cenie
const HeroPhoto: React.FC<{src: string; end: number; punches: number[]; y: number}> = ({src, end, punches, y}) => {
  const {f, s, fps} = useT();
  const p = spring({frame: f + 8, fps, config: {damping: 13, stiffness: 120}});
  let zoom = 1; let ox = 0; let oy = 0;
  punches.forEach((t, i) => {
    const k = ease(s, t, t + 0.12) * (1 - ease(s, t + 0.75, t + 0.95));
    zoom += 0.55 * k; ox += (i % 2 ? -1 : 1) * 60 * k; oy += -40 * k;
  });
  const shake = Math.max(0, 1 - s / 0.35) * Math.sin(f * 2.3) * 14;
  const w = 700;
  return (
    <div style={{position: 'absolute', left: CX - w / 2, top: y, width: w, height: w * 1.1, perspective: 1300}}>
      <div style={{width: '100%', height: '100%', borderRadius: 48, overflow: 'hidden', position: 'relative',
        transform: `translateZ(${(1 - p) * -700}px) rotateY(${(1 - p) * -40 + Math.sin(s * 1.3) * 7}deg) rotateX(${Math.cos(s * 1.1) * 4}deg) translateX(${shake}px) scale(${1 + 0.06 * ease(s, 0, end)})`,
        boxShadow: '0 60px 120px rgba(0,0,0,.8), 0 0 0 6px rgba(255,255,255,.18)'}}>
        <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${zoom}) translate(${ox}px, ${oy}px)`, filter: 'contrast(1.06) saturate(1.1)'}} />
        <div style={{position: 'absolute', top: -300, bottom: -300, width: 180, left: -400 + ((s * 1.1) % 2) * 900, transform: 'rotate(20deg)', background: 'linear-gradient(90deg, transparent, rgba(255,255,255,.4), transparent)'}} />
      </div>
    </div>
  );
};

// linia hooka: słowa wskakują w rytmie lektora (pierwsze widoczne od razu)
const SyncLine: React.FC<{text: string; a: number; b: number; y: number; size: number; color: string; font?: string; hi?: RegExp}> = ({text, a, b, y, size, color, font = ANTON, hi}) => {
  const {f, fps} = useT();
  const ws = text.split(' ');
  return (
    <div style={{position: 'absolute', top: y, left: 0, width: 1000, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: size * 0.24, perspective: 900}}>
      {ws.map((w, i) => {
        const t0 = a + ((b - a) * i) / ws.length - 0.12;
        const p = spring({frame: f - t0 * fps, fps, config: {damping: 11, stiffness: 190}});
        const isHi = hi ? hi.test(w) : false;
        return <span key={i} style={{display: 'inline-block', fontFamily: font, fontWeight: 800, fontSize: size, lineHeight: 1.04, textTransform: font === ANTON ? 'uppercase' : 'none',
          color: isHi ? YEL : color, transform: `scale(${0.4 + 0.6 * p}) rotateX(${(1 - p) * -80}deg)`, opacity: Math.min(1, p * 2.5), textShadow: EXTRUDE('#000', font === ANTON ? 9 : 4),
          background: isHi && font === ANTON ? 'rgba(0,0,0,.0)' : 'none'}}>{w}</span>;
      })}
    </div>
  );
};

const Teaser: React.FC<{y: number; t0: number}> = ({y, t0}) => {
  const {s} = useT();
  const o = ease(s, t0, t0 + 0.25);
  return (
    <div style={{position: 'absolute', left: CX - 440, width: 880, top: y, opacity: o, transform: `translateY(${(1 - o) * 30}px)`, display: 'flex', justifyContent: 'center'}}>
      <div style={{background: 'rgba(34,197,94,.16)', border: `3px solid ${GREEN}`, borderRadius: 40, padding: '14px 30px', fontFamily: INTER, fontWeight: 800, fontSize: 36, color: 'white', whiteSpace: 'nowrap'}}>
        ✓ dowód: moje zamówienie <span style={{color: GREEN}}>na końcu</span>
      </div>
    </div>
  );
};

export const VT3D2: React.FC<VT3D2Props> = (p) => {
  const {s, fps} = useT();
  const t = p.t;
  const hookEnd = p.say + 0.7; // hook trwa do chwili, gdy lektor wypowie słowo (nagroda)
  const s1 = p.words.find((w) => /[.]$/.test(w[0]))?.[2] ?? 2; // koniec 1. zdania
  const cuts = [hookEnd, t.sp, t.dow, t.cta];
  const punches: number[] = []; for (let x = 1.1; x < hookEnd - 0.8; x += 1.25) punches.push(x);
  const hi = /\d|ZŁ|zł|MONCLER|NORTH|FACE|RALPH|LAUREN|SŁOWO|NIKT/;
  return (
    <AbsoluteFill style={{background: '#06060a'}}>
      <Broll src={p.broll.hook} a={0} b={hookEnd} dim={0.5} blur={10} />
      <Broll src={p.broll.word} a={hookEnd} b={t.sp} dim={0.6} />
      <Broll src={p.broll.why} a={t.sp} b={t.dow} dim={0.62} />
      <Broll src={p.broll.proof} a={t.dow} b={t.cta} dim={0.6} />
      <Broll src={p.broll.cta} a={t.cta} b={p.total + 1} dim={0.6} />
      {/* 1. HOOK – do wypowiedzenia słowa */}
      <Scene a={0} b={hookEnd}>
        <SyncLine text={p.hook1} a={-0.4} b={Math.min(1.2, s1)} y={110} size={112} color="white" hi={hi} />
        <SyncLine text={p.hook2} a={s1} b={Math.min(t.word, s1 + 1.6)} y={250} size={54} color={YEL} font={INTER} />
        <Decrypt word={p.word} reveal={p.say} y={340} />
        <HeroPhoto src={p.photo} end={hookEnd} punches={punches} y={560} />
        <Price v={p.price} t0={-0.25} x={CX + 230} y={1300} size={130} count={false} />
        <Teaser y={1440} t0={0.9} />
      </Scene>
      {/* 2. ZNACZENIE */}
      <Scene a={hookEnd} b={t.sp} dir={-1}>
        <Flip3D text="WPISZ NA VINTED" t0={hookEnd} size={92} color="white" y={150} />
        <Phone t0={hookEnd - 0.2} word={p.word} photo={p.photo} bg={p.bg} />
        {s >= t.po - 0.4 ? <FlipCard t0={t.po} front={p.word} label={`po ${p.lang}:`} back={p.meaning} y={1170} /> : null}
      </Scene>
      {/* 3. DLACZEGO */}
      <Scene a={t.sp} b={t.dow}>
        {s < t.wiec + 0.4 ? (
          <AbsoluteFill style={{transform: `rotateX(${ease(s, t.wiec, t.wiec + 0.4) * 70}deg)`, opacity: 1 - ease(s, t.wiec, t.wiec + 0.4), perspective: 1200}}>
            <QueryCard t0={t.sp} label="SPRZEDAJĄCY PISZE:" q={p.seller} y={330} col={PINK} from={1} />
            {s >= t.pl - 0.05 ? <QueryCard t0={t.pl} label="POLACY SZUKAJĄ:" q={p.pl} y={700} col={TEAL} from={-1} /> : null}
          </AbsoluteFill>
        ) : null}
        {s >= t.wiec ? (
          <>
            <Flip3D text="WIDZI MAŁO KTO" t0={t.wiec + 0.1} size={140} color={PINK} y={520} ex="#3b0016" />
            <Flip3D text="= mniej konkurencji" t0={t.wiec + 0.4} size={60} color="white" font={INTER} y={860} />
            <Bars t0={t.wiec + 0.3} />
          </>
        ) : null}
      </Scene>
      {/* 4. DOWÓD */}
      <Scene a={t.dow} b={t.cta} dir={-1}>
        <Stamp t0={t.dow} text="DOWÓD" y={180} />
        <div style={{position: 'absolute', left: CX - 470, top: 560, width: 940, perspective: 1300}}>
          <Img src={staticFile(p.card)} style={{width: 940, borderRadius: 26, boxShadow: `0 0 0 5px ${GREEN}, 0 40px 90px rgba(0,0,0,.7)`,
            transform: `rotateX(${(1 - ease(s, t.dow + 0.15, t.dow + 0.55)) * 70 + 8}deg) translateY(${(1 - ease(s, t.dow + 0.15, t.dow + 0.55)) * 300}px) scale(${1 + 0.05 * ease(s, t.dow + 0.5, t.cta)})`}} />
          <div style={{fontFamily: INTER, fontWeight: 600, fontSize: 40, color: '#e5e7eb', textAlign: 'center', marginTop: 26, opacity: ease(s, t.dow + 0.5, t.dow + 0.8)}}>↑ moje prawdziwe zamówienie z Vinted</div>
        </div>
        <Price v={p.price} t0={t.dow + 0.45} x={CX + 280} y={1080} size={110} count={false} />
      </Scene>
      {/* 5. CTA */}
      <Scene a={t.cta} b={p.total + 1}>
        <Flip3D text="NAPISZ" t0={t.cta} size={170} color="white" y={360} />
        <CTABubble t0={t.cta + 0.2} />
        <Flip3D text="a wyślę Ci całą listę słów" t0={t.cta + 0.7} size={56} color={YEL} font={INTER} y={1180} stagger={0.04} />
      </Scene>
      <Flash at={[...cuts, p.say + p.word.length / 22]} />
      <Captions words={p.words} hideBefore={hookEnd} />
      <div style={{position: 'absolute', top: 0, left: 0, height: 10, width: `${(s / p.total) * 100}%`, background: `linear-gradient(90deg, ${TEAL}, ${YEL})`}} />
      <Audio src={staticFile(p.voice)} />
      <Audio src={staticFile('vt3d/subhit.wav')} volume={0.7} />
      <Sequence from={Math.round(Math.max(0, p.say - 1.2) * fps)}><Audio src={staticFile('vt3d/riser.wav')} volume={0.25} /></Sequence>
      <Sequence from={Math.round(p.say * fps)}><Audio src={staticFile('vt3d/ding.wav')} volume={0.55} /></Sequence>
      {punches.map((c, i) => <Sequence key={'p' + i} from={Math.round(c * fps)}><Audio src={staticFile('vt3d/pop.wav')} volume={0.35} /></Sequence>)}
      {cuts.map((c, i) => <Sequence key={i} from={Math.max(0, Math.round((c - 0.12) * fps))}><Audio src={staticFile('vt3d/whoosh.wav')} volume={0.35} /></Sequence>)}
      <Sequence from={Math.round(t.dow * fps)}><Audio src={staticFile('vt3d/subhit.wav')} volume={0.5} /></Sequence>
    </AbsoluteFill>
  );
};
