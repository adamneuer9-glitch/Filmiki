// Renderuje miniatury 1280x720 z miniatury.html -> rolki/yt/miniatury_nowy_styl/
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
await p.goto('file://'+path.join(__dirname,'miniatury.html'));await p.waitForTimeout(800);
const out=path.join(__dirname,'../../rolki/yt/miniatury_nowy_styl');
for(const id of ['A','B','C','D','E']){const el=await p.$('#'+id);await el.screenshot({path:path.join(out,`YT3_dac7_${id}.jpg`),type:'jpeg',quality:92});}
await b.close();})();
