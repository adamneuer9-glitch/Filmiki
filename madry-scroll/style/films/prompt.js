// styl: klocki z wypustkami
const Q=['#e3342f','#1d72f3','#ffc21a','#22a652'],INK='#1c2430';
async function init(){await font('Ba','baloo-2',800)}
const tx=(s,X,Y,p,c=INK,o={})=>T(s,X,Y,p,'Ba',c,{w:800,mw:830,...o});
const sh=(c,k)=>{const n=parseInt(c.slice(1),16),f=q=>cl(round(((n>>q)&255)*k),0,255);return`rgb(${f(16)},${f(8)},${f(0)})`};
function brick(X,Y,w,h,c,s,a=1){if(a<=0)return;x.save();x.globalAlpha*=cl(a);const n=max(1,round(w/110));for(let i=0;i<n;i++){const q=X-w/2+(i+.5)*w/n;x.fillStyle=sh(c,.8);x.fillRect(q-33,Y-h/2-26,66,30);x.fillStyle=sh(c,1.12);x.beginPath();x.ellipse(q,Y-h/2-26,33,11,0,0,TAU);x.fill()}x.shadowColor='#0004';x.shadowBlur=24;x.shadowOffsetY=16;RR(X-w/2,Y-h/2,w,h,12,c);x.shadowColor='transparent';RR(X-w/2,Y-h/2,w,h*.18,[12,12,0,0],sh(c,1.12));RR(X-w/2,Y+h/2-h*.14,w,h*.14,[0,0,12,12],sh(c,.8));if(s)tx(s,X,Y+8,h*.56,c===Q[2]?INK:'#fff',{mw:w-50});x.restore()}
const N4=['CEL','ODBIORCA','PRZYKŁAD','GRANICE'];
const tower=(t,n,hl)=>{for(let i=0;i<=n;i++){const k=i<n?1:E(t,S0(4+n)-.05,.35),Y=1160-i*190;brick(540,Y-(1-k)*500,700,150,Q[i],N4[i],k)}};
const one=(i,sub)=>[4+i,(u,t)=>{tower(t,i);tx(sub,540,300,104)}];
const SC=[[0,(u,t)=>{ic('chat',540,620,3,{f:'#c3c9d2'});tx('bla bla bla',540,590,130,'#fff');tx('NUDNE?',540,1080,200)}],[1,(u,t)=>{ic('chat',540,560,2,{f:'#c3c9d2'});tx('?',540,545,220,'#fff');tx('nudne pytanie',540,960,130);tx('= nudna odpowiedź',540,1110,110,Q[0])}],
[2,(u,t)=>{RR(130,520,820,280,50,'#fff');tx('napisz mi post',540,665,130,'#7a8492',{mw:700});ic('no',540,1020,1.3*B(t,at('post')-.1,.3),{f:Q[0]})}],
[3,(u,t)=>{for(let i=0;i<4;i++){const k=B(u,.2+i*.18,.35);brick(320+(i%2)*440,560+floor(i/2)*330,360*k,190*k,Q[i])}tx('4 KLOCKI',540,1150,170)}],
one(0,'po co ci to?'),one(1,'kto to przeczyta?'),one(2,'co ci się podoba?'),one(3,'np. 5 zdań, bez reklamy'),
[8,(u,t)=>{ic('star',540,620,3*B(u,0,.4),{f:Q[2],rot:sin(t*2)*.1});tx('TRIK',540,1090,220)}],
[9,(u,t)=>{RR(110,400,860,560,50,'#fff');tx('„Najpierw zadaj mi',540,560,92);tx('3 pytania,',540,690,130,Q[1]);tx('potem pisz.”',540,820,92);tx('wklej to na końcu',540,1110,96,Q[3])}],
[10,(u,t)=>{ic('bot',540,560,2.3,{f:Q[1],h:'#fff'});for(let i=0;i<3;i++)tx('?',330+i*210,1050,240,Q[[0,2,3][i]],{sc:B(u,.3+i*.25,.3)})}],
[11,(u,t)=>{tower(9e9,3);x.save();x.globalAlpha=.9;tx('SŁABO?',540,330,170,Q[0]);x.restore()}],
[12,(u,t)=>{RR(110,420,860,220,50,'#fff');tx('„popraw to”',470,535,110,'#7a8492');ic('no',890,535,.5*B(u,.2,.3),{f:Q[0]});RR(110,740,860,320,50,'#fff');tx('„Skróć o połowę',540,840,100);tx('i dodaj przykład”',540,960,100);ic('ok',870,1090,.8*B(t,at('źle')-.2,.3),{f:Q[3]})}]];
function draw(t){bgf('#8fd3ff');bgf(grad('#9adcff','#dff4ff'));x.fillStyle='#57b85a';x.fillRect(0,1300,1080,620);for(let j=0;j<6;j++)for(let i=0;i<10;i++){x.fillStyle='#4aa64e';x.beginPath();x.ellipse(i*120+40+(j%2)*0,1340+j*110,40,16,0,0,TAU);x.fill();x.fillStyle='#69cc6c';x.beginPath();x.ellipse(i*120+40,1330+j*110,40,16,0,0,TAU);x.fill()}go(SC,t,'drop');say(t,{f:'Ba',w:800,px:62,c:INK,dim:'#a4adb8',box:'#fff',hi:Q[0],lh:1.22})}
