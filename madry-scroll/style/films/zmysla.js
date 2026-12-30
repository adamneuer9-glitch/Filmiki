// styl: kartkówka, czerwony długopis
const BU='#1d3fa8',RE='#d8232a',GY='#46505e';
async function init(){await font('Ca','caveat-brush',400);await font('Pa','patrick-hand',400)}
const tx=(s,X,Y,p,c=BU,o={})=>T(s,X,Y,p,'Ca',c,{mw:800,...o}),pr=(s,X,Y,p,c=GY,o={})=>T(s,X,Y,p,'Pa',c,{mw:800,...o});
const wob=(p,c,w,k)=>line(p.map(([a,b],i)=>[a+(rnd(i+a)-.5)*8,b+(rnd(i+b)-.5)*8]),c,w,k);
const circ=(X,Y,a,b,k,c=RE)=>{const p=[];for(let i=0;i<=44;i++){const q=i/40*TAU-1;p.push([X+cos(q)*(a+i*.6),Y+sin(q)*(b+i*.4)])}line(p,c,11,k)};
const q=(n,s,Y,ans,k=1)=>{pr(n+'. '+s,170,Y,74,GY,{al:'left',mw:760});x.strokeStyle='#9aa7b8';x.lineWidth=4;x.setLineDash([4,12]);x.beginPath();x.moveTo(180,Y+130);x.lineTo(900,Y+130);x.stroke();x.setLineDash([]);if(ans)tx(ans,200,Y+88,100,BU,{al:'left',a:k,mw:700})};
const SC=[[0,(u,t)=>{ic('bot',540,560,2.3,{f:'#fff',k:BU,h:BU,w:7});tx('„nie wiem”',540,970,170,BU);wob([[290,975],[800,955]],RE,16,E(t,at('nie')-.1,.4))}],[1,(u,t)=>{tx('OCENA',540,560,220);circ(540,860,170,140,E(u,.1,.6));tx('5',540,865,220,RE)}],
[2,(u,t)=>{pr('KARTKÓWKA',540,330,130);q(1,'Stolica Francji?',500,'Paryż');q(2,'Rok urodzin?',750);q(3,'Który to dzień?',1000)}],
[3,(u,t)=>{q(1,'Rok urodzin?',500);circ(540,900,150,140,E(u,.2,.5));tx('0',540,905,230,RE,{a:E(u,.4,.2)})}],[4,(u,t)=>{q(1,'Rok urodzin?',500,'1987 ???');circ(540,900,150,140,E(u,.2,.5));tx('1',540,905,230,RE,{a:E(u,.4,.2)})}],
[5,(u,t)=>tx('?',540,700,700)],[6,(u,t)=>{tx('STRZELASZ',540,700,220,RE,{rot:-.06})}],[7,(u,t)=>{ic('bot',540,540,2.1,{f:'#fff',k:BU,h:BU,w:7});q(1,'Nie znam odpowiedzi...',860,'strzelam!',E(t,at('samego')-.2,.3))}],
[8,(u,t)=>{for(let i=0;i<365;i++){x.fillStyle=i===217?RE:'#1d3fa855';const X=150+(i%25)*32,Y=420+floor(i/25)*42;x.fillRect(X,Y,22,28)}circ(150+17*32+11,420+8*42+14,46,40,E(t,at('raz')-.1,.4));tx('1 na 365',540,1170,180,RE)}],
[9,(u,t)=>{ic('chat',540,600,3,{f:'#fff',k:BU,w:4});tx('„Na pewno',540,530,130);tx('3 marca!”',540,660,130);ic('star',850,340,.7,{f:'#ffc21a'})}],
[10,(u,t)=>{tx('pewny ton',540,520,190);tx('≠',540,740,220,RE);tx('prawda',540,960,210)}],
[11,(u,t)=>{q('+','Dopisz do pytania:',430);tx('„Możesz odpowiedzieć:',540,720,96);tx('nie wiem.”',540,870,170,RE)}],[12,(u,t)=>{tx('ŹRÓDŁO?',540,560,220);wob([[250,690],[830,680]],RE,14,E(u,.2,.4));ic('doc',540,960,1.6,{f:'#fff',k:BU,h:BU,w:6})}],
[13,(u,t)=>{ic('doc',500,640,3,{f:'#fff',k:BU,h:'#9ab0e8',w:5});ic('mag',660,740,1.8,{f:RE,h:'#fff9',rot:sin(t*2)*.1});tx('OTWÓRZ',540,1120,190,RE)}]];
function draw(t){bgf('#fdfdf8');x.strokeStyle='#bcd3ea';x.lineWidth=2;for(let i=0;i<28;i++){x.beginPath();x.moveTo(i*40,0);x.lineTo(i*40,1920);x.stroke()}for(let j=0;j<48;j++){x.beginPath();x.moveTo(0,j*40);x.lineTo(1080,j*40);x.stroke()}x.strokeStyle='#e88';x.lineWidth=4;x.beginPath();x.moveTo(96,0);x.lineTo(96,1920);x.stroke();go(SC,t,'side');say(t,{f:'Pa',px:70,c:'#1c2430',dim:'#a8b2bf',hi:'#fff',hb:RE,box:'#fdfdf8ee',lh:1.2});vig(.14)}
