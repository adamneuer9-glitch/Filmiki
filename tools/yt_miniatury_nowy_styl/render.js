// Renderuje miniatury 1280x720 -> rolki/yt/miniatury_nowy_styl/
// node render.js            -> miniatury.html (DAC7: A-E)
// node render.js dlugie     -> dlugie.html (L1-L3, filmy z rolek)
// node render.js zarabianie -> zarabianie.html (Z1-Z6)
const {chromium}=require('playwright');const path=require('path');
const set=process.argv[2]==='kompilacja'?{html:'kompilacja.html',ids:['K1','K2','K3','K4'],prefix:'YT6_'}:process.argv[2]==='dlugie'?{html:'dlugie.html',ids:['L1','L2','L3'],prefix:'dlugie_'}:process.argv[2]==='zarabianie'?{html:'zarabianie.html',ids:['Z1','Z2','Z3','Z4','Z5','Z6'],prefix:'zarabianie_'}:{html:'miniatury.html',ids:['A','B','C','D','E'],prefix:'YT3_dac7_'};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
await p.goto('file://'+path.join(__dirname,set.html));await p.waitForTimeout(800);
const out=path.join(__dirname,'../../rolki/yt/miniatury_nowy_styl');
for(const id of set.ids){const el=await p.$('#'+id);await el.screenshot({path:path.join(out,`${set.prefix}${id}.jpg`),type:'jpeg',quality:92});}
await b.close();})();
