// styl: talia kart na zielonym stole
const C1='#ff5a5f',C2='#2b8cff',C3='#ffb400',INK='#17212b',CC=[C1,C2,C3];
async function init(){await font('Ba','baloo-2',800)}
const tx=(s,X,Y,px,c='#fff',o={})=>T(s,X,Y,px,'Ba',c,{w:'800',mw:850,...o});
function card(X,Y,s,k,r=0,l){if(s<=0)return;x.save();x.translate(X,Y);x.rotate(r);x.scale(s,s);x.shadowColor='#0006';x.shadowBlur=24;x.shadowOffsetY=10;RR(-95,-135,190,270,24,'#fff');x.shadowColor='transparent';RR(-80,-120,160,240,16,CC[k]);x.fillStyle='#fff';if(l)tx(l,0,8,100);else if(k===0){x.beginPath();x.moveTo(0,-55);x.lineTo(60,50);x.lineTo(-60,50);x.fill()}else if(k===1){x.beginPath();x.arc(0,0,56,0,TAU);x.fill()}else x.fillRect(-50,-50,100,100);x.restore()}
const row=(seq,Y,u,s=.62)=>seq.forEach((k,i)=>card(165+i*94,Y+(i%2)*8,s*B(u,i*.07,.25),k,(rnd(i+Y)-.5)*.1));
const BL=[0,0,0,1,1,1,2,2,2],MX=[0,2,1,2,0,1,0,1,2];
const bar=(X,p,c,l,k)=>{const h=620*p*k;RR(X-130,1080-h,260,h,24,c);tx(round(p*100*k)+'%',X,1020-h,130);tx(l,X,1150,84)};
const SC=[
 [0,(u,t)=>{[0,1,2].forEach(k=>{for(let i=0;i<4;i++)card(270+k*270,720-i*14,1.15*B(u,k*.5,.3),k,(i-1.5)*.03)});tx('DZIAŁ PO DZIALE?',540,330,120)}],
 [1,(u,t)=>{tx('WYGODNE',540,520,180);tx('ALE SŁABE',540,780,200,C3,{sc:B(t,at('słabe')-.15,.3)})}],
 [2,(u,t)=>{RR(170,380,740,620,30,'#23303b');x.strokeStyle='#c98b4a';x.lineWidth=26;x.stroke();tx('2 × 7 = ?',540,560,130);tx('x + 5 = 12',540,740,120);tx('badanie w szkołach',540,1150,92,C3)}],
 [3,(u,t)=>{tx('BLOKI',540,370,190);row(BL,720,u);tx('ten sam rodzaj pod rząd',540,1030,86)}],
 [4,(u,t)=>{tx('MIESZANKA',540,370,170,C3);row(MX,720,u);tx('za każdym razem inny',540,1030,86)}],
 [5,(u,t)=>{x.save();x.translate(540,690);x.rotate(-.05);RR(-270,-340,540,680,20,'#fff');tx('TEST',0,-200,170,INK);for(let i=0;i<4;i++){RR(-200,-60+i*85,60,60,10,'#d9e0e6');RR(-110,-45+i*85,300,26,10,'#d9e0e6')}x.restore();tx('po miesiącu',540,1190,110,C3)}],
 [6,(u,t)=>{tx('WYNIK PO MIESIĄCU',540,270,100);bar(320,.38,C1,'bloki',E(t,S0(7)-.1,.7));bar(760,.61,'#20c27a','mieszanka',E(t,S0(9)-.1,.8))}],
 [10,(u,t)=>{tx('DLACZEGO?',540,680,190)}],
 [11,(u,t)=>{const p=t<at('nie')-.1;tx(p?'WYBIERAM SPOSÓB':'NIE TYLKO POWTARZAM',540,330,110,p?C3:'#fff');[0,1,2].forEach(k=>card(270+k*270,760+(p&&floor(t*3)%3===k?-50:0),1.2,k,0,'?'))}],
 [12,(u,t)=>{tx('CZUJESZ: TRUDNIEJ',540,360,110);x.save();x.translate(540,760);RR(-330,-40,660,80,40,'#0004');RR(-330,-40,660*lerp(.3,.85,E(u,.3,1.2)),80,40,C1);x.restore();if(t>S0(13)-.1)tx('to normalne',540,1050,150,C3,{sc:B(t,S0(13)-.1,.3)})}],
 [14,(u,t)=>{tx('DZIŚ',540,690,360,C3,{sc:B(u,0,.3)})}],
 [15,(u,t)=>{tx('3 TEMATY NA ZMIANĘ',540,320,110);for(let i=0;i<9;i++)card(270+(i%3)*270,540+floor(i/3)*280,.92*B(u,i*.16,.25),[0,1,2,1,2,0,2,0,1][i])}]];
function draw(t){const g=x.createRadialGradient(540,800,100,540,900,1300);g.addColorStop(0,'#1f8a5b');g.addColorStop(1,'#0b3f2a');x.fillStyle=g;x.fillRect(0,0,1080,1920);x.strokeStyle='#ffffff22';x.lineWidth=8;RR(50,170,980,1580,60);x.stroke();play(SC,t);cap(t,{f:'Ba',w:'800',px:62,c:'#fff',dim:'#ffffff66',Y:1490,mw:830,lh:1.15})}
