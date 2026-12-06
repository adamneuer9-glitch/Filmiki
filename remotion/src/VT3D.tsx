import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, continueRender, delayRender, Easing} from 'remotion';
import '@fontsource/anton/index.css';
import '@fontsource/inter/800.css';
import '@fontsource/inter/600.css';

// VintedTips 7.12 – test montażu „3D / premium” (ten sam lektor i scenariusz co H4–H6).
const fh = delayRender('fonts-vt3d');
Promise.all(['104px Anton', '800 40px Inter', '600 34px Inter'].map((f) => document.fonts.load(f, 'ŁŚŻĄĘĆŃÓŹ AZ'))).then(() => continueRender(fh));

type Word = [string, number, number];
export type VT3DProps = {
  voice: string; words: Word[]; photo: string; card: string; price: number; brand: string;
  hook1: string; hook2: string; word: string; lang: string; meaning: string; seller: string; pl: string;
  t: {word: number; po: number; sp: number; pl: number; wiec: number; dow: number; cta: number};
  bg: string[]; total: number;
};
export const vt3dDefaults: VT3DProps = {voice: '', words: [], photo: '', card: '', price: 0, brand: '', hook1: '', hook2: '', word: '', lang: '',
  meaning: '', seller: '', pl: '', t: {word: 6, po: 8, sp: 10, pl: 13, wiec: 14.5, dow: 16.5, cta: 18.4}, bg: [], total: 21};
export const vt3dDuration = (p: VT3DProps) => Math.ceil(p.total * 30);

export const ANTON = 'Anton, sans-serif';
export const INTER = 'Inter, sans-serif';
export const YEL = '#FFD233';
export const GREEN = '#22C55E';
export const PINK = '#FF3D7F';
export const TEAL = '#09B1BA';
export const CX = 500; // treść lekko w lewo (prawa strona = przyciski TikToka)
export const EXTRUDE = (c: string, n = 10) => Array.from({length: n}, (_, i) => `${i + 1}px ${i + 1}px 0 ${c}`).join(',') + ',0 18px 40px rgba(0,0,0,.6)';

export const useT = () => { const f = useCurrentFrame(); const {fps} = useVideoConfig(); return {f, fps, s: f / fps}; };
export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const ease = (s: number, a: number, b: number) => interpolate(s, [a, b], [0, 1], {...clamp, easing: Easing.bezier(0.2, 0.8, 0.2, 1)});

// ---------- TŁO 3D: zorza + podłoga z siatki + pływające karty z prawdziwych zamówień ----------
export const Background: React.FC<{bg: string[]}> = ({bg}) => {
  const {s} = useT();
  const blobs = [[PINK, 0], [TEAL, 2], ['#7C3AED', 4]] as const;
  return (
    <AbsoluteFill style={{background: 'radial-gradient(120% 80% at 50% 20%, #1b1430 0%, #0a0b12 60%, #050508 100%)', overflow: 'hidden'}}>
      {blobs.map(([c, o], i) => (
        <div key={i} style={{position: 'absolute', width: 900, height: 900, borderRadius: '50%', background: c, opacity: 0.22, filter: 'blur(140px)',
          left: 90 + Math.sin(s * 0.35 + o) * 320, top: 300 + i * 420 + Math.cos(s * 0.3 + o) * 220}} />
      ))}
      <div style={{position: 'absolute', inset: 0, perspective: 900}}>
        <div style={{position: 'absolute', left: -1200, right: -1200, bottom: -500, height: 1400, transform: 'rotateX(76deg)', transformOrigin: '50% 100%',
          backgroundImage: 'linear-gradient(rgba(9,177,186,.35) 2px, transparent 2px), linear-gradient(90deg, rgba(9,177,186,.35) 2px, transparent 2px)',
          backgroundSize: '120px 120px', backgroundPosition: `0px ${(s * 140) % 120}px`, maskImage: 'linear-gradient(to top, black 10%, transparent 85%)', WebkitMaskImage: 'linear-gradient(to top, black 10%, transparent 85%)'}} />
        {bg.map((src, i) => {
          const z = -300 - (i % 4) * 380; const x = ((i * 337) % 1000) - 80; const y0 = ((i * 523) % 1700) - 100;
          const y = ((y0 - s * (40 + (i % 3) * 25)) % 2100 + 2100) % 2100 - 250;
          return <Img key={i} src={staticFile(src)} style={{position: 'absolute', left: x, top: y, width: 230, height: 252, objectFit: 'cover', borderRadius: 26,
            transform: `translateZ(${z}px) rotateY(${Math.sin(s * 0.6 + i) * 28}deg) rotateZ(${(i % 2 ? 1 : -1) * 8}deg)`, opacity: 0.38, filter: `blur(${(i % 4) * 2.2}px) saturate(1.1)`,
            boxShadow: '0 30px 60px rgba(0,0,0,.6)'}} />;
        })}
      </div>
      <AbsoluteFill style={{background: 'radial-gradient(70% 55% at 46% 45%, transparent 0%, rgba(0,0,0,.55) 100%)'}} />
    </AbsoluteFill>
  );
};

