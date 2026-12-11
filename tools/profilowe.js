// Wersje zdjęcia profilowego dla drugiego konta (na bazie oryginalnego profilowego @vint3dziaarzz).
const {chromium} = require('playwright');
const R = '/home/user/Filmiki', F = `${R}/remotion/node_modules/@fontsource`, O = `${R}/rolki/profilowe`;
const fs = require('fs');
const css = `@font-face{font-family:Anton;src:url(file://${F}/anton/files/anton-latin-400-normal.woff2)}
@font-face{font-family:Inter;font-weight:800;src:url(file://${F}/inter/files/inter-latin-800-normal.woff2)}
*{margin:0}body{width:1080px;height:1080px;background:#000;position:relative;overflow:hidden}
.c{position:absolute;inset:0;border-radius:50%;overflow:hidden;background:url(file://${O}/oryginal.png) center/cover}
.ring{position:absolute;inset:0;border-radius:50%;box-sizing:border-box}
.pill{position:absolute;font-family:Anton;letter-spacing:4px;white-space:nowrap;transform:translateX(-50%);box-shadow:0 10px 24px rgba(0,0,0,.35)}`;
const V = {
  A_obwodka_tips: `<div class="c"></div><div class="ring" style="border:44px solid #ffd400"></div>
    <div class="pill" style="left:540px;top:850px;background:#ffd400;color:#111;font-size:100px;padding:0 54px;border-radius:40px;border:8px solid #111">TIPS</div>`,
  B_triki: `<div class="c"></div>
    <div class="pill" style="left:540px;top:600px;background:#1f5b63;color:#fff;font-size:78px;padding:0 44px 4px;border-radius:24px">TRIKI & OKAZJE</div>`,
  C_triki_obwodka: `<div class="c"></div><div class="ring" style="border:40px solid #ffd400"></div>
    <div class="pill" style="left:540px;top:600px;background:#ffd400;color:#111;font-size:78px;padding:0 44px 4px;border-radius:24px">TRIKI & OKAZJE</div>`,
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage({viewport: {width: 1080, height: 1080}});
  for (const [k, h] of Object.entries(V)) {
    fs.writeFileSync(`${O}/_t.html`, `<html><head><meta charset="utf-8"><style>${css}</style></head><body>${h}</body></html>`);
    await p.goto(`file://${O}/_t.html`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    await p.screenshot({path: `${O}/${k}.png`});
  }
  await b.close(); fs.unlinkSync(`${O}/_t.html`);
})();
