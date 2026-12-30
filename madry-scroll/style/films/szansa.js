// styl: tysiąc kropek, czysta biel
const K='#111',R='#ff2d2d',G='#c9c9c9',Bl='#1f5eff';
async function init(){await font('Ab','archivo-black',400);await font('In','inter',700)}
const tx=(s,X,Y,px,c=K,o={})=>T(s,X,Y,px,'Ab',c,{mw:870,...o});
const sm=(s,X,Y,px,c=K,o={})=>T(s,X,Y,px,'In',c,{w:'700',mw:860,...o});
const D=[...Array(1000)].map((_,i)=>({gx:113+(i%40)*21.9,gy:330+floor(i/40)*36,a:rnd(i)*TAU,r:pow(rnd(i+.5),.5),o:rnd(i+.2)}));
const SICK=488,FP=new Set();for(let i=0;FP.size<50;i++){const k=floor(rnd(i+77)*1000);if(k!==SICK)FP.add(k)}const POS=[SICK,...FP];
const dot=(X,Y,r,c)=>{x.fillStyle=c;x.beginPath();x.arc(X,Y,max(0,r),0,TAU);x.fill()};
const grid=(t,f)=>{for(let i=0;i<1000;i++){const p=D[i],[c,r]=f(i);dot(p.gx,p.gy+sin(t*2+i)*1.5,r,c)}};
const swirl=(t,u)=>{for(let i=0;i<1000;i++){const p=D[i],R_=p.r*430,a=p.a+t*.25*(1.4-p.r);dot(540+cos(a)*R_,720+sin(a)*R_,8,i===SICK?R:K)}};
const cnt=(n,c)=>{dot(540,680,300*1,c);tx(n,540,690,380,'#fff')};
const SC=[
 [0,(u,t)=>{swirl(t,u);x.fillStyle='#fffd';RR(130,560,820,310,20,'#fffffff2');tx('ZAGADKA',540,660,170);sm('Harvard: większość źle',540,790,64,R,{a:E(t,at('większość')-.1,.2)})}],
 [1,(u,t)=>{grid(t,i=>i===SICK?[R,lerp(8,24,E(t,at('jednej')-.1,.3))]:[G,8]);tx('1 na 1000',540,230,140,R,{a:E(t,at('jednej')-.1,.2)})}],
 [2,(u,t)=>{tx('TEST',540,280,170);const k=E(t,at('pięciu')-.1,.4);for(let i=0;i<20;i++){const X=190+(i%5)*175,Y=500+floor(i/5)*180,b=i===12;x.fillStyle=b&&k>.3?R:'#e9e9e9';x.beginPath();x.arc(X,Y,60,0,TAU);x.fill();sm(b&&k>.3?'źle':'ok',X,Y,48,b&&k>.3?'#fff':'#777')}sm('zdrowi: 5% błędnych wyników',540,1240,58,K,{a:k})}],
 [3,(u,t)=>{RR(230,330,620,760,30,'#f4f4f4');sm('TWÓJ WYNIK',540,430,66);const k=B(t,S0(4)-.05,.3);if(k>0){dot(540,720,210*k,R);tx('+',540,705,360*k,'#fff')}sm('DODATNI',540,1010,76,R,{a:cl(k)})}],
 [5,(u,t)=>{tx('?',540,640,720,Bl,{sc:1+.03*sin(t*5)});sm('jaka szansa, że chorujesz?',540,1180,64)}],
 [6,(u,t)=>cnt(t<S0(7)?'3':t<S0(8)?'2':'1',t<S0(7)?Bl:t<S0(8)?K:R)],
 [9,(u,t)=>{tx('95%',540,640,400,K);const k=E(t,S0(10)-.05,.2);line([[170,820],[910,460]],R,50*(k>0?1:0),k||.001)}],
 [11,(u,t)=>{tx('2%',540,640,620,R,{sc:B(u,0,.35)});sm('w przybliżeniu',540,1080,70)}],
 [12,(u,t)=>{const n=1000*E(u,0,1);grid(t,i=>[t>S0(13)-.05&&i===SICK?R:K,i<n?(t>S0(13)&&i===SICK?26:8):0]);tx(t>S0(13)-.05?'1 chora':'1000 osób',540,230,140,t>S0(13)-.05?R:K)}],
 [14,(u,t)=>{const z=at('myli',1)-.1;grid(t,i=>{const j=POS.indexOf(i);return j===0?[R,24]:j>0&&t>z+j*.025?[Bl,15]:[G,8]});tx('+50 pomyłek',540,230,140,Bl,{a:E(t,z,.2)})}],
 [15,(u,t)=>{const k=E(u,.05,.7);POS.forEach((id,j)=>{const p=D[id],X=190+(j%9)*88,Y=430+floor(j/9)*128;dot(lerp(p.gx,X,k),lerp(p.gy,Y,k),lerp(15,34,k),j?Bl:R)});tx('51 dodatnich',540,250,130);tx('1 chory',540,1240,120,R,{a:E(t,at('chory')-.1,.2)})}],
 [16,(u,t)=>{for(let i=0;i<60;i++){const X=180+(i%10)*80,Y=470+floor(i/10)*118,k=B(u,i*.012,.2),g=i<11&&t>at('jedenaście')-.1;x.fillStyle=g?'#12a150':'#d6d6d6';x.beginPath();x.arc(X,Y-26*k,21*k,0,TAU);x.fill();RR(X-26*k,Y,52*k,54*k,18,g?'#12a150':'#d6d6d6')}tx('11 z 60',540,270,190,'#12a150',{a:E(t,at('jedenaście')-.1,.2)});sm('Harvard, 1978',540,1240,60)}],
 [17,(u,t)=>{[['1',R,330],['2','#12a150',750]].forEach(([n,c,X],i)=>{const k=B(t,i?at('drugim')-.1:S0(17),.3);if(k<=0)return;x.save();x.translate(X,690);x.scale(k,k);RR(-160,-260,320,520,30,'#f1f1f1');dot(0,-40,110,c);tx(i?'?':'+',0,-45,170,'#fff');sm('test '+n,0,170,64);x.restore()});tx('+',540,680,120,K);sm('drugi test sprawdza pierwszy',540,1130,60,K,{a:E(t,at('drugim'),.2)})}],
 [18,(u,t)=>{grid(t,i=>i===SICK?[R,22+6*sin(t*6)]:[G,8]);RR(110,560,860,300,20,'#fffffff2');tx('JAK RZADKA?',540,715,150,K,{a:E(t,at('rzadka')-.3,.2)})}]];
function draw(t){x.fillStyle='#fff';x.fillRect(0,0,1080,1920);play(SC,t);x.fillStyle='#fff';x.fillRect(0,1380,1080,200);cap(t,{f:'In',w:'700',px:56,c:K,dim:'#bdbdbd',Y:1475,mw:830})}