// ---------- przejście: najazd z rozmyciem (wejście) i odjazd w głąb (wyjście) ----------
export const Scene: React.FC<{a: number; b: number; children: React.ReactNode; dir?: number}> = ({a, b, children, dir = 1}) => {
  const {s} = useT();
  if (s < a - 0.01 || s > b + 0.3) return null;
  const pin = a <= 0 ? 1 : ease(s, a, a + 0.32); const pout = ease(s, b - 0.05, b + 0.25);
  const scale = (1.35 - 0.35 * pin) * (1 - 0.25 * pout);
  const blur = 22 * (1 - pin) + 26 * pout;
  const rot = (1 - pin) * 18 * dir - pout * 25 * dir;
  return (
    <AbsoluteFill style={{perspective: 1400}}>
      <AbsoluteFill style={{transform: `scale(${scale}) rotateY(${rot}deg) translateX(${-pout * 260 * dir}px)`, filter: `blur(${blur}px)`, opacity: Math.min(pin * 1.4, 1 - pout)}}>
        {children}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const Flash: React.FC<{at: number[]}> = ({at}) => {
  const {s} = useT();
  const o = Math.max(0, ...at.map((t) => 1 - Math.abs(s - t) / 0.09)) * 0.45;
  return <AbsoluteFill style={{background: 'white', opacity: o, mixBlendMode: 'screen'}} />;
};

// nagłówek: słowa wskakują obrotem 3D jedno po drugim
export const Flip3D: React.FC<{text: string; t0: number; size: number; color: string; font?: string; y: number; stagger?: number; ex?: string}> = ({text, t0, size, color, font = ANTON, y, stagger = 0.07, ex = '#000'}) => {
  const {f, fps} = useT();
  return (
    <div style={{position: 'absolute', top: y, left: 0, width: 1000, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: size * 0.22, perspective: 900}}>
      {text.split(' ').map((w, i) => {
        const p = spring({frame: f - (t0 + i * stagger) * fps, fps, config: {damping: 13, stiffness: 140}});
        return <span key={i} style={{display: 'inline-block', fontFamily: font, fontWeight: 800, fontSize: size, color, lineHeight: 1.05, textTransform: font === ANTON ? 'uppercase' : 'none',
          transform: `rotateX(${(1 - p) * -95}deg) translateZ(${(1 - p) * -200}px)`, transformOrigin: '50% 100%', opacity: Math.min(1, p * 2), textShadow: EXTRUDE(ex, font === ANTON ? 9 : 4)}}>{w}</span>;
      })}
    </div>
  );
};

export const Price: React.FC<{v: number; t0: number; x: number; y: number; size?: number; count?: boolean}> = ({v, t0, x, y, size = 120, count = true}) => {
  const {f, fps, s} = useT();
  const p = spring({frame: f - t0 * fps, fps, config: {damping: 9, stiffness: 160}});
  const n = count ? Math.round(v * (0.75 + 0.25 * ease(s, Math.max(0, t0), Math.max(0, t0) + 0.35))) : v;
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${p}) rotate(${-8 + Math.sin(s * 3) * 2}deg)`, background: GREEN, borderRadius: 28,
      padding: '10px 34px', whiteSpace: 'nowrap', fontFamily: ANTON, fontSize: size, color: 'white', textShadow: '0 4px 0 rgba(0,0,0,.35)', boxShadow: '0 20px 50px rgba(34,197,94,.55), inset 0 -8px 0 rgba(0,0,0,.18)'}}>{n} ZŁ</div>
  );
};

// zdjęcie produktu jako karta 3D z połyskiem
export const PhotoCard: React.FC<{src: string; t0: number; x: number; y: number; w: number; fromRot?: number}> = ({src, t0, x, y, w, fromRot = -75}) => {
  const {f, fps, s} = useT();
  const p = spring({frame: f - t0 * fps, fps, config: {damping: 14, stiffness: 90}});
  const sheen = ((s - t0) * 0.9) % 2.2;
  return (
    <div style={{position: 'absolute', left: x - w / 2, top: y - w * 0.55, width: w, height: w * 1.1, perspective: 1200}}>
      <div style={{width: '100%', height: '100%', borderRadius: 44, overflow: 'hidden', position: 'relative',
        transform: `translateZ(${(1 - p) * -900}px) rotateY(${fromRot * (1 - p) + Math.sin(s * 0.9) * 9}deg) rotateX(${Math.cos(s * 0.7) * 6}deg)`,
        boxShadow: '0 50px 90px rgba(0,0,0,.7), 0 0 0 6px rgba(255,255,255,.12)', opacity: Math.min(1, p * 1.5)}}>
        <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${1.04 + 0.06 * ease(s, t0, t0 + 6)})`}} />
        <div style={{position: 'absolute', top: -200, bottom: -200, width: 160, left: -300 + sheen * 700, transform: 'rotate(20deg)', background: 'linear-gradient(90deg, transparent, rgba(255,255,255,.45), transparent)'}} />
      </div>
    </div>
  );
};

