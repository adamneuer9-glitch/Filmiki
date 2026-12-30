// styl: risograf (dwa kolory, przesunięty druk)
const PA='#f3ead7',CO='#ff5a3c',NV='#22306b';
async function init(){await font('An','anton',400);await font('Ou','outfit',700)}
const tx=(s,X,Y,p,c=NV,o={})=>{if(o.a===0)return;x.save();x.globalCompositeOperation='multiply';T(s,X+9,Y+7,p,'An',c===NV?'#ff5a3c99':'#22306b77',{mw:830,...o});T(s,X,Y,p,'An',c,{mw:830,...o});x.restore()};
const pl=(s,X,Y,p,w=560)=>T(s,X,Y,p,'An',PA,{mw:w});const ii=(n,X,Y,s,c=NV,h=PA,o={})=>{x.save();ic(n,X+10,Y+9,s,{f:c===NV?'#ff5a3c':'#22306b',h:PA,...o,a:.5*(o.a??1)});ic(n,X,Y,s,{f:c,h,...o});x.restore()};
const dots=(X,Y,r,c)=>{x.fillStyle=c;for(let i=-14;i<=14;i++)for(let j=-14;j<=14;j++){const d=hypot(i,j)/14;if(d<1){x.beginPath();x.arc(X+i*r/14,Y+j*r/14,r/14*.62*(1-d*.75),0,TAU);x.fill()}}};
const SC=[[0,(u,t)=>{dots(540,700,440,CO);tx('OPUS',540,540,300);tx('5.6',540,900,430,NV,{sc:B(t,at('56')-.1,.4)})}],
[1,(u,t)=>{ii('man',540,590,2.3);tx('A TY?',540,1100,220,CO)}],
[2,(u,t)=>{dots(540,700,400,CO);tx('21',540,640,480);tx('GRUDNIA 2026',540,1020,130)}],
[3,(u,t)=>{tx('CENA',540,360,170);RR(180,560,720,130,20,NV);RR(180,790,720*E(u,.4,.8),130,20,CO);pl('5.5',290,627,96);pl('5.6',290,857,96);tx('BEZ ZMIAN',540,1090,150,CO,{a:E(t,at('sama')-.1,.2)})}],
[4,(u,t)=>{ii('eye',540,520,2.4);for(let i=0;i<5;i++){const h=(90+i*62)*O(t,at('wykresy')-.3+i*.08,.4);x.fillStyle=i%2?CO:NV;x.fillRect(190+i*78,1130-h,58,h)}if(t>at('dokumenty')-.7)ii('doc',800,980,1.35*B(t,at('dokumenty')-.7,.3),CO)}],
[5,(u,t)=>{const k=E(t,at('56',1)-.3,.8),v=round(lerp(31,56,k));tx('TEST PROGRAMOWANIA',540,300,100);x.fillStyle='#22306b33';x.fillRect(150,960,780,110);x.fillStyle=CO;x.fillRect(150,960,780*v/100,110);tx(v+'%',540,680,430)}],
[6,(u,t)=>{ii('chat',540,620,3,CO);pl('NASZE WYNIKI:',540,520,100);pl('SUPER',540,650,130);tx('dane od firmy',540,1080,120)}],
[7,(u,t)=>{[0,1].forEach(i=>{const X=310+i*460;ii('doc',X,620,2);ii('no',X,900,1*B(t,at('gorzej')-.1+i*.15,.3),CO)});tx('2 NIEZALEŻNE TESTY',540,300,110);tx('GORZEJ NIŻ STARSZE',540,1130,110,CO)}],
[8,(u,t)=>{for(let i=0;i<4;i++)for(let j=0;j<4;j++){x.strokeStyle=NV;x.lineWidth=7;x.strokeRect(200+i*170,420+j*130,170,130)}ii('no',540,680,4*B(t,at('tabelkom')-.2,.3),CO)}],
[9,(u,t)=>{ii('doc',540,640,3.2);tx('TWOJE ZADANIE',540,1120,140,CO)}],
[10,(u,t)=>{ii('doc',540,420,1.4);line([[450,580],[320,740]],CO,16,E(u,.2,.4));line([[630,580],[760,740]],CO,16,E(u,.2,.4));ii('bot',310,940,1.6);ii('bot',770,940,1.6,CO)}],
[11,(u,t)=>{ii('bot',540,620,2.8);ii('ok',800,420,1.4*B(t,at('mniej')-.1,.3),CO);tx('MNIEJ POPRAWEK',540,1120,140)}]];
function draw(t){bgf(PA);x.fillStyle='#22306b14';for(let i=0;i<28;i++)for(let j=0;j<48;j++){x.beginPath();x.arc(i*40+(j%2)*20,j*40,4+3*sin(i*.5+j*.3+t),0,TAU);x.fill()}go(SC,t,'turn');say(t,{f:'Ou',w:700,px:62,c:NV,dim:'#22306b55',hi:PA,hb:CO});grain(.25)}
