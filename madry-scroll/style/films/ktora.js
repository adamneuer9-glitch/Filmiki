// styl: lotniskowa tablica klapkowa
const YE='#ffd21f',BK='#17181b';
async function init(){await font('Ba','barlow-condensed',700)}
const CH='ABCDEFGHIJKLMNOPRSTUWYZ0123456789';
function flap(s,X,Y,w,h,t,a,c='#fff'){[...s].forEach((q,i)=>{const X0=X+i*(w+8),d=a+i*.045,on=t>d+.32,ch=t<d?' ':on?q:CH[floor(rnd(i+floor(t*24))*CH.length)];RR(X0,Y,w,h,10,'#26282d');x.fillStyle=grad('#34373d','#1f2125',Y,Y+h);x.beginPath();x.roundRect(X0,Y,w,h,10);x.fill();if(q!==' ')T(ch,X0+w/2,Y+h/2+4,h*.86,'Ba',c,{w:700});x.fillStyle='#000a';x.fillRect(X0,Y+h/2-2,w,4)})}
const row=(s,Y,h,t,a,c)=>{const n=[...s].length,w=min(h*.62,(860-8*(n-1))/n);flap(s,540-(n*(w+8)-8)/2,Y,w,min(h,w*1.62),t,a,c)};
const tx=(s,X,Y,p,c='#fff',o={})=>T(s,X,Y,p,'Ba',c,{w:700,mw:850,...o});
const gate=(n,q,ans,i,j,h='')=>[i,(u,t)=>{RR(110,270,860,150,20,YE);ic(n,210,345,.62,{f:BK,h:YE});tx(q,300,347,92,BK,{al:'left',mw:640});const a=S0(j)-.35;ans.forEach((s,k)=>row(s,560+k*230,200,t,a+k*.5,YE));if(h)tx(h,540,1130,76,'#a9adb8',{a:E(t,a+.6,.3)})}];
const SC=[[0,(u,t)=>{row('1 AI',430,330,t,.1,YE);tx('DO WSZYSTKIEGO?',540,1020,140,'#fff',{a:E(t,at('wszystko')-.4,.3)})}],[1,(u,t)=>{ic('shoe',540,560,2.7,{f:YE,h:'#fff'});for(let i=0;i<30;i++){const Y=(rnd(i)*700+t*900)%700+260;x.strokeStyle='#8fc8ff';x.lineWidth=5;x.beginPath();x.moveTo(130+rnd(i+5)*820,Y);x.lineTo(122+rnd(i+5)*820,Y+40);x.stroke()}tx('NA KAŻDĄ POGODĘ',540,1090,130)}],
[2,(u,t)=>{row('ODLOTY',420,220,t,0,'#fff');row('AI 2026',760,220,t,.4,YE);tx('zrób zrzut ekranu',540,1130,84,'#a9adb8')}],
gate('bot','KOD, TRUDNE',['CLAUDE','GPT ASTRA'],3,4),gate('doc','DOKUMENTY, OBRAZY',['GEMINI'],5,6,'od Google'),gate('chat','CO PISZĄ TERAZ',['GROK'],7,8,'sprawdzaj źródła'),gate('server','DUŻO I TANIO',['DEEPSEEK'],9,10,'bez prywatnych danych'),
[11,(u,t)=>{[.93,.92,.9].forEach((v,i)=>{const h=640*v*O(u,.1+i*.1,.5);RR(230+i*220,1090-h,180,h,14,i?'#4a4e57':YE);tx(i+1,320+i*220,1160,100)});tx('PRAWIE REMIS',540,330,150)}],
[12,(u,t)=>{row('TWÓJ',430,240,t,0,'#fff');row('TEST',760,240,t,.25,YE)}],
[13,(u,t)=>{[['1','PYTANIE','samo'],['2','MODELE','dwa'],['5','MINUT','pięć']].forEach(([n,s,w],i)=>{const a=at(w)-.25;flap(n,150,330+i*290,150,240,t,a,YE);tx(s,360,452+i*290,150,'#fff',{al:'left',mw:580,a:E(t,a,.2)})})}],
[14,(u,t)=>{ic('ok',540,560,2.7*B(u,.2,.4),{f:'#4be08a'});tx('TEN, KTÓREGO UŻYJESZ',540,1020,120)}]];
function draw(t){bgf(BK);x.fillStyle='#ffffff08';for(let j=0;j<60;j++)x.fillRect(0,j*32,1080,1);RR(60,190,960,1110,34,'#0e0f11');x.strokeStyle='#3a3d44';x.lineWidth=8;x.stroke();for(let i=0;i<2;i++){x.fillStyle=(floor(t*2)+i)%2?YE:'#4a3d08';x.beginPath();x.arc(100+i*46,232,14,0,TAU);x.fill()}go(SC,t,'flip');say(t,{f:'Ba',w:700,px:70,c:'#fff',dim:'#6d717b',hi:YE,lh:1.2});grain(.08)}
