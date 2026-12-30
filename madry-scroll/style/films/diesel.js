// styl: rysunek techniczny na niebieskim papierze
const L='#e8f4ff',A='#ffdc5e',R='#ff7b6b';
async function init(){await font('Sp','space-grotesk',700)}
const tx=(s,X,Y,px,c=L,o={})=>T(s,X,Y,px,'Sp',c,{w:'700',mw:840,...o});
const ln=(p,c=L,w=7,k=1)=>line(p,c,w,k);
const circ=(X,Y,r,c=L,w=7,k=1)=>{x.strokeStyle=c;x.lineWidth=w;x.beginPath();x.arc(X,Y,r,0,TAU*k);x.stroke()};
const CAR=[[-330,60],[-335,0],[-300,-35],[-190,-55],[-110,-140],[90,-145],[190,-55],[310,-35],[335,20],[330,60],[250,60]];
function car(X,Y,s,k=1,t=0){x.save();x.translate(X,Y);x.scale(s,s);ln(CAR,L,8,k);if(k>.6){ln([[-150,60],[150,60]],L,8);ln([[-95,-120],[-160,-55],[-5,-55],[-5,-125]],L,6);ln([[15,-125],[15,-55],[150,-55],[85,-125],[15,-125]],L,6);for(const d of[-200,200]){circ(d,62,55,L,9);circ(d,62,22);for(let i=0;i<5;i++){const a=t*6+i*TAU/5;ln([[d+cos(a)*22,62+sin(a)*22],[d+cos(a)*50,62+sin(a)*50]],L,5)}}}x.restore()}
const smoke=(X,Y,t,n,c,s=1)=>{for(let i=0;i<n;i++){const q=(t*.5+i/n)%1;x.save();x.globalAlpha=(1-q)*.9;circ(X-q*230*s-rnd(i)*20,Y-q*170*s+sin(i*3)*50*q,(18+q*62)*s,c,6);x.restore()}};
const dim=(X,Y,w,s)=>{ln([[X,Y],[X+w,Y]],A,4);ln([[X,Y-18],[X,Y+18]],A,4);ln([[X+w,Y-18],[X+w,Y+18]],A,4);tx(s,X+w/2,Y+48,46,A,{mw:w})};
const road=(Y,t)=>{ln([[80,Y],[1000,Y]],L,6);for(let i=0;i<8;i++){const X=1000-((t*420+i*130)%920);ln([[X,Y+34],[max(80,X-65),Y+34]],L,6)}};
const lab=(Y)=>{for(const d of[-1,1]){circ(540+d*200*1.05-36,Y,30,A);circ(540+d*200*1.05+36,Y,30,A)}ln([[80,Y+44],[1000,Y+44]],L,6)};
const gau=(X,Y,r,v,c)=>{x.strokeStyle=L;x.lineWidth=16;x.beginPath();x.arc(X,Y,r,PI,TAU);x.stroke();const a=PI+PI*v;ln([[X,Y],[X+cos(a)*r*.85,Y+sin(a)*r*.85]],c,14);circ(X,Y,14,c,14)};
const SC=[
 [0,(u,t)=>{car(540,720,1.2,E(u,0,1.6),0);dim(150,940,780,'wie, że trwa test');x.fillStyle=A;if(floor(t*4)%2)x.fillRect(470,470,140,14);tx('TEST?',540,360,170,A,{a:E(t,at('badany')-.2,.2)})}],
 [1,(u,t)=>{car(560,740,1.15,1,t);lab(890);tx('CZYSTY',540,370,190,'#7dffb0',{a:E(t,at('czysty')-.2,.2)})}],
 [2,(u,t)=>{x.strokeStyle=L;x.lineWidth=9;x.strokeRect(290,470,500,430);for(let i=0;i<8;i++){ln([[330+i*60,470],[330+i*60,410]],L,7);ln([[330+i*60,900],[330+i*60,960]],L,7)}tx('if (test) {',540,590,70,A,{mw:440});tx('czysto()',540,685,70,'#7dffb0',{mw:440,a:E(u,.8,.3)});tx('} else ...',540,780,70,R,{mw:440,a:E(u,1.5,.3)});tx('UKRYTY PROGRAM',540,300,120);tx('schemat, nie prawdziwy kod',540,1080,52)}],
 [3,(u,t)=>{tx('NA TEŚCIE',540,310,140);car(560,720,1.1,1,t);lab(860);smoke(190,770,t,3,'#7dffb0',.5);tx('oczyszczanie: 100%',540,1110,90,'#7dffb0')}],
 [4,(u,t)=>{tx('NA DRODZE',540,310,140);car(620,740,1.05,1,t);road(870,t);smoke(270,790,t,12,R,1.1);tx('oczyszczanie: mniej',540,1110,90,R)}],
 [5,(u,t)=>{ln([[150,1080],[930,1080]],L,7);x.fillStyle='#7dffb0';x.fillRect(270,1063,170,17);tx('norma',355,1140,70);const k=E(t,at('czterdzieści')-.2,.9);x.fillStyle=R;x.fillRect(640,1080-680*k,170,680*k);tx('droga',725,1140,70);tx('do 40×',330,620,170,R,{mw:420,a:k})}],
 [6,(u,t)=>{circ(500,650,210,L,16);ln([[650,800],[840,990]],L,34);tx('KTO?',500,650,150,A)}],
 [7,(u,t)=>{ln([[200,560],[540,380],[880,560],[200,560]],L,10,E(u,0,.6));for(let i=0;i<5;i++)x.strokeRect(245+i*130,590,60,300);ln([[180,920],[900,920]],L,12);tx('Uniwersytet',540,1050,100);tx('Wirginia Zachodnia, USA',540,1160,74,A)}],
 [8,(u,t)=>{car(560,740,1.15,1,t);x.fillStyle='#0d3f86';x.fillRect(235,570,150,110);x.strokeStyle=A;x.lineWidth=8;x.strokeRect(235,570,150,110);tx('NOx',310,625,56,A);ln([[235,640],[170,700],[190,790]],A,8);road(890,t);tx('POMIAR W TRASIE',540,340,120)}],
 [9,(u,t)=>{gau(310,700,190,.2,'#7dffb0');gau(770,700,190,.2+.72*E(t,at('drodze')-.1,.7)+.02*sin(t*20),R);tx('laboratorium',310,820,64,L,{mw:400});tx('droga',770,820,64);tx('OK',310,950,130,'#7dffb0');tx('ŹLE',770,950,130,R,{a:E(t,at('nie')-.1,.2)})}],
 [10,(u,t)=>{tx('2015',540,700,360,A,{sc:B(u,.2,.4)});for(let i=0;i<14;i++){const a=i/14*TAU,r=lerp(330,460,O(t,at('wybuchła')-.1,.5));if(t>at('wybuchła')-.1)ln([[540+cos(a)*330,700+sin(a)*330],[540+cos(a)*r,700+sin(a)*r]],R,12)}}],
 [11,(u,t)=>{const n=floor(33*E(u,.2,2));for(let i=0;i<n;i++){x.save();x.translate(190+(i%6)*140,400+floor(i/6)*105);x.scale(.17,.17);x.fillStyle=L;x.beginPath();CAR.forEach((q,j)=>x[j?'lineTo':'moveTo'](...q));x.fill();for(const d of[-200,200]){x.beginPath();x.arc(d,70,60,0,TAU);x.fill()}x.restore()};tx('11 MLN AUT',540,1110,170,A,{a:E(t,at('jedenastu')-.1,.2)})}],
 [12,(u,t)=>tx('WNIOSEK',540,700,210,A)],
 [13,(u,t)=>{gau(540,720,270,.2+.03*sin(t*9),'#7dffb0');tx('wynik „super”',540,880,100);tx('MOŻE KŁAMAĆ',540,1070,140,R,{a:E(t,at('kłamać')-.3,.2)})}],
 [14,(u,t)=>{circ(540,660,250,L,16);ln([[540,660],[540,480]],L,16);ln([[540,660],[540+cos(t*2)*150,660+sin(t*2)*150]],A,14);tx('SPRAWDZAJ',540,1040,150);tx('bez zapowiedzi',540,1170,100,A,{a:E(t,at('nikt')-.1,.2)})}]];
function draw(t){x.fillStyle='#0d3f86';x.fillRect(0,0,1080,1920);x.strokeStyle='#ffffff14';x.lineWidth=2;for(let i=0;i<=27;i++){x.beginPath();x.moveTo(i*40,0);x.lineTo(i*40,1920);x.stroke()}for(let i=0;i<=48;i++){x.beginPath();x.moveTo(0,i*40);x.lineTo(1080,i*40);x.stroke()}x.strokeStyle='#ffffff66';x.lineWidth=5;x.strokeRect(45,175,990,1590);play(SC,t);cap(t,{f:'Sp',w:'700',px:58,c:L,dim:'#7f9fcb',box:'#0d3f86',Y:1490,mw:830,lh:1.25})}
