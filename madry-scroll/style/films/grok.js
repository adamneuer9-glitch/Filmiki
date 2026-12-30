// styl: gazeta, wycinki
const PP='#efe6d2',IN='#1b1917',RE='#c8201f';
async function init(){await font('Od','old-standard-tt',700);await font('An','anton',400)}
const tx=(s,X,Y,p,c=IN,o={})=>T(s,X,Y,p,'Od',c,{w:700,mw:800,...o}),hd=(s,X,Y,p,c=IN,o={})=>T(s,X,Y,p,'An',c,{mw:800,...o});
const clip=(X,Y,w,h,r,fn,c='#fffaf0')=>{x.save();x.translate(X,Y);x.rotate(r);x.shadowColor='#0007';x.shadowBlur=26;x.shadowOffsetY=12;x.fillStyle=c;x.beginPath();x.moveTo(-w/2,-h/2);for(let i=0;i<=20;i++)x.lineTo(-w/2+w*i/20,-h/2+rnd(i+X)*10);for(let i=0;i<=20;i++)x.lineTo(w/2-w*i/20,h/2-rnd(i+Y)*12);x.fill();x.shadowColor='transparent';fn();x.restore()};
const col=(X,Y,w,n)=>{x.fillStyle='#1b191744';for(let i=0;i<n;i++)x.fillRect(X,Y+i*22,w*(i%5===4?.6:1),9)};
const stamp=(s,X,Y,p,k)=>{if(k<=0)return;x.save();x.translate(X,Y);x.rotate(-.16);x.scale(lerp(2.2,1,cl(k)),lerp(2.2,1,cl(k)));F(p,'An');const w=x.measureText(s).width+70;x.strokeStyle=RE;x.lineWidth=14;x.strokeRect(-w/2,-p*.72,w,p*1.44);hd(s,0,0,p,RE);x.restore()};
const post=(X,Y,r,s,k=1)=>k>0&&clip(X,Y,640*k,170*k,r,()=>{ic('man',-250*k,5,.55*k,{f:'#8a8172'});tx(s,-180*k,0,58*k,IN,{al:'left',mw:440*k})});
const SC=[[0,(u,t)=>{hd('GROK',540,345,210);['PILNE!!!','widzę to na żywo','podobno...','mój kuzyn mówi'].forEach((s,i)=>post(540+(i%2?30:-30),600+i*180,(i%2?.04:-.05),s,B(t,.6+i*.35,.3)))}],
[1,(u,t)=>{clip(540,700,760,560,-.03,()=>{ic('up',0,-60,2,{f:'#2d7a3d'});hd('ZALETA',0,190,130)})}],[2,(u,t)=>{clip(540,700,760,560,.04,()=>{ic('no',0,-60,1.9,{f:RE});hd('PUŁAPKA',0,190,130)})}],
[3,(u,t)=>{post(540,520,-.03,'widziałem na własne oczy');hd('≠',540,790,240,RE,{sc:B(t,at('jeszcze')-.1,.3)});hd('FAKT',540,1070,240)}],
[4,(u,t)=>{hd('TEST 2025',540,330,180);for(let i=0;i<8;i++){const k=B(u,.6+i*.1,.3);ic('mag',240+(i%4)*200,600+floor(i/4)*280,k,{f:i===5?RE:IN,h:'#fffaf0'})}tx('8 wyszukiwarek AI',540,1120,90)}],
[5,(u,t)=>{clip(330,680,380,620,-.05,()=>{tx('„...”',0,-200,130);col(-150,-90,300,13)});hd('→',600,680,150,RE);clip(810,680,270,380,.06,()=>{hd('?',0,0,260,RE)})}],
[6,(u,t)=>{hd('GROK 3',540,320,130);hd(count(t,at('94')-.3,.8,94)+'%',540,690,420,RE);tx('odpowiedzi z błędem',540,1030,96)}],
[7,(u,t)=>{clip(540,680,700,480,-.04,()=>{hd('GROK 3',0,-60,190,'#8a8172');});stamp('STARA WERSJA',560,770,130,E(t,at('stara')-.1,.18))}],
[8,(u,t)=>{hd('ZASADA',540,620,240);hd('ZOSTAŁA',540,900,240,RE)}],
[9,(u,t)=>{ic('chat',540,600,2.9,{f:IN});hd('CO MÓWIĄ',540,570,120,PP);tx('do tego: tak',540,1050,110,'#2d7a3d');ic('ok',540,1210,.7*B(t,at('mówią')-.2,.3),{f:'#2d7a3d'})}],
[10,(u,t)=>{ic('mag',540,540,2.3,{f:IN,h:'#fffaf0'});hd('PRAWDA?',540,980,190);ic('no',540,1200,.7*B(t,at('prawdą')-.3,.3),{f:RE})}],
[11,(u,t)=>{clip(540,680,780,300,-.02,()=>{tx('źródło: www...',0,0,110,'#1a4fb3');x.fillStyle='#1a4fb3';x.fillRect(-310,62,620*E(u,.1,.5),8)});ic('up',760,950,1.1,{f:IN,rot:-.4})}],
[12,(u,t)=>{clip(540,700,720,460,.03,()=>{hd('404',0,0,300,RE)})}],[13,(u,t)=>{post(540,520,-.03,'PILNE!!!');stamp('STOP',540,880,260,E(u,.05,.18))}]];
function draw(t){bgf(PP);col(60,190,280,80);col(400,190,280,80);col(740,190,280,80);x.fillStyle=PP+'cc';x.fillRect(0,0,1080,1920);x.fillStyle=IN;x.fillRect(60,150,960,6);x.fillRect(60,164,960,2);go(SC,t,'drop');x.fillStyle=PP;x.fillRect(0,1340,1080,580);x.fillStyle=IN;x.fillRect(60,1346,960,4);say(t,{f:'Od',w:700,px:64,c:IN,dim:'#1b191755',hi:'#fffaf0',hb:RE});grain(.2)}
