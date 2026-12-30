// styl: witraż
const LD='#1a1206',W='#fff6dc';let gl;const PAL=['#7a1f3d','#a8324a','#1f4e79','#2f7f8f','#5b2a86','#c0662b','#1d6b4f'];
async function init(){await font('Ri','righteous',400);const P=[];for(let j=0;j<13;j++)for(let i=0;i<8;i++)P.push([i*155+(rnd(i*3+j*17)-.5)*110+(j%2)*70,j*165+(rnd(i*7+j*5)-.5)*110]);gl=[];for(let j=0;j<12;j++)for(let i=0;i<7;i++){const a=P[j*8+i],b=P[j*8+i+1],c=P[j*8+i+9],d=P[j*8+i+8];gl.push([a,b,c],[a,c,d])}}
const tx=(s,X,Y,px,c=W,o={})=>T(s,X,Y,px,'Ri',c,{mw:800,st:LD,sw:px*.16,...o});
const pane=(p,c,w=10)=>{x.beginPath();p.forEach((q,i)=>x[i?'lineTo':'moveTo'](...q));x.closePath();x.fillStyle=c;x.fill();x.strokeStyle=LD;x.lineWidth=w;x.lineJoin='round';x.stroke()};
const gem=(X,Y,r,n,c,rot=0)=>{const q=k=>[X+cos(rot+k/n*TAU)*r,Y+sin(rot+k/n*TAU)*r];for(let k=0;k<n;k++){pane([[X,Y],q(k),q(k+1)],c);x.fillStyle=`rgba(255,255,255,${.06+.20*rnd(k+n)})`;x.fill()}};
const man=(X,Y,s,c)=>{gem(X,Y-150*s,62*s,8,c);pane([[X-95*s,Y-70*s],[X+95*s,Y-70*s],[X+70*s,Y+190*s],[X-70*s,Y+190*s]],c);pane([[X-95*s,Y-70*s],[X,Y+60*s],[X-70*s,Y+190*s]],c)};
const vial=(X,Y,s,c)=>{pane([[X-70*s,Y-130*s],[X+70*s,Y-130*s],[X+95*s,Y-70*s],[X+95*s,Y+190*s],[X-95*s,Y+190*s],[X-95*s,Y-70*s]],'#e8f3f1',12);pane([[X-95*s,Y+20*s],[X+95*s,Y-10*s],[X+95*s,Y+190*s],[X-95*s,Y+190*s]],c,12);pane([[X-80*s,Y-185*s],[X+80*s,Y-185*s],[X+80*s,Y-130*s],[X-80*s,Y-130*s]],'#d8a531',12)};
const SC=[
 [0,(u,t)=>{const k=B(u,0,.5);vial(330,720,1.25*k,'#e0b43a');man(750,740,1.35*k,'#e2574c');tx('1 LEK = 1 OSOBA',540,310,120)}],
 [1,(u,t)=>{for(let i=0;i<9;i++)man(250+(i%3)*290,430+floor(i/3)*300,.62,i===4?'#ffd34d':'#33506b')}],
 [2,(u,t)=>{pane([[130,480],[950,480],[950,1000],[130,1000]],'#e9a781');gem(540,740,170*O(u,.1,.8)*(1+.03*sin(t*3)),9,'#3a1420',t*.1);tx('CZERNIAK',540,310,170);tx('rak skóry',540,1130,100,'#ffd34d')}],
 [3,(u,t)=>{gem(540,640,250,12,'#4a1a2b',t*.08);for(let i=0;i<7;i++){const k=B(t,at('czytają')+i*.12,.25);if(k>0)gem(540+cos(i*.9)*150,640+sin(i*.9)*150,38*k,4,'#ffd34d',t)}tx('BŁĘDY GUZA',540,1080,140,'#ffd34d',{a:E(t,at('błędy')-.2,.2)})}],
 [4,(u,t)=>{vial(540,640,1.7,'#e0b43a');for(let i=0;i<5;i++)gem(430+i*55,790+(i%2)*70+sin(t*2+i)*10,30,4,'#e2574c',i);tx('mRNA',540,1150,200)}],
 [5,(u,t)=>{gem(540,680,120,9,'#4a1a2b');for(let i=0;i<8;i++){const a=i/8*TAU+t*.5,R=lerp(420,205,E(u,.2,1.6));gem(540+cos(a)*R,680+sin(a)*R,66,6,'#3fb7c9',a)}tx('ODPORNOŚĆ SZUKA',540,1210,110)}],
 [6,(u,t)=>{const n=floor(48*E(u,.2,1.5));for(let i=0;i<n;i++)man(170+(i%8)*106,400+floor(i/8)*122,.26,PAL[i%7]);tx('1137 OSÓB',540,1220,160,'#ffd34d')}],
 [7,(u,t)=>{tx('GRUPA A',310,320,90);tx('GRUPA B',770,320,90);vial(310,640,.95,'#3fb7c9');vial(690,640,.8,'#3fb7c9');const k=B(t,at('szczepionkę')-.2,.35);if(k>0)vial(880,640,.8*k,'#e0b43a');tx('znany lek',310,960,72,W,{mw:380});tx('lek + szczepionka',770,960,72,'#ffd34d',{mw:390,a:cl(k)})}],
 [8,(u,t)=>{const k=E(t,at('niższe')-.1,.9);pane([[220,1050],[440,1050],[440,430],[220,430]],'#a8324a',14);const y=lerp(430,690,k);pane([[640,1050],[860,1050],[860,y],[640,y]],'#2f9f8f',14);tx('−42%',750,y-90,150,'#ffd34d',{mw:360,a:k});tx('nawrót lub śmierć',540,1160,86)}],
 [9,(u,t)=>{tx(t<S0(10)?'HACZYK?':'ŻYJĄ DŁUŻEJ?',540,520,170,'#ffd34d');if(t>S0(10))tx('jeszcze nie wiadomo',540,760,96)}],
 [11,(u,t)=>{pane([[190,420],[890,420],[890,980],[190,980]],'#e8dcb8',16);tx('ZGODA USA',540,570,130,W,{mw:600});tx('W TOKU',540,790,170,'#ffd34d',{rot:-.08,sc:B(u,.6,.4)});tx('grudzień 2026',540,1130,90)}],
 [12,(u,t)=>{pane([[130,420],[950,420],[950,980],[130,980]],'#e9a781');gem(330,700,52,9,'#7b4a35');gem(730,700,52+60*E(t,S0(13),1.2),7,t>S0(13)?'#5a1626':'#7b4a35',.2);tx('OGLĄDAJ ZNAMIONA',540,300,110);if(t>S0(13)){tx('zmienia się?',540,1110,110,'#ffd34d')}}],
 [14,(u,t)=>{gem(540,640,280,12,'#1d6b4f',t*.1);tx('+',540,625,420);tx('DERMATOLOG',540,1100,150)}]];
function draw(t){x.fillStyle='#000';x.fillRect(0,0,1080,1920);gl.forEach((p,i)=>pane(p,PAL[floor(rnd(i)*7)],9));gl.forEach((p,i)=>{x.beginPath();p.forEach((q,k)=>x[k?'lineTo':'moveTo'](...q));x.fillStyle=`rgba(255,240,190,${.10+.10*sin(t*1.2+i*.7)})`;x.fill()});x.fillStyle='rgba(12,8,24,.62)';x.fillRect(0,0,1080,1920);play(SC,t);cap(t,{f:'Ri',px:58,c:W,dim:'#8d8172',box:'#140d05e8',Y:1480,mw:820,lh:1.27})}
