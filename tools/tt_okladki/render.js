// Okladki TikTok 1080x1920 -> rolki/1012_plan/okladki/
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,'okladki.html'));await p.waitForTimeout(600);
for(let i=1;i<=7;i++){const el=await p.$('#K'+i);await el.screenshot({path:path.join(__dirname,'../../rolki/1012_plan/okladki',`okladka_${i}.jpg`),type:'jpeg',quality:90});}
await b.close();})();
