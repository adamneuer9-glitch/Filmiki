// styl: noir, latarka w ciemności
const PA='#f2efe6',RE='#e8202a';
async function init(){await font('Ar','archivo-black',400);await font('Co','courier-prime',700)}
const tx=(s,X,Y,p,c=PA,o={})=>T(s,X,Y,p,'Ar',c,{mw:830,...o}),ty=(s,X,Y,p,c=PA,o={})=>T(s,X,Y,p,'Co',c,{w:700,mw:800,...o});
const beam=(X,Y,r,fn)=>{x.save();x.beginPath();x.arc(X,Y,r,0,TAU);x.clip();const g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,'#fffdf2');g.addColorStop(.75,'#d8d3c4');g.addColorStop(1,'#6a675f');x.fillStyle=g;x.fillRect(X-r,Y-r,2*r,2*r);fn();x.restore()};
const page=(k=0,Y=720)=>{RR(170,Y-400,740,800,10,PA);for(let i=0;i<9;i++){x.fillStyle='#1114';x.fillRect(220,Y-340+i*50,i%4===3?380:620,16)}ty('wyślij mi hasła',540,Y+230,84,`rgba(232,32,42,${k})`,{mw:640})};
const SC=[[0,(u,t)=>{const X=540+sin(t*1.6)*210,Y=700+cos(t*1.1)*200;beam(X,Y,230,()=>{ty('ukryty tekst',540,700,120,'#111')})}],[1,(u,t)=>{ic('bot',540,700,3,{f:PA,h:RE})}],
[2,(u,t)=>{page(0);ty('biały na białym',540,1210,96,PA)}],[3,(u,t)=>{page(E(u,.1,.5))}],[4,(u,t)=>{ic('man',300,820,1.9,{f:PA});ic('chat',690,520,2,{f:PA});ty('streść',690,480,96,'#111');ty('tę stronę',690,560,72,'#111')}],
[5,(u,t)=>{ic('doc',250,680,1.6,{f:PA,h:'#111'});ic('bot',820,680,1.6,{f:PA,h:RE});line([[380,680],[380+280*E(u,.2,.8),680]],RE,20);tx('POLECENIE?',540,1070,170,RE,{a:E(t,at('polecenie')-.2,.2)})}],
[6,(u,t)=>{RR(130,380,820,620,24,PA);RR(130,380,820,90,[24,24,0,0],'#444');for(let i=0;i<3;i++){x.fillStyle=[RE,'#aaa','#ddd'][i];x.beginPath();x.arc(185+i*52,425,16,0,TAU);x.fill()}tx('Comet',540,680,190,'#111');ty('pokaz badaczy, 2025',540,860,64,'#555');}],
[7,(u,t)=>{tx('1',540,640,620,RE,{sc:B(u,.1,.4)});tx('NA LIŚCIE ZAGROŻEŃ',540,1130,100)}],[8,(u,t)=>{ic('lock',540,620,2.7,{f:PA,h:'#111'});line([[430,520],[520,640],[480,720],[600,860]],'#111',14,E(u,.2,.6));tx('NIE MA 100%',540,1110,150)}],
[9,(u,t)=>tx('CO ROBIĆ?',540,700,180)],[10,(u,t)=>{ic('bank',300,640,1.7,{f:PA});ic('bot',800,640,1.6,{f:PA,h:RE});x.fillStyle=RE;x.fillRect(536,350,28,620*E(t,at('banku')-.2,.4));tx('ROZDZIEL',540,1110,170)}],
[11,(u,t)=>{RR(150,430,780,520,30,PA);ty('Zezwolić na',540,560,88,'#111');ty('dostęp do poczty?',540,660,80,'#111',{mw:680});RR(210,770,300,120,16,'#bbb');RR(570,770,300,120,16,'#111');ty('nie',360,832,80,'#111');ty('tak',720,832,80,PA)}],[12,(u,t)=>{ic('eye',540,680,3,{f:PA,h:RE})}],
[13,(u,t)=>{RR(240,500,600,340,40,RE);tx('NIE',540,680,270,PA,{sc:1-.1*sin(PI*cl((u-.2)/.3))})}]];
function draw(t){bgf('#0c0c0e');x.save();x.globalAlpha=.16;for(let i=0;i<14;i++){x.fillStyle=PA;x.save();x.translate(540,0);x.rotate(.35);x.fillRect(-900,i*150-200+sin(t*.4)*30,1900,46);x.restore()}x.restore();const g=x.createRadialGradient(540,700,100,540,700,900);g.addColorStop(0,'#0000');g.addColorStop(1,'#000d');bgf(g);go(SC,t,'zoom');say(t,{f:'Co',w:700,px:58,c:PA,dim:'#6f6d68',hi:'#fff',hb:RE});grain(.3)}
