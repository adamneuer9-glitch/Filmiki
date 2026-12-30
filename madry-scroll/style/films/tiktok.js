// styl: neon / rozjechane kolory na czerni
const CY='#25f4ee',MG='#fe2c55',WH='#fff';
async function init(){await font('An','anton',400);await font('In','inter',700)}
let gl=0;
const tx=(s,X,Y,px,o={})=>{const d=5+gl*22;x.save();x.globalCompositeOperation='lighter';const q={mw:860,...o};T(s,X-d,Y+d*.4,px,'An','#00f4ee',q);T(s,X+d,Y-d*.4,px,'An','#ff0b2b',q);x.restore();T(s,X,Y,px,'An',WH,q)};
const sm=(s,X,Y,px,c=WH,o={})=>T(s,X,Y,px,'In',c,{w:'700',mw:860,...o});
const sh=f=>{const d=6+gl*20;x.save();x.globalCompositeOperation='lighter';x.save();x.translate(-d,d*.4);f('#00f4ee');x.restore();x.save();x.translate(d,-d*.4);f('#ff0b2b');x.restore();x.restore();f(WH)};
function phone(X,Y,s,scr){x.save();x.translate(X,Y);x.scale(s,s);sh(c=>{x.strokeStyle=c;x.lineWidth=12;x.beginPath();x.roundRect(-190,-380,380,760,54);x.stroke()});x.beginPath();x.roundRect(-180,-370,360,740,46);x.fillStyle='#0c0c12';x.fill();x.clip();scr&&scr();x.restore()}
const feed=(o)=>{for(let i=-1;i<3;i++){const y=((i*380-o%380));RR(-160,y-170+100,320,350,26,['#173a44','#44162a','#23204a','#173a44'][(((i+floor(o/380))%3)+3)%3]);x.fillStyle='#ffffffcc';x.beginPath();x.moveTo(-30,y+60);x.lineTo(-30,y+150);x.lineTo(50,y+105);x.fill()}};
const W1=[.9,.7,.95,.6,.85,.75,.9,.5];
function doc(u,k,rev){RR(150,230,780,1020,16,'#f2f2f0');sm('POZEW',200,310,60,'#111',{al:'left'});sm('stan Kentucky, 2024',200,375,36,'#666',{al:'left'});for(let i=0;i<8;i++){const y=460+i*92,b=[1,2,4,5,7].includes(i);RR(200,y,680*W1[i],34,6,'#b9b9b9');if(b){const q=cl(k*9-i);if(q>0)RR(200,y-12,680*W1[i]*q,58,4,'#000')}}}
const clock=(X,Y,r,k)=>{sh(c=>{x.strokeStyle=c;x.lineWidth=16;x.beginPath();x.arc(X,Y,r,0,TAU);x.stroke();line([[X,Y],[X+sin(k*TAU)*r*.75,Y-cos(k*TAU)*r*.75]],c,16);line([[X,Y],[X,Y-r*.45]],c,16)})};
const SC=[
 [0,(u,t)=>doc(u,(t-at('zaczerniono')+.5)/.9)],
 [1,(u,t)=>{doc(u,2);x.fillStyle='#000a';x.fillRect(0,0,1080,1400);tx('ALE ŹLE',540,720,300,{sc:B(u,0,.3)})}],
 [2,(u,t)=>{RR(110,300,400,800,14,'#f2f2f0');RR(570,300,400,800,14,'#f2f2f0');const k=E(t,at('wkleić')-.1,.4);sm('kopiuj',310,240,56,CY,{a:E(t,at('skopiować'),.2)});sm('wklej',770,240,56,MG,{a:k});for(let i=0;i<7;i++){RR(150,370+i*98,320*W1[i],56,4,'#000');if(t>at('skopiować')){x.save();x.globalAlpha=.55;RR(142,362+i*98,336*W1[i]*E(t,at('skopiować'),.4),72,4,CY);x.restore()}x.save();x.globalAlpha=cl(k*7-i);RR(610,380+i*98,320*W1[i],34,6,i%3==1?MG:'#333');x.restore()}}],
 [3,(u,t)=>{RR(140,560,800,200,8,'#1c1c22');tx('???',540,660,200,{sc:1+.05*sin(t*9)});tx('CO POD SPODEM?',540,380,130,{a:E(u,0,.2)})}],
 [4,(u,t)=>{phone(540,900,.92,()=>feed(u*2600));tx(String(round(260*O(u,0,1.1))),540,350,290);sm('FILMÓW',540,1325,80,CY)}],
 [5,(u,t)=>{tx('260',540,340,220);sm('i masz',540,520,70,CY);const k=E(t,at('nawyk')-.25,.3);tx('NAWYK',540,720,300,{a:k,sc:lerp(1.6,1,k)});for(let i=0;i<26;i++){const q=cl(u*14-i*.8);RR(160+(i%13)*60,960+floor(i/13)*110,44,84*q,8,i%2?CY:MG)}sm('każdy słupek = 10 filmów',540,1220,48,'#aaa')}],
 [6,(u,t)=>{const k=E(t,at('niecałe')-.1,1.3);clock(540,600,270,k*35/60);if(t>at('niecałe')-.1)tx('< '+round(35*k)+' MINUT',540,1070,220);sm('wyliczenie śledczych',540,1260,54,'#aaa',{a:E(u,.2,.3)})}],
 [8,(u,t)=>{phone(540,740,1.15,()=>{sm('LIMIT',0,-120,80,WH,{mw:320});sm('60 min',0,20,100,CY,{mw:320});RR(-120,130,240,90,45,MG);sm('OK',0,177,50)})}],
 [9,(u,t)=>{tx('ŚREDNIO DZIENNIE',540,250,110);const a=E(t,at('stu')-.1,.5),b=E(t,at('siedmiu')-.6,.5);RR(190,1130-600*a,290,600*a,16,CY);RR(600,1130-590*b,290,590*b,16,MG);if(a>.5)tx('108,5',335,1130-665,110,{mw:300});if(b>.5)tx('107',745,1130-655,110,{mw:300});sm('bez limitu',335,1190,50);sm('z limitem',745,1190,50,WH,{a:b});sm('−1,5 minuty',540,1290,70,CY,{a:E(t,at('siedmiu')+.1,.2)})}],
 [10,(u,t)=>{sm('pracownik TikToka:',540,330,60,CY);const L=[['„NASZYM CELEM','celem'],['NIE JEST','jest'],['SKRÓCENIE','skrócenie'],['CZASU”','czasu',1]];L.forEach(([s,w,n],i)=>{const k=E(t,at(w,n||0)-.15,.15);tx(s,540,520+i*200,i==1?210:160,{a:k})})}],
 [12,(u,t)=>{sm('odpowiedź TikToka',540,330,64,CY);RR(130,470,820,420,50,'#1b1b24');x.fillStyle='#1b1b24';x.beginPath();x.moveTo(250,880);x.lineTo(250,990);x.lineTo(380,880);x.fill();tx('WYRWANE',540,600,170,{a:E(t,at('wyrwano')-.1,.2),mw:740});tx('Z KONTEKSTU',540,775,130,{a:E(t,at('kontekstu')-.1,.2),mw:740})}],
 [13,(u,t)=>{tx('POZEW',540,470,250);sm('≠',540,690,180,MG,{a:E(t,at('nie',0)-9,.1)});tx('WYROK',540,920,250,{a:E(t,at('wyrok')-.15,.2)})}],
 [14,(u,t)=>{tx('CO ZROBIĆ?',540,700,230,{sc:B(u,0,.3)})}],
 [15,(u,t)=>{phone(540,690,1.2,()=>{sm('USTAWIENIA',0,-270,46,'#aaa');sm('Limit czasu',-150,-140,42,WH,{al:'left',mw:195});const k=E(t,at('telefonie')-.2,.3);RR(60,-170,110,60,30,k>.5?CY:'#444');x.fillStyle='#fff';x.beginPath();x.arc(lerp(90,140,k),-140,24,0,TAU);x.fill();['Ekran','Dźwięk','Bateria'].forEach((s,i)=>sm(s,-150,-20+i*110,42,'#777',{al:'left'}))});sm('w telefonie: TAK',540,1210,62,CY,{a:E(t,at('telefonie'),.2)});sm('w aplikacji: słaby',540,1300,62,MG,{a:E(t,at('aplikacji'),.2)})}],
 [16,(u,t)=>{for(let i=0;i<22;i++){const k=(u*.5+rnd(i))%1;x.save();x.globalAlpha=.8*(1-k);tx('$',140+rnd(i+50)*800,1330-k*900,90+rnd(i+9)*70);x.restore()}sh(c=>{x.strokeStyle=c;x.lineWidth=18;x.beginPath();x.ellipse(540,620,330,190,0,0,TAU);x.stroke();x.fillStyle=c;x.beginPath();x.arc(540+sin(t*2)*60,620,95,0,TAU);x.fill()});sm('patrzysz dłużej = oni zarabiają',540,300,56,CY,{a:E(t,at('dłużej')-.2,.2)})}]];
function draw(t){x.fillStyle='#050507';x.fillRect(0,0,1080,1920);let s=0;for(const q of SC){const d=t-S0(q[0])+.08;if(d>=0&&d<.22)s=1-d/.22}gl=s*(.5+.5*rnd(floor(t*30)));play(SC,t);
 if(s>.2)for(let i=0;i<4;i++){const y=rnd(floor(t*30)+i*7)*1500,h=20+rnd(i+t)*60;x.drawImage(cv,0,y,1080,h,(rnd(i*3+t)-.5)*90,y,1080,h)}
 x.fillStyle='#0003';for(let y=0;y<1920;y+=6)x.fillRect(0,y,1080,2);cap(t,{f:'In',w:'700',px:54,c:'#fff',dim:'#6a6a78',Y:1475,mw:830})}
