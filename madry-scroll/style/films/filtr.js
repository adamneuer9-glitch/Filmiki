// styl: miękkie gradienty, zachód słońca
const W='#fff',DK='#4a1d5e';
async function init(){await font('Ou','outfit',800);await font('Ou','outfit',400)}
const tx=(s,X,Y,px,c=W,o={})=>T(s,X,Y,px,'Ou',c,{w:'800',mw:860,...o});
const orb=(X,Y,r,c,a=1)=>{x.save();x.globalAlpha*=a;const g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,c);g.addColorStop(1,c+'00');x.fillStyle=g;x.fillRect(X-r,Y-r,2*r,2*r);x.restore()};
const P=[['#ff9a5a','#ff5d8f','#8b5cf6'],['#5ac8fa','#4f7cff','#8b5cf6'],['#ffd05a','#ff8a4c','#ff4f7b'],['#34d6b5','#2f9bff','#6a5cff']];
function bg(t,i){const p=P[i%4],g=x.createLinearGradient(0,0,0,1920);p.forEach((c,k)=>g.addColorStop(k/2,c));x.fillStyle=g;x.fillRect(0,0,1080,1920);orb(200+sin(t*.4)*140,400,700,'#ffffff',.28);orb(900+cos(t*.3)*120,1300,760,p[0],.7)}
const glass=(X,Y,w,h,r=50,a=.24)=>{RR(X,Y,w,h,r,`rgba(255,255,255,${a})`);x.strokeStyle='#ffffff88';x.lineWidth=3;x.stroke()};
const sun=(X,Y,r,t)=>{orb(X,Y,r*2.2,'#fff3b0',.9);x.fillStyle='#ffe15a';x.beginPath();x.arc(X,Y,r,0,TAU);x.fill()};
function donut(X,Y,r,k,l,a){x.lineWidth=56;x.lineCap='round';x.strokeStyle='#ffffff40';x.beginPath();x.arc(X,Y,r,0,TAU);x.stroke();x.strokeStyle=W;x.beginPath();x.arc(X,Y,r,-PI/2,-PI/2+TAU*k);x.stroke();tx(round(k*100)+'%',X,Y,130,W);tx(l,X,Y+r+110,80,W,{a})}
function tube(X,Y,s,l){x.save();x.translate(X,Y);x.scale(s,s);x.shadowColor='#0004';x.shadowBlur=40;x.shadowOffsetY=20;x.fillStyle='#fff8ec';x.beginPath();x.moveTo(-130,-230);x.lineTo(130,-230);x.lineTo(105,190);x.lineTo(-105,190);x.fill();RR(-75,190,150,90,18,'#ff8a4c');x.shadowColor='transparent';tx('SPF',0,-80,70,DK);tx(l,0,30,130,'#ff5d8f');x.restore()}
const layer=(Y,h,u,t)=>{RR(140,Y,800,260,30,'#f3b48c');RR(140,Y+110,800,150,30,'#e08f68');x.fillStyle='#fff8ec';x.beginPath();x.moveTo(140,Y+8);for(let X=140;X<=940;X+=20)x.lineTo(X,Y-h+sin(X/60)*6);x.lineTo(940,Y+8);x.fill()};
const rays=(Y0,Y1,t,pass)=>{for(let i=0;i<7;i++){const X=200+i*113;for(let k=0;k<3;k++){const q=(t*.9+k/3+i*.13)%1,through=i/7<pass,e=through?1.45:1;const Y=lerp(Y0,Y1,q*e);if(!through&&q>.97)continue;x.save();x.globalAlpha=sin(PI*cl(q))*.95;line([[X,Y],[X,Y+50]],'#fff27a',14);x.restore()}}};
const SC=[
 [0,(u,t)=>{sun(540,330,120,t);const k=B(u,0,.5);tube(300,760,1.1*k,'30');tube(780,760,1.1*B(u,.15,.5),'50');tx('KTO WYGRA?',540,1200,130)}],
 [1,(u,t)=>{tx('NIE',540,680,460,W,{sc:B(u,0,.3)})}],
 [2,(u,t)=>{tx('ILE UVB ZATRZYMA?',540,250,90);donut(300,680,185,.97*O(u,.2,1.4),'SPF 30',1);if(t>S0(3)-.1)donut(780,680,185,.98*O(t,S0(3),.9),'SPF 50',1);tx('różnica: 1 punkt',540,1230,92,'#fff27a',{a:E(t,at('osiem')-.1,.3)})}],
 [5,(u,t)=>{glass(140,430,800,560);tx('HACZYK',540,640,190,W,{mw:700,sc:B(u,0,.3)});tx('ile kremu nakładasz',540,830,80,W,{mw:700,a:E(t,at('gdzie')-.1,.3)})}],
 [6,(u,t)=>{tx('W LABORATORIUM',540,260,96);rays(380,800,t,0);layer(900,130*E(u,.1,.6)+8,u,t);tx('gruba warstwa',540,1260,86,W,{a:E(t,at('grubą')-.1,.2)})}],
 [7,(u,t)=>{const h=t>S0(8)-.1;tx(h?'OCHRONA W DÓŁ':'U CIEBIE',540,260,110);rays(380,800,t,.5);layer(900,lerp(130,45,E(u,.1,.5)),u,t);tx(h?'mniej więcej o połowę':'połowa albo mniej',540,1260,86,'#fff27a',{a:E(t,h?at('spadała')-.1:at('połowę')-.2,.2)})}],
 [9,(u,t)=>{const k=E(t,at('piętnastka')-.2,.4);tube(540,680,1.6,k<.5?'30':'15');tx(k<.5?'z trzydziestki…':'…robi się 15',540,1240,110,k<.5?W:'#fff27a')}],
 [10,(u,t)=>{tx('CO DZIAŁA?',540,680,170,W,{sc:B(u,0,.3)})}],
 [11,(u,t)=>{tx('1',250,330,220,'#fff27a');tx('NAŁÓŻ WIĘCEJ',600,330,100,W,{mw:560});layer(1000,lerp(40,200,E(t,at('więcej')-.1,.8)),u,t)}],
 [12,(u,t)=>{tx('TWARZ I SZYJA',540,260,110);x.fillStyle='#f3b48c';[[430,-1],[650,1]].forEach(([X,s],i)=>{x.save();x.translate(X,1080);x.rotate(s*.09);RR(-88,-560,176,640,88,'#f3b48c');RR(-52,-540,104,90,48,'#ffd9c2');const k=E(t,at('dwa')+i*.35-.1,.5);if(k>0)RR(-26,-420,52,380*k,26,'#fff8ec');x.restore()});RR(320,1050,450,190,80,'#f3b48c');tx('2 paski kremu',540,1320,90,'#fff27a',{a:E(t,at('paski')-.1,.2)})}],
 [14,(u,t)=>{if(t<S0(15)){tx('CO 2 GODZINY',540,270,120);x.strokeStyle=W;x.lineWidth=26;x.beginPath();x.arc(540,740,270,0,TAU);x.stroke();const a=E(u,.2,1.6)*TAU/6;x.fillStyle='#ffffff55';x.beginPath();x.moveTo(540,740);x.arc(540,740,250,-PI/2,-PI/2+a);x.fill();line([[540,740],[540,560]],W,20);line([[540,740],[540+sin(a)*190,740-cos(a)*190]],'#fff27a',26)}else{tx('PO PŁYWANIU TEŻ',540,330,110);for(let k=0;k<4;k++){x.fillStyle=['#7fe3ff','#4fc3ff','#2f9bff','#2a6fe0'][k];x.beginPath();x.moveTo(0,1920);for(let X=0;X<=1080;X+=20)x.lineTo(X,620+k*140+sin(X/110+t*3+k)*36);x.lineTo(1080,1920);x.fill()}}}],
 [16,(u,t)=>{sun(540,360,130,t);glass(140,600,800,480);tx('LECZYSZ TRĄDZIK?',540,740,96,W,{mw:720});tx('niektóre leki',540,870,76,W,{a:E(t,at('niektóre')-.1,.2)});tx('+ słońce = kłopot',540,975,80,'#fff27a',{a:E(t,at('słońce')-.4,.2)})}]];
const PI_=[0,2,1,2,1,2,2,3,3,0,3,0];
function draw(t){let k=0;SC.forEach((q,i)=>{if(t>=S0(q[0])-.08)k=i});bg(t,PI_[k]);play(SC,t);cap(t,{f:'Ou',w:'800',px:56,c:W,dim:'#ffffff80',Y:1480,mw:840})}
