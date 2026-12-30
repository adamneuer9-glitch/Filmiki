// styl: czat w telefonie
const BL='#0a84ff',GR='#e6e7ec',K='#101216',GN='#22b35e',R='#ff453a';
async function init(){await font('In','inter',700);await font('In','inter',400)}
const tx=(s,X,Y,px,c=K,o={})=>T(s,X,Y,px,'In',c,{w:'700',mw:820,...o});
function bub(s,Y,me,k,px=66,c){if(k<=0)return;x.save();F(px,'In','700');const L=wrap(s,620);const w=max(...L.map(l=>x.measureText(l).width))+90,h=L.length*px*1.22+64;const X=me?980-w:100;x.translate(me?980:100,Y+h);x.scale(k,k);x.translate(-(me?980:100),-(Y+h));RR(X,Y,w,h,[48,48,me?10:48,me?48:10],c||(me?BL:GR));L.forEach((l,i)=>T(l,X+45,Y+32+px*.62+i*px*1.22,px,'In',me||c?'#fff':K,{al:'left',w:'700'}));x.restore();return h}
const typing=(Y,t)=>{RR(100,Y,190,110,50,GR);for(let i=0;i<3;i++){x.fillStyle='#8b8e98';x.beginPath();x.arc(148+i*48,Y+55-max(0,sin(t*7-i))*14,14,0,TAU);x.fill()}};
const big=(a,b,c,k=1)=>{RR(100,430,880,620,60,c);tx(a,540,650,230,'#fff',{sc:k,mw:780});tx(b,540,880,84,'#fff',{mw:780})};
const bot=(X,Y,s)=>{RR(X-90*s,Y-75*s,180*s,150*s,40*s,BL);x.fillStyle='#fff';for(const d of[-1,1]){x.beginPath();x.arc(X+d*38*s,Y,18*s,0,TAU);x.fill()}line([[X,Y-75*s],[X,Y-115*s]],BL,12*s);x.beginPath();x.fillStyle=BL;x.arc(X,Y-122*s,16*s,0,TAU);x.fill()},hum=(X,Y,s,c=GN)=>{x.fillStyle=c;x.beginPath();x.arc(X,Y-55*s,52*s,0,TAU);x.fill();x.beginPath();x.arc(X,Y+90*s,92*s,PI,TAU);x.fill()};
const SC=[
 [0,(u,t)=>{bub('Nasza AI robi robotę 700 osób!',360,0,B(u,.1,.3));const n=floor(70*E(u,1,1.8));for(let i=0;i<n;i++)hum(150+(i%14)*60,790+floor(i/14)*100,.3)}],
 [1,(u,t)=>{bub('Nasza AI robi robotę 700 osób!',360,0,1);tx('rok później',540,690,52,'#8b8e98');bub('Szukamy ludzi do pracy',760,0,B(t,at('szukała')-.2,.3),76,R)}],
 [2,(u,t)=>big('Klarna','płatności, Szwecja',K,B(u,0,.35))],
 [3,(u,t)=>{for(let i=0;i<12;i++){const y=1250-((t*330+i*150)%1250);if(y>260&&y<1230)bub(i%2?'już pomagam':'gdzie jest mój zwrot?',y,i%2,1,40)}big((2.3*E(u,.4,1.4)).toFixed(1).replace('.',',')+' mln','rozmów w miesiąc',K)}],
 [4,(u,t)=>{x.lineWidth=120;x.strokeStyle=GR;x.beginPath();x.arc(540,720,290,0,TAU);x.stroke();x.strokeStyle=BL;x.beginPath();x.arc(540,720,290,-PI/2,-PI/2+TAU*.667*E(u,.1,1));x.stroke();tx('2/3',540,700,190);tx('czatów',540,820,70)}],
 [5,(u,t)=>{bub('Sukces?',560,1,B(u,0,.3),130);if(u>.6)typing(880,t)}],
 [6,(u,t)=>{bub('Za bardzo patrzyliśmy na koszty',420,0,B(u,.5,.3),84);tx('sens słów szefa, maj 2025',540,900,52,'#8b8e98')}],
 [7,(u,t)=>{if(t<S0(8)-.05)typing(640,t);else{big('JAKOŚĆ ↓'.slice(0,6),'spadła',R,B(t,S0(8)-.05,.3))}}],
 [9,(u,t)=>{bub('Chcę rozmawiać z człowiekiem',400,1,B(u,.1,.3),76);const k=B(t,at('człowiekiem')-.6,.35);if(k>0){hum(230,900,1.2*k);bub('Hej, tu Ola. Pomogę!',800,0,0);RR(380,820,580*cl(k),170,50,GN);tx('Już pomagam!',670,905,72,'#fff',{a:cl(k),mw:520})}}],
 [10,(u,t)=>{const z=t>S0(11)-.05;bot(z?320:540,680,1.7);if(z)hum(760,680,1.7*B(t,S0(11)-.05,.3));tx(z?'NOWY PODZIAŁ':'AI ZOSTAJE',540,1020,120)}],
 [12,(u,t)=>{big('ZASADA','zrób zrzut ekranu',K,B(u,0,.3))}],
 [13,(u,t)=>{RR(80,320,920,390,50,'#e5f1ff');bot(230,530,1);tx('AI',430,440,100,BL,{al:'left'});tx('proste, powtarzalne',430,580,66,K,{al:'left',mw:530});const k=E(t,S0(14)-.05,.3);if(k>0){x.save();x.globalAlpha=k;RR(80,770,920,390,50,'#e2f7ea');hum(230,960,1);tx('CZŁOWIEK',430,890,100,GN,{al:'left',mw:530});tx('trudne, nerwowe',430,1030,66,K,{al:'left',mw:530});x.restore()}}],
 [15,(u,t)=>{tx('MIERZ:',540,350,130);[['koszt',S0(15)+.3],['jakość',at('też')],['czy klient wraca',at('wraca')-.4]].forEach(([s,z],i)=>{const k=B(t,z,.25);if(k>0){x.fillStyle=GN;x.beginPath();x.arc(200,580+i*200,56*k,0,TAU);x.fill();line([[174,580+i*200],[194,602+i*200],[230,558+i*200]],'#fff',14,cl(k));tx(s,300,582+i*200,96,K,{al:'left',mw:660})}})}]];
function draw(t){x.fillStyle='#fff';x.fillRect(0,0,1080,1920);play(SC,t);x.fillStyle='#f5f6f8';x.fillRect(0,0,1080,230);x.fillStyle='#dcdde3';x.fillRect(0,228,1080,3);hum(120,160,.45,'#8b8e98');tx('Obsługa klienta',200,150,54,K,{al:'left'});x.fillStyle='#f5f6f8';x.fillRect(0,1290,1080,630);x.fillStyle='#dcdde3';x.fillRect(0,1290,1080,3);cap(t,{f:'In',w:'700',px:56,c:K,dim:'#b7bac4',Y:1470,mw:840,lh:1.25})}
