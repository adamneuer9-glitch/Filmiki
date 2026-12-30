/* kit: przejścia, napisy karaoke, ikony, faktura */
let GRA0;function grain(a=.07){if(!GRA0){GRA0=document.createElement('canvas');GRA0.width=GRA0.height=256;const g=GRA0.getContext('2d'),d=g.createImageData(256,256);for(let i=0;i<65536;i++){const v=rnd(i)*255;d.data.set([v,v,v,255],i*4)}g.putImageData(d,0,0)}x.save();x.globalAlpha=a;x.globalCompositeOperation='overlay';for(let i=0;i<5;i++)for(let j=0;j<8;j++)x.drawImage(GRA0,i*256,j*256);x.restore()}
const vig=(a=.5,c='0,0,0')=>{const g=x.createRadialGradient(540,900,500,540,960,1250);g.addColorStop(0,`rgba(${c},0)`);g.addColorStop(1,`rgba(${c},${a})`);x.fillStyle=g;x.fillRect(0,0,1080,1920)};
const grad=(a,b,Y0=0,Y1=1920)=>{const g=x.createLinearGradient(0,Y0,0,Y1);g.addColorStop(0,a);g.addColorStop(1,b);return g};
const bgf=c=>{x.fillStyle=c;x.fillRect(0,0,1080,1920)};
function go(sc,t,tr='zoom'){let k=0;for(let i=0;i<sc.length;i++)if(t>=S0(sc[i][0])-.08)k=i;const a=sc[k][0]?S0(sc[k][0])-.08:0,b=k+1<sc.length?S0(sc[k+1][0])-.08:total,u=t-a,e=k?O(u,0,.38):1,q=k+1<sc.length?E(t,b-.13,.13):0,push=1+.035*cl(u/(b-a));
 x.save();x.translate(540,740);x.scale(push,push);x.globalAlpha=cl(k?u/.12:1)*(1-q);
 if(tr==='zoom'){const z=lerp(1.18,1,e)-q*.08;x.scale(z,z)}else if(tr==='up')x.translate(0,(1-e)*260-q*90);else if(tr==='side')x.translate((1-e)*420-q*160,0);else if(tr==='drop')x.translate(0,-(1-(k?B(u,0,.5):1))*300+q*80);else if(tr==='flip')x.scale(1,max(.02,e));else if(tr==='turn')x.rotate((1-e)*.09-q*.04);else if(tr==='shake'&&u<.25&&k)x.translate(sin(u*140)*22*(1-u*4),cos(u*120)*16*(1-u*4));
 x.translate(-540,-740);sc[k][1](u,t);x.restore();return u}