export const Glass: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <div style={{background: 'rgba(255,255,255,.09)', border: '2px solid rgba(255,255,255,.22)', borderRadius: 38, backdropFilter: 'blur(24px)', boxShadow: '0 30px 80px rgba(0,0,0,.55), inset 0 1px 0 rgba(255,255,255,.35)', ...style}}>{children}</div>
);

export const Search: React.FC<{text: string; t0: number; cps?: number; w?: number}> = ({text, t0, cps = 14, w = 470}) => {
  const {s} = useT();
  const n = Math.max(0, Math.min(text.length, Math.floor((s - t0) * cps)));
  const caret = Math.floor(s * 2.5) % 2 === 0 && n < text.length + 2;
  return (
    <div style={{width: w, height: 86, borderRadius: 43, background: '#F2F3F5', display: 'flex', alignItems: 'center', padding: '0 28px', gap: 16, boxShadow: 'inset 0 2px 6px rgba(0,0,0,.12)'}}>
      <svg width="38" height="38" viewBox="0 0 24 24"><circle cx="10" cy="10" r="7" stroke="#6b7280" strokeWidth="2.6" fill="none" /><line x1="15.5" y1="15.5" x2="21" y2="21" stroke="#6b7280" strokeWidth="2.6" strokeLinecap="round" /></svg>
      <span style={{fontFamily: INTER, fontWeight: 600, fontSize: 40, color: '#111', whiteSpace: 'nowrap', overflow: 'hidden'}}>{text.slice(0, n)}{caret ? <span style={{color: TEAL}}>|</span> : null}</span>
    </div>
  );
};

