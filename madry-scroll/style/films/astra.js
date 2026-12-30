// styl: kosmos i gwiazdozbiory
const Wh='#eef3ff',GO='#ffd88a',CY='#7fd8ff';let S1;
async function init(){await font('Ou','outfit',700);await font('Ou','outfit',400);S1=[...Array(260)].map((_,i)=>[rnd(i)*1080,rnd(i+900)*1920,rnd(i+50)*2.6+.6,rnd(i+7)*6])}
const tx=(s,X,Y,p,c=Wh,o={})=>{x.save();x.shadowColor=c;x.shadowBlur=34;T(s,X,Y,p,'Ou',c,{w:700,mw:830,...o});x.restore()};
const con=(p,k,c=CY)=>{x.save();x.shadowColor=c;x.shadowBlur=26;line(p,c,4,k);p.forEach((q,i)=>{if(k>=i/(p.length-1)-.01){x.fillStyle='#fff';x.beginPath();x.arc(q[0],q[1],11,0,TAU);x.fill()}});x.restore()};
const gl=(n,X,Y,s,c=CY,o={})=>{x.save();x.shadowColor=c;x.shadowBlur=40;ic(n,X,Y,s,{f:'#0b1640',k:c,w:5,h:c,...o});x.restore()};
const planet=(X,Y,r,a,b)=>{const g=x.createRadialGradient(X-r*.4,Y-r*.4,r*.1,X,Y,r);g.addColorStop(0,a);g.addColorStop(1,b);x.fillStyle=g;x.beginPath();x.arc(X,Y,r,0,TAU);x.fill()};
const wave=(Y,A,t,c)=>{x.save();x.shadowColor=c;x.shadowBlur=20;x.strokeStyle=c;x.lineWidth=7;x.beginPath();for(let i=0;i<=80;i++){const X=130+i*10.2;x.lineTo(X,Y+sin(i*.42+t*7)*A*sin(i/80*PI)*(0.5+.5*sin(i*.13+t*2)))}x.stroke();x.restore()};
const SC=[[0,(u,t)=>{gl('doc',540,700,2.8);gl('no',540,700,3*B(t,at('samych')-.1,.35),'#ff8fa3',{f:'#ff8fa3'});tx('NIE TYLKO TEKST',540,300,110)}],
[1,(u,t)=>{gl('ear',310,640,2.2*B(t,at('słucha')-.2,.35));gl('eye',750,640,1.6*B(t,at('ogląda')-.2,.35),GO);wave(1000,110,t,CY)}],
[2,(u,t)=>{con([[220,980],[330,640],[540,420],[750,640],[860,980]],E(u,.1,1.2),GO);con([[330,770],[750,770]],E(u,.8,.6),GO);tx('GPT-6.3 ASTRA',540,1120,140);tx('11 grudnia',540,1240,70,GO,{a:E(t,at('11')-.1,.3)})}],
[3,(u,t)=>{wave(560,190,t,CY);wave(860,90,t*1.7,GO);tx('ton głosu',540,300,100,CY);tx('dźwięki w tle',540,1080,100,GO,{a:E(t,at('dźwięki')-.1,.3)})}],
[4,(u,t)=>{planet(540,700,250,'#8fb7ff','#152a77');x.save();x.translate(540,700);x.rotate(-.35);x.strokeStyle=GO;x.lineWidth=9;x.beginPath();x.ellipse(0,0,420,110,0,0,TAU);x.stroke();const a=t*2.2;x.fillStyle='#fff';x.beginPath();x.arc(cos(a)*420,sin(a)*110,20,0,TAU);x.fill();x.restore();tx('BEZ PRZERWY',540,1140,140)}],
[5,(u,t)=>{x.strokeStyle='#ffffff22';x.lineWidth=36;x.beginPath();x.arc(540,700,320,0,TAU);x.stroke();x.strokeStyle=GO;x.beginPath();x.arc(540,700,320,-PI/2,-PI/2+TAU*E(u,.2,1.8));x.stroke();tx(count(t,S0(5)+.2,1.8,24)+' h',540,700,220);tx('1 zadanie',540,1140,110,GO)}],
[6,(u,t)=>{RR(140,480,800,460,34,'#0b1640cc');x.strokeStyle=CY;x.lineWidth=5;x.stroke();tx('>_ Codex',540,640,130,CY);tx('i wersja API',540,810,90)}],
[7,(u,t)=>gl('man',540,700,3)],[8,(u,t)=>{gl('key',540,560,2.2,GO);tx('PŁATNE PLANY',540,900,150,GO);tx('Plus, Pro i firmowe',540,1050,80)}],
[9,(u,t)=>{tx('NA START',540,720,200,GO)}],
[10,(u,t)=>{wave(480,120,t,CY);const L=['kto','co','na kiedy'];L.forEach((s,i)=>{const k=B(t,at('listę')-.2+i*.3,.3);gl('ok',260,760+i*170,.6*k,GO,{f:GO});tx(s,350,760+i*170,110,Wh,{al:'left',a:cl(k)})})}],
[11,(u,t)=>{gl('mag',540,640,2.8,GO);tx('SPRAWDŹ 2 PUNKTY',540,1100,120)}],
[12,(u,t)=>{gl('man',300,680,1.7);gl('man',780,680,1.7,GO);gl('chat',540,440,1.1*B(u,.3,.35));tx('?',540,425,110);tx('ZGODA NA NAGRANIE',540,1080,110)}]];
function draw(t){bgf(grad('#050817','#1a1450'));const g=x.createRadialGradient(780,500,50,780,500,900);g.addColorStop(0,'#6a3fd055');g.addColorStop(1,'#0000');bgf(g);S1.forEach(([a,b,r,p])=>{x.globalAlpha=.4+.6*abs(sin(t*1.1+p));x.fillStyle='#fff';x.beginPath();x.arc((a+t*r*7)%1080,b,r,0,TAU);x.fill()});x.globalAlpha=1;go(SC,t,'zoom');say(t,{f:'Ou',w:700,px:60,c:Wh,dim:'#8fa0d0',hi:GO});vig(.6)}
