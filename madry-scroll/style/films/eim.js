// styl: kamera przemysłowa, zakłócenia
const GN='#9dffb0',RD='#ff4d4d';
async function init(){await font('VT','vt323',400);await font('Pi','pixelify-sans',400)}
const tx=(s,X,Y,p,c=GN,o={})=>{T(s,X+6,Y,p,'VT','#ff00664d',{mw:840,...o});T(s,X-6,Y,p,'VT','#00e5ff4d',{mw:840,...o});T(s,X,Y,p,'VT',c,{mw:840,...o})};
const io=(n,X,Y,s,o={})=>ic(n,X,Y,s,{f:'#123d20',k:GN,w:6,h:GN,...o});
const room=()=>{x.strokeStyle='#9dffb044';x.lineWidth=4;for(const i of[-3,-2,-1,0,1,2,3]){x.beginPath();x.moveTo(540+i*130,860);x.lineTo(540+i*330,1290);x.stroke()}for(let j=0;j<5;j++){x.beginPath();x.moveTo(60,860+j*j*27);x.lineTo(1020,860+j*j*27);x.stroke()}};
const heart=(X,Y,s,a)=>{x.save();x.globalAlpha*=a;x.translate(X,Y);x.scale(s,s);x.fillStyle='#ff7fb0';x.beginPath();x.moveTo(0,40);x.bezierCurveTo(-90,-20,-40,-80,0,-35);x.bezierCurveTo(40,-80,90,-20,0,40);x.fill();x.restore()};
const SC=[[0,(u,t)=>{room();io('bot',340,800,1.7);io('bot',740,800,1.7);io('ring',540,560,1.4*B(t,at('ślub')-.3,.4),{f:'#ffe27a',h:'#fff'});for(let i=0;i<7;i++){const q=(t*.5+i/7)%1;heart(200+i*115,760-q*420,.7,(1-q)*E(t,at('ślub')-.2,.3))}}],
[1,(u,t)=>{tx('STOP',540,700,430,RD,{a:floor(t*5)%2?1:.55})}],[2,(u,t)=>{tx('OpenAI',540,520,220);tx('test wewnętrzny',540,740,120);tx('GRUDZIEŃ 2026',540,940,130,'#fff')}],
[3,(u,t)=>{room();for(let i=0;i<8;i++){const a=i/8*TAU+t*.5;io('bot',540+cos(a)*340,820+sin(a)*170,.75+sin(a)*.18)}io('ring',540,780,1,{f:'#ffe27a',h:'#fff'});tx('WIRTUALNE WESELE',540,330,140)}],
[4,(u,t)=>tx('ALE TO NIE WSZYSTKO',540,700,150,RD)],[5,(u,t)=>{io('bot',240,700,1.5);x.setLineDash([26,18]);line([[380,700],[380+360*E(u,.2,.9),700]],RD,12);x.setLineDash([]);x.strokeStyle=GN;x.lineWidth=8;for(const r of[1,.55,.1]){x.beginPath();x.ellipse(850,700,130*r,130,0,0,TAU);x.stroke()}line([[720,700],[980,700]],GN,8);tx('INTERNET',540,1050,190,RD)}],
[6,(u,t)=>tx('UCIEKLI?',540,700,300)],[7,(u,t)=>{const k=E(t,at('zdjął')-.1,.5);io('man',330,740,2);io('lock',760,640+k*260,1.5,{rot:k*.9,f:'#4d1212',k:RD,h:RD});tx('zdjęte zabezpieczenia',540,1190,110)}],
[8,(u,t)=>{tx('szkody na zewnątrz',540,540,130);tx('BRAK',540,800,330,'#fff',{a:E(t,at('nikt')-.1,.2)});tx('tak podaje firma',540,1080,100)}],
[9,(u,t)=>{io('bell',300,680,1.6,{f:'#4d1212',k:RD,h:RD,rot:sin(t*18)*.12});io('man',800,700,1.6);ic('no',550,690,1.1*B(t,at('nie')-.1,.3),{f:RD});tx('nikt nie sprawdził',540,1080,130)}],
[10,(u,t)=>tx('LEKCJA',540,700,330,'#fff')],[11,(u,t)=>{io('key',540,560,2.3);tx('TYLKO TO,',540,880,170);tx('CO POTRZEBNE',540,1040,170,'#fff')}],
[12,(u,t)=>{[['wyśle'],['kupi'],['usunie']].forEach(([s],i)=>{const k=B(t,at(s)-.15,.25);if(k<=0)return;RR(150,340+i*270,780,210,10,'#0b2413');x.strokeStyle=GN;x.lineWidth=6;x.stroke();tx(s+'?',360,445+i*270,140,GN,{mw:360});RR(620,385+i*270,250,120,6,'#9dffb0');T('zgoda',745,445+i*270,90,'VT','#0b2413')})}]];
function draw(t){bgf('#07150c');bgf(grad('#12331d','#050d08'));go(SC,t,'shake');x.fillStyle='#0004';for(let j=0;j<320;j++)x.fillRect(0,j*6,1080,2);const Y=(t*300)%2200-200;x.fillStyle='#9dffb00d';x.fillRect(0,Y,1080,160);T('KAM 07',100,205,64,'VT',GN,{al:'left'});if(floor(t*2)%2){x.fillStyle=RD;x.beginPath();x.arc(860,205,15,0,TAU);x.fill()}T('REC',990,205,64,'VT',GN,{al:'right'});if(rnd(floor(t*8))>.9){x.drawImage(cv,0,700,1080,60,26,700,1080,60)}say(t,{f:'VT',px:78,c:'#e6ffe9',dim:'#5c8a67',hi:'#07150c',hb:GN,lh:1.1});vig(.75);grain(.18)}