// telefon 3D z wyszukiwarką
export const Phone: React.FC<{t0: number; word: string; photo: string; bg: string[]}> = ({t0, word, photo, bg}) => {
  const {f, fps, s} = useT();
  const p = spring({frame: f - t0 * fps, fps, config: {damping: 15, stiffness: 80}});
  const shown = s > t0 + 0.3 + word.length / 14 + 0.25;
  const tiles = [photo, ...bg.slice(0, 3)];
  return (
    <div style={{position: 'absolute', left: CX - 290, top: 360, width: 580, height: 1120, perspective: 1600}}>
      <div style={{width: '100%', height: '100%', borderRadius: 86, background: '#0d0d10', padding: 18, boxSizing: 'border-box',
        transform: `rotateY(${(1 - p) * 70 - 14 + Math.sin(s * 0.8) * 5}deg) rotateX(${8 + Math.cos(s * 0.6) * 3}deg) translateZ(${(1 - p) * -500}px)`,
        boxShadow: '30px 60px 120px rgba(0,0,0,.75), inset 0 0 0 3px #3a3a42, 0 0 0 4px #1c1c22', transformStyle: 'preserve-3d'}}>
        <div style={{width: '100%', height: '100%', borderRadius: 70, background: 'white', overflow: 'hidden', position: 'relative'}}>
          <div style={{height: 70, display: 'flex', justifyContent: 'center', alignItems: 'center'}}><div style={{width: 170, height: 40, borderRadius: 20, background: '#0d0d10'}} /></div>
          <div style={{padding: '6px 30px 20px', fontFamily: INTER, fontWeight: 800, fontSize: 44, color: TEAL}}>Vinted</div>
          <div style={{padding: '0 22px'}}><Search text={word} t0={t0 + 0.3} w={500} /></div>
          <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 16, padding: 22}}>
            {tiles.map((src, i) => {
              const q = ease(s, t0 + 0.3 + word.length / 14 + i * 0.08, t0 + 0.6 + word.length / 14 + i * 0.08);
              return <div key={i} style={{height: 300, borderRadius: 22, overflow: 'hidden', background: '#eceef1', transform: `scale(${0.6 + 0.4 * q})`, opacity: shown ? q : 0,
                outline: i === 0 ? `6px solid ${GREEN}` : 'none'}}><Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', filter: i ? 'blur(3px) brightness(.9)' : 'none'}} /></div>;
            })}
          </div>
        </div>
      </div>
    </div>
  );
};

// karta obracana 3D: przód = słowo, tył = znaczenie
export const FlipCard: React.FC<{t0: number; front: string; label: string; back: string; y: number}> = ({t0, front, label, back, y}) => {
  const {f, fps} = useT();
  const pin = spring({frame: f - (t0 - 0.35) * fps, fps, config: {damping: 14}});
  const flip = spring({frame: f - (t0 + 0.15) * fps, fps, config: {damping: 12, stiffness: 110}});
  const face: React.CSSProperties = {position: 'absolute', inset: 0, backfaceVisibility: 'hidden', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', borderRadius: 40};
  return (
    <div style={{position: 'absolute', left: CX - 430, top: y, width: 860, height: 300, perspective: 1400, transform: `scale(${pin})`}}>
      <div style={{position: 'relative', width: '100%', height: '100%', transformStyle: 'preserve-3d', transform: `rotateX(${flip * 180}deg)`}}>
        <div style={{...face, background: 'linear-gradient(135deg,#1f2937,#111827)', border: '3px solid rgba(255,255,255,.2)'}}>
          <div style={{fontFamily: ANTON, fontSize: 130, color: 'white'}}>{front.toUpperCase()}</div>
        </div>
        <div style={{...face, transform: 'rotateX(180deg)', background: `linear-gradient(135deg, ${YEL}, #FFB800)`, boxShadow: '0 30px 80px rgba(255,210,51,.35)'}}>
          <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 46, color: '#3b2f00'}}>{label}</div>
          <div style={{fontFamily: ANTON, fontSize: 124, color: '#111', lineHeight: 1.05}}>{back.toUpperCase()}</div>
        </div>
      </div>
    </div>
  );
};

export const QueryCard: React.FC<{t0: number; label: string; q: string; y: number; col: string; from: number}> = ({t0, label, q, y, col, from}) => {
  const {f, fps} = useT();
  const p = spring({frame: f - t0 * fps, fps, config: {damping: 14, stiffness: 100}});
  return (
    <div style={{position: 'absolute', left: CX - 440, top: y, width: 880, perspective: 1200}}>
      <Glass style={{padding: '30px 34px', transform: `rotateY(${(1 - p) * 80 * from}deg) translateX(${(1 - p) * 500 * from}px)`, opacity: Math.min(1, p * 1.6)}}>
        <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 42, color: col, marginBottom: 18, letterSpacing: 1}}>{label}</div>
        <Search text={q} t0={t0 + 0.2} cps={20} w={810} />
      </Glass>
    </div>
  );
};

