// Miniatury 1280x720 do serii „zarabianie na Vinted” – jasny, „twórcowy” styl (wzór: telefon z liczbą na ekranie + etykieta ze strzałką).
// Bez twarzy (brak zdjęcia właściciela) – miejsce po lewej/prawej można później zająć jego zdjęciem.
// Uruchom: node tools/yt_zarobki_miniatury.js  -> rolki/yt/miniatury_zarobki/*.jpg
const {chromium} = require('playwright');
const fs = require('fs');
const R = '/home/user/Filmiki';
const F = `${R}/remotion/node_modules/@fontsource`;
const SH = `${R}/remotion/public/zarobki/shots`;
const OUT = `${R}/rolki/yt/miniatury_zarobki`;
fs.mkdirSync(OUT, {recursive: true});

const css = `
@font-face{font-family:Anton;src:url(file://${F}/anton/files/anton-latin-ext-400-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:Anton;src:url(file://${F}/anton/files/anton-latin-400-normal.woff2)}
@font-face{font-family:Inter;font-weight:800;src:url(file://${F}/inter/files/inter-latin-ext-800-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:Inter;font-weight:800;src:url(file://${F}/inter/files/inter-latin-800-normal.woff2)}
*{margin:0;box-sizing:border-box} body{width:1280px;height:720px;overflow:hidden;position:relative;font-family:Inter}
.phone{position:absolute;width:330px;height:680px;border-radius:44px;background:#18181c;padding:9px;box-shadow:0 30px 60px rgba(30,20,0,.28)}
.scr{width:100%;height:100%;border-radius:36px;overflow:hidden;position:relative;background:#fff}
.scr img{width:100%;height:100%;object-fit:cover}
.card{position:absolute;left:14px;right:14px;background:#fff;border-radius:22px;padding:14px 18px;box-shadow:0 14px 30px rgba(0,0,0,.25);text-align:left}
.card small{font:800 20px Inter;color:#6b6b75;display:block}
.card b{font:400 66px Anton;color:#0a8f4a;display:block;line-height:1.1;white-space:nowrap}
.lab{position:absolute;font:400 78px Anton;color:#111;line-height:1;text-transform:uppercase;white-space:nowrap}
.hl{background:linear-gradient(transparent 55%, #ffd400 55%);padding:0 6px}
.pill{position:absolute;font:400 150px Anton;line-height:1.05;padding:4px 40px 10px;border-radius:34px;white-space:nowrap;box-shadow:0 14px 0 rgba(0,0,0,.15)}
.tag{position:absolute;font:800 40px Inter;color:#fff;background:#e11d2e;padding:8px 22px;border-radius:12px;text-transform:uppercase;white-space:nowrap;transform:rotate(-3deg)}
svg{position:absolute;overflow:visible}
`;
const arrow = (x, y, w, h, flip = false, col = '#111') => `<svg style="left:${x}px;top:${y}px" width="${w}" height="${h}" viewBox="0 0 100 100" preserveAspectRatio="none">
  <path d="${flip ? 'M95 5 C 60 10, 30 40, 12 85' : 'M5 5 C 40 10, 70 40, 88 85'}" stroke="${col}" stroke-width="7" fill="none" stroke-linecap="round" vector-effect="non-scaling-stroke" style="stroke-width:9px"/>
  <path d="${flip ? 'M12 85 L 6 62 M12 85 L 32 76' : 'M88 85 L 94 62 M88 85 L 68 76'}" stroke="${col}" fill="none" stroke-linecap="round" vector-effect="non-scaling-stroke" style="stroke-width:9px"/></svg>`;
const phone = (shot, focus, x, y, rot, card) => `<div class="phone" style="left:${x}px;top:${y}px;transform:rotate(${rot}deg)"><div class="scr">
  <img src="file://${SH}/${shot}.jpg" style="object-position:0 ${focus * 100}%;transform:scale(1.25);transform-origin:0 ${focus * 100}%">
  ${card ? `<div class="card" style="top:${card.top ?? 250}px"><small>${card.small}</small><b style="color:${card.col ?? '#0a8f4a'};font-size:${card.size ?? 66}px">${card.big}</b></div>` : ''}</div></div>`;

const BG = {
  white: 'background:radial-gradient(90% 90% at 70% 40%, #ffffff 0%, #f3f1ec 100%)',
  warm: 'background:linear-gradient(135deg,#fff6e3 0%,#ffeef0 60%,#fff 100%)',
  mint: 'background:linear-gradient(135deg,#ecfbf3 0%,#ffffff 55%,#fff6dc 100%)',
  yellow: 'background:#ffd400',
};