/** napisy: aktywne słowo wyróżnione kolorem hi (i tłem hb) */
function say(t,{Y=1480,px=60,f,c='#fff',dim='#ffffff77',hi,hb,w='',mw=840,lh=1.28,box,st,sw=12}){const s=cur(t);if(!s)return;let act=0;s.forEach((z,i)=>{if(t>=z.a-.05)act=i});F(px,f,w);const q=wrap(s.map(z=>z.w).join(' '),mw);let i=0;q.forEach((l,j)=>{F(px,f,w);const W=x.measureText(l).width,y=Y+(j-(q.length-1)/2)*px*lh;if(box)RR(540-W/2-28,y-px*.66,W+56,px*1.3,14,box);let X=540-W/2;for(const z of l.split(' ')){F(px,f,w);const zw=x.measureText(z).width,on=i<=act,A=i===act&&t<s[s.length-1].b+.1;if(A&&hb)RR(X-10,y-px*.6,zw+20,px*1.18,12,hb);T(z,X+zw/2,y,px,f,A&&hi?hi:on?c:dim,{w,st:on||A?st:undefined,sw,sc:A?1+.07*(1-E(t,s[i].a,.2)):1});F(px,f,w);X+=x.measureText(z+' ').width;i++}})}
/** ikony wektorowe: f wypełnienie, k kontur, w grubość, h kolor dodatkowy */
function ic(n,X,Y,s,{f='#fff',k,w=8,h='#000',a=1,rot=0}={}){if(s<=0||a<=0)return;x.save();x.globalAlpha*=a;x.translate(X,Y);x.rotate(rot);x.scale(s,s);x.lineJoin=x.lineCap='round';
 const P=(d,c=f,q=k)=>{const p=new Path2D(d);if(c){x.fillStyle=c;x.fill(p)}if(q){x.strokeStyle=q;x.lineWidth=w;x.stroke(p)}},C=(a,b,r,c=f,q=k)=>P(`M${a-r} ${b}a${r} ${r} 0 1 0 ${2*r} 0a${r} ${r} 0 1 0 ${-2*r} 0z`,c,q),R=(a,b,W,H,r=0,c=f,q=k)=>{x.beginPath();x.roundRect(a,b,W,H,r);if(c){x.fillStyle=c;x.fill()}if(q){x.strokeStyle=q;x.lineWidth=w;x.stroke()}},L=(d,c=h,W=w)=>{x.strokeStyle=c;x.lineWidth=W;x.stroke(new Path2D(d))};
 ({man(){P('M-85 110C-85 10 -50 -15 0 -15S85 10 85 110z');C(0,-65,46)},
 bot(){L('M0 -80V-115',k||f,10);C(0,-122,13);R(-85,-80,170,140,36);C(-35,-12,17,h,null);C(35,-12,17,h,null);L('M-30 32H30',h,9);R(-60,72,120,55,18)},
 phone(){R(-70,-130,140,260,26);R(-55,-105,110,195,8,h,null);C(0,110,10,h,null)},
 doc(){P('M-80 -110H35L80 -65V110H-80z');for(let i=0;i<5;i++)L(`M-52 ${-50+i*32}H${i===4?10:52}`,h,9)},
 lock(){L('M-42 -20V-62a42 42 0 0 1 84 0V-20',k||f,18);R(-72,-22,144,122,20);C(0,30,15,h,null);L('M0 36V66',h,10)},
 eye(){P('M-120 0Q0 -110 120 0Q0 110 -120 0z');C(0,0,42,h,null);C(13,-13,12,f,null)},
 ear(){P('M-50 -10C-55 -100 70 -110 65 -15C62 40 15 45 12 85C8 120 -45 115 -42 75');L('M-20 -10C-20 -60 38 -60 32 -12C28 15 0 12 -2 35',h,12)},
 mag(){L('M45 45L105 105',k||f,26);C(0,0,68,h,null);x.strokeStyle=k||f;x.lineWidth=18;x.beginPath();x.arc(0,0,68,0,TAU);x.stroke()},
 server(){for(let i=0;i<3;i++){R(-95,-95+i*66,190,54,12);C(-65,-68+i*66,9,h,null);L(`M0 ${-68+i*66}H65`,h,8)}},
 clock(){C(0,0,95);L('M0 -58V0L42 24',h,12)},
 pill(){x.rotate(-.6);R(-110,-42,220,84,42);P('M0 -42H68a42 42 0 0 1 0 84H0z',h)},
 drop(){P('M0 -115C55 -40 78 0 78 38a78 78 0 0 1 -156 0C-78 0 -55 -40 0 -115z')},
 ring(){x.strokeStyle=f;x.lineWidth=20;x.beginPath();x.arc(0,25,62,0,TAU);x.stroke();P('M-28 -62L0 -28L28 -62L15 -85H-15z',h,null)},
 bell(){P('M-80 55C-55 25 -60 -20 -52 -45C-40 -95 40 -95 52 -45C60 -20 55 25 80 55z');C(0,78,17)},
 chat(){P('M-110 -80H110V50H-20L-70 100V50H-110z')},
 hammer(){R(-16,-20,32,150,10,h);P('M-90 -95H60L95 -60V-15H-90z')},
 fly(){P('M-10 -5C-70 -80 -100 -20 -12 10zM10 -5C70 -80 100 -20 12 10z');P('M0 -30C18 -10 16 40 0 55C-16 40 -18 -10 0 -30z',h);L('M-8 20L-40 55M8 20L40 55M-8 5L-45 25M8 5L45 25',h,5)},
 cake(){R(-100,0,200,90,14);P('M-100 25Q-75 60 -50 25T0 25T50 25T100 25V0H-100z',h,null);for(const d of[-55,0,55]){L(`M${d} 0V-42`,k||h,12);P(`M${d} -78q16 20 0 32q-16 -12 0 -32z`,'#ffb020',null)}},
 brain(){P('M0 -80C-35 -110 -80 -80 -75 -45C-115 -30 -110 25 -80 38C-75 80 -25 90 0 65C25 90 75 80 80 38C110 25 115 -30 75 -45C80 -80 35 -110 0 -80z');L('M0 -78V62M-40 -40Q-15 -25 -35 0M40 -40Q15 -25 35 0M-60 25Q-35 10 -25 35M60 25Q35 10 25 35',h,8)},
 crutch(){L('M-32 -120H32M-22 -120L-10 20V125M22 -120L10 20M-20 -35H20',f,16)},
 watch(){R(-38,-140,76,280,14,h);C(0,0,78);for(let i=0;i<12;i++){const a=i*TAU/12;L(`M${sin(a)*62} ${cos(a)*62}L${sin(a)*52} ${cos(a)*52}`,h,7)}L('M0 -42V0L30 14',h,9)},
 brush(){L('M0 -140V40',f,18);P('M-14 40H14L16 80Q8 105 0 130Q-8 105 -16 80z',h,null)},
 shoe(){P('M-110 -70H-35L-5 -20C40 -5 110 5 112 50H-110z');P('M-114 50H116V74H-114z',h,null);L('M-25 -48L5 -62M-8 -25L22 -42',h,8)},
 cup(){P('M-60 -95H60L45 110H-45z');P('M-52 -20H52L45 110H-45z',h,null)},
 key(){C(-60,0,46);C(-60,0,18,h,null);L('M-14 0H105M70 0V34M100 0V34',k||f,20)},
 cam(){P('M-110 -50H40V45H-110zM40 -20L85 -45V40L40 15z');C(-65,-2,24,h,null);L('M-40 45V100',k||f,16)},
 bank(){P('M-110 -45L0 -110L110 -45z');for(let i=0;i<4;i++)R(-90+i*52,-35,26,95);R(-110,68,220,26)},
 ok(){L('M-75 5L-20 62L80 -60',f,30)},no(){L('M-62 -62L62 62M62 -62L-62 62',f,30)},
 up(){P('M0 -100L85 0H35V100H-35V0H-85z')},
 star(){let d='';for(let i=0;i<10;i++){const r=i%2?42:100,a=i*PI/5;d+=(i?'L':'M')+sin(a)*r+' '+-cos(a)*r}P(d+'z')},
 heart(){P('M0 95C-120 10 -105 -90 -45 -90C-15 -90 0 -65 0 -50C0 -65 15 -90 45 -90C105 -90 120 10 0 95z')},
 bulb(){P('M-38 55C-38 20 -80 5 -80 -45A80 80 0 0 1 80 -45C80 5 38 20 38 55z');R(-36,62,72,44,10,h);L('M-22 50L-26 -20L0 0L26 -20L22 50',h,7)},
 plane(){P('M-115 15L95 -75Q125 -80 108 -52L20 95L-15 40z');L('M-15 40L70 -45',h,8)},
 fruit(){C(0,0,100);C(0,0,80,h,null);for(let i=0;i<8;i++){const a=i*TAU/8,b=a+.62;P(`M${cos(a+.31)*12} ${sin(a+.31)*12}L${cos(a)*70} ${sin(a)*70}Q${cos((a+b)/2)*82} ${sin((a+b)/2)*82} ${cos(b)*70} ${sin(b)*70}z`,f,null)}},
 cig(){R(-110,-20,150,40,4,'#fff');R(-110,-20,55,40,4,h);R(40,-20,16,40,2,'#e2552b')},
 pump(){R(-80,-120,110,230,12);R(-60,-95,70,55,6,h,null);L('M30 -40H55V50a18 18 0 0 0 36 0V-50L62 -85',k||f,13);R(-98,110,146,22,5)},
 photo(){R(-115,-65,230,150,20);R(-50,-95,85,34,8);C(0,10,52,h);C(0,10,24,f,null);C(80,-38,9,h,null)},
 tape(){R(-120,-75,240,150,14);R(-70,-40,140,62,8,h,null);C(-38,-9,20,f,null);C(38,-9,20,f,null);R(-90,42,180,20,4,h,null)},
 marsh(){R(-70,-60,140,130,34);x.save();x.scale(1,.36);C(0,-165,69,h);x.restore()},
 car(){P('M-120 40V5Q-120 -15 -90 -18L-55 -60H45L85 -18Q120 -12 120 12V40z');P('M-60 -20L-40 -46H-5V-20zM8 -20V-46H38L62 -20z',h,null);C(-65,42,26,h);C(65,42,26,h)},
 ball(){C(0,0,90);L('M-60 -66Q-20 0 -60 66M60 -66Q20 0 60 66',h,8)},
 bat(){x.rotate(.7);P('M-12 130V20C-12 -20 -32 -60 -28 -120Q0 -150 28 -120C32 -60 12 -20 12 20V130z');C(0,132,20)},
 gorilla(){P('M-60 -20C-120 0 -130 60 -115 120H-80C-85 90 -75 60 -60 50L-55 125H-12V70H12V125H55L60 50C75 60 85 90 80 120H115C130 60 120 0 60 -20z');C(0,-55,52);P('M-32 -62Q0 -82 32 -62Q34 -22 0 -16Q-34 -22 -32 -62z',h,null);C(-13,-54,6,f,null);C(13,-54,6,f,null);L('M-14 -32Q0 -26 14 -32',f,5)},
 moon(){P('M30 -100A100 100 0 1 0 100 45A80 80 0 0 1 30 -100z')},
 gavel(){x.rotate(-.5);R(-70,-85,140,70,12);R(-88,-95,26,90,8);R(62,-95,26,90,8);R(-13,-15,26,150,8);},
 bact(){x.rotate(-.5);R(-85,-38,170,76,38);C(-40,-6,10,h,null);C(5,10,13,h,null);C(44,-8,9,h,null);for(let i=0;i<3;i++)L(`M85 ${-14+i*14}q25 ${-24+i*18} 42 0t40 ${-8+i*8}`,k||f,8)},
 chip(){for(let i=0;i<5;i++)L(`M${-60+i*30} -105V105M-105 ${-60+i*30}H105`,k||f,10);R(-80,-80,160,160,14);R(-42,-42,84,84,8,h,null)},
 tube(){P('M-70 -110H70L45 80H-45z');R(-34,82,68,38,8,h);L('M-38 -40H38M-30 0H30',h,12)},
 coin(){C(0,0,92);x.strokeStyle=h;x.lineWidth=8;x.beginPath();x.arc(0,0,72,0,TAU);x.stroke()},
 thumb(){P('M-30 -5L5 -100Q45 -100 32 -22H88Q112 -18 104 10L88 75Q80 95 55 95H-30z');R(-90,-15,48,115,10,h)},
 grain(){P('M0 -90Q55 -20 0 90Q-55 -20 0 -90z');L('M0 -50V55',h,8)},
 toast(){R(-115,-50,230,140,34);R(-85,-72,70,30,6,h);R(15,-72,70,30,6,h);C(75,30,15,h,null);R(-95,92,40,16,4);R(55,92,40,16,4)},
 cal(){R(-95,-85,190,180,18);R(-95,-85,190,50,16,h);L('M-50 -105V-70M50 -105V-70',k||f,14);for(let i=0;i<6;i++)R(-65+(i%3)*50,-12+floor(i/3)*48,30,30,5,h,null)},
 mail(){R(-115,-75,230,150,14);L('M-105 -62L0 20L105 -62',h,12)},
 stom(){P('M-20 -115V-60C-20 -30 -75 -40 -85 30C-95 105 15 120 60 70C80 45 75 20 105 20V-20C60 -20 45 -10 40 10C30 -30 20 -40 20 -115z')},
 snake(){R(-14,-120,28,240,10);L('M-60 -70Q0 -110 40 -60T-30 0T35 60T-10 105',h,20)},
 })[n]();x.restore()}
const count=(t,a,d,v)=>round(v*E(t,a,d));