export const Bars: React.FC<{t0: number}> = ({t0}) => {
  const {s} = useT();
  const k = ease(s, t0 + 0.2, t0 + 1.0);
  const bars = [['szukasz po polsku', 1, '#9CA3AF'], ['szukasz po obcemu', 1 - 0.78 * k, GREEN]] as const;
  return (
    <div style={{position: 'absolute', left: CX - 400, top: 1180, width: 800, display: 'flex', gap: 60, alignItems: 'flex-end', height: 300, opacity: ease(s, t0, t0 + 0.2)}}>
      {bars.map(([l, h, c], i) => (
        <div key={i} style={{flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
          <div style={{width: 170, height: 260 * h, borderRadius: 20, background: c, boxShadow: `0 0 40px ${c}88`}} />
          <div style={{fontFamily: INTER, fontWeight: 600, fontSize: 30, color: '#d1d5db', marginTop: 12}}>konkurencja</div>
          <div style={{fontFamily: INTER, fontWeight: 800, fontSize: 30, color: c}}>{l}</div>
        </div>
      ))}
    </div>
  );
};

export const Stamp: React.FC<{t0: number; text: string; y: number}> = ({t0, text, y}) => {
  const {f, fps} = useT();
  const p = spring({frame: f - t0 * fps, fps, config: {damping: 10, stiffness: 220}});
  return <div style={{position: 'absolute', left: CX - 300, width: 600, top: y, textAlign: 'center', fontFamily: ANTON, fontSize: 150, color: GREEN,
    transform: `scale(${3 - 2 * p}) rotate(-6deg)`, opacity: Math.min(1, p * 2), border: `10px solid ${GREEN}`, borderRadius: 30, textShadow: '0 0 30px rgba(34,197,94,.6)'}}>{text}</div>;
};

export const Captions: React.FC<{words: Word[]; hideBefore: number}> = ({words, hideBefore}) => {
  const {s} = useT();
  if (s < hideBefore) return null;
  const chunks: Word[][] = []; let cur: Word[] = [];
  words.forEach((w, i) => { cur.push(w); const n = words[i + 1]; if (!n || /[.?!,:]$/.test(w[0]) || cur.length >= 3 || n[1] - w[2] > 0.3) { chunks.push(cur); cur = []; } });
  const c = chunks.find((ch) => s >= ch[0][1] - 0.05 && s < ch[ch.length - 1][2] + 0.15);
  if (!c) return null;
  const p = ease(s, c[0][1] - 0.05, c[0][1] + 0.08);
  return (
    <div style={{position: 'absolute', left: 0, width: 1000, top: 1560, display: 'flex', justifyContent: 'center', gap: 18, transform: `scale(${0.8 + 0.2 * p}) translateY(${(1 - p) * 30}px)`}}>
      {c.map(([w, a, b], i) => {
        const on = s >= a && s < b + 0.05;
        return <span key={i} style={{fontFamily: ANTON, fontSize: 82, color: on ? YEL : 'white', textTransform: 'uppercase', textShadow: EXTRUDE('#000', 6),
          transform: on ? 'scale(1.1) translateY(-6px)' : 'none', display: 'inline-block'}}>{w.replace(/[.,:]$/, '')}</span>;
      })}
    </div>
  );
};

export const VT3D: React.FC<VT3DProps> = (p) => {
  const {s, fps} = useT();
  const t = p.t;
  const cuts = [t.word, t.sp, t.dow, t.cta];
  const prog = s / p.total;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Background bg={p.bg} />
      {/* 1. HOOK */}
      <Scene a={0} b={t.word}>
        <Flip3D text={p.hook1} t0={-0.8} size={118} color="white" y={150} />
        <Flip3D text={p.hook2} t0={-0.6} size={58} color={YEL} font={INTER} y={300} stagger={0.05} ex="#000" />
        <PhotoCard src={p.photo} t0={-0.35} x={CX} y={900} w={560} />
        <Price v={p.price} t0={-0.2} x={CX + 230} y={1180} count={false} />
      </Scene>
      {/* 2. SŁOWO */}
      <Scene a={t.word} b={t.sp} dir={-1}>
        <Flip3D text="WPISZ NA VINTED" t0={t.word} size={92} color="white" y={160} />
        <Phone t0={t.word} word={p.word} photo={p.photo} bg={p.bg} />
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
        <PhotoCard src={p.photo} t0={t.dow + 0.1} x={CX} y={720} w={430} fromRot={70} />
        <Price v={p.price} t0={t.dow + 0.35} x={CX + 190} y={930} size={96} count={false} />
        <div style={{position: 'absolute', left: CX - 470, top: 1080, width: 940, perspective: 1300}}>
          <Img src={staticFile(p.card)} style={{width: 940, borderRadius: 26, boxShadow: `0 0 0 5px ${GREEN}, 0 40px 90px rgba(0,0,0,.7)`,
            transform: `rotateX(${(1 - ease(s, t.dow + 0.25, t.dow + 0.7)) * 70 + 10}deg) translateY(${(1 - ease(s, t.dow + 0.25, t.dow + 0.7)) * 300}px)`}} />
          <div style={{fontFamily: INTER, fontWeight: 600, fontSize: 38, color: '#cbd5e1', textAlign: 'center', marginTop: 26, opacity: ease(s, t.dow + 0.6, t.dow + 0.9)}}>↑ moje prawdziwe zamówienie</div>
        </div>
      </Scene>
      {/* 5. CTA */}
      <Scene a={t.cta} b={p.total + 1}>
        <Flip3D text="NAPISZ" t0={t.cta} size={170} color="white" y={360} />
        <CTABubble t0={t.cta + 0.2} />
        <Flip3D text="a wyślę Ci całą listę słów" t0={t.cta + 0.7} size={56} color={YEL} font={INTER} y={1180} stagger={0.04} />
      </Scene>
      <Flash at={cuts} />
      <Captions words={p.words} hideBefore={t.word} />
      <div style={{position: 'absolute', top: 0, left: 0, height: 10, width: `${prog * 100}%`, background: `linear-gradient(90deg, ${TEAL}, ${YEL})`}} />
      <Audio src={staticFile(p.voice)} />
      {cuts.map((c, i) => <Sequence key={i} from={Math.max(0, Math.round((c - 0.12) * fps))}><Audio src={staticFile('vt3d/whoosh.wav')} volume={0.35} /></Sequence>)}
      <Sequence from={Math.round(0.15 * fps)}><Audio src={staticFile('vt3d/pop.wav')} volume={0.5} /></Sequence>
      <Sequence from={Math.round(t.dow * fps)}><Audio src={staticFile('vt3d/ding.wav')} volume={0.45} /></Sequence>
    </AbsoluteFill>
  );
};

export const CTABubble: React.FC<{t0: number}> = ({t0}) => {
  const {f, fps, s} = useT();
  const p = spring({frame: f - t0 * fps, fps, config: {damping: 8, stiffness: 150}});
  return (
    <div style={{position: 'absolute', left: CX - 360, top: 640, width: 720, height: 400, perspective: 1200}}>
      <div style={{width: '100%', height: '100%', transform: `scale(${p}) rotateY(${Math.sin(s * 2) * 12}deg) rotateX(${Math.cos(s * 1.6) * 6}deg)`, position: 'relative'}}>
        <div style={{position: 'absolute', inset: 0, borderRadius: 70, background: `linear-gradient(135deg, ${PINK}, #ff7a45)`, boxShadow: '0 40px 100px rgba(255,61,127,.5), inset 0 -14px 0 rgba(0,0,0,.18)',
          display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: ANTON, fontSize: 170, color: 'white', textShadow: EXTRUDE('#9b0d3d', 8)}}>SŁOWA</div>
        <div style={{position: 'absolute', left: 90, bottom: -70, width: 0, height: 0, borderLeft: '60px solid transparent', borderRight: '60px solid transparent', borderTop: '90px solid #ff5a62'}} />
      </div>
    </div>
  );
};