// 4 układy; t = teksty danego filmu
const V = {
  // A: wzór „MoMike” – telefon z kartą-kwotą, napis z podkreśleniem i strzałka
  A: (t) => `<body style="${BG.white}">${phone(t.shot, t.focus, 830, 30, 6, {small: t.cardSmall, big: t.num, col: t.numCol, size: t.cardSize})}
    <div class="lab" style="left:70px;top:150px;font-size:96px">${t.l1}</div><div class="lab" style="left:70px;top:270px;font-size:96px"><span class="hl">${t.l2}</span></div>
    ${arrow(560, 400, 260, 150)}</body>`,
  // B: wielka liczba w pigułce + czerwona etykieta, telefon z prawdziwym ekranem
  B: (t) => `<body style="${BG.warm}">${phone(t.shot, t.focus, 880, 25, 5)}
    <div class="tag" style="left:60px;top:110px">${t.tag}</div>
    <div class="pill" style="left:55px;top:200px;background:${t.pillBg};color:${t.pillFg};font-size:${t.pillSize ?? 170}px">${t.num}</div>
    <div class="lab" style="left:70px;top:470px;font-size:72px">${t.b2 ?? t.l2}</div>${arrow(735, 530, 140, 90)}</body>`,
  // C: telefon po lewej, tekst po prawej (lustrzany układ – miejsce na twarz po prawej później)
  C: (t) => `<body style="${BG.mint}">${phone(t.shot, t.focus, 70, 25, -5, {small: t.cardSmall, big: t.num, col: t.numCol, size: t.cardSize})}
    <div class="lab" style="left:520px;top:170px;font-size:104px">${t.l1}</div>
    <div class="lab" style="left:520px;top:300px;font-size:104px"><span class="hl">${t.l2}</span></div>
    ${arrow(440, 460, 180, 120, true)}<div class="lab" style="left:640px;top:500px;font-size:54px;color:#e11d2e">${t.l3}</div></body>`,
  // D: żółte tło, czarna liczba – mocny kontrast na liście polecanych
  D: (t) => `<body style="${BG.yellow}">${phone(t.shot, t.focus, 860, 30, 7)}
    <div class="lab" style="left:70px;top:90px;font-size:70px">${t.d1 ?? t.l1}</div>
    <div class="lab" style="left:62px;top:180px;font-size:${t.dSize ?? 230}px">${t.num}</div>
    <div class="tag" style="left:70px;top:520px;background:#111">${t.dTag ?? t.l2}</div>${arrow(660, 440, 180, 120)}</body>`,
};

const FILMS = {
  YTZ1_portfel: {shot: 'P03', focus: 0.45, num: '4 995,88 zł', cardSmall: 'Portfel Vinted', numCol: '#e11d2e', tag: 'Zablokowane', l1: 'Nie mogłem', l2: 'wypłacić', l3: 'zablokowane', pillBg: '#e11d2e', pillFg: '#fff', pillSize: 130, dSize: 160, cardSize: 44, b2: 'Nie mogłem wypłacić', d1: 'Nie mogłem wypłacić', dTag: 'Zablokowane'},
  YTZ2_gucci: {shot: 'A13', focus: 0.9, num: '49 zł', cardSmall: 'Kurtka Gucci', tag: 'Kurtka Gucci', l1: 'Kurtka Gucci', l2: 'Tak szukam', l3: 'okazji', pillBg: '#16a34a', pillFg: '#fff', b2: 'Tak szukam okazji', dTag: 'Tak szukam okazji'},
  YTZ3_top5: {shot: 'A21', focus: 0.26, num: '780 zł', cardSmall: 'Sprzedane', tag: 'Sprzedane', l1: 'Sprzedane', l2: 'Za 1 rzecz', l3: 'top 5', pillBg: '#16a34a', pillFg: '#fff'},
  YTZ4_zarobki: {shot: 'P02', focus: 0.27, num: '4 995,88 zł', cardSmall: 'Portfel Vinted', tag: 'Mój portfel', l1: 'To nie jest', l2: 'zysk', l3: 'pokazuję', pillBg: '#ffd400', pillFg: '#111', pillSize: 130, dSize: 160, cardSize: 44, b2: 'To nie jest zysk', d1: 'Mój portfel Vinted', dTag: 'To nie jest zysk'},
};

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1280, height: 720}});
  for (const [name, t] of Object.entries(FILMS)) {
    for (const [k, fn] of Object.entries(V)) {
      fs.writeFileSync(`${OUT}/_tmp.html`, `<html><head><meta charset="utf-8"><style>${css}</style></head>${fn(t)}</html>`);
      await p.goto(`file://${OUT}/_tmp.html`);
      await p.evaluate(() => document.fonts.ready);
      await p.waitForTimeout(150);
      await p.screenshot({path: `${OUT}/${name}_${k}.jpg`, type: 'jpeg', quality: 92});
    }
  }
  await b.close();
  fs.unlinkSync(`${OUT}/_tmp.html`);
  console.log('ok');
})();
