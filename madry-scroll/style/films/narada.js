const face=(X0,Y,s,c,n)=>{x.save();RR(X0-220,Y-165,440,330,18,c);x.beginPath();x.roundRect(X0-220,Y-165,440,330,18);x.clip();I('man',X0,Y+50,s,n?'#ffffff':'#0b0d12');x.restore()};
const G=(fn)=>{for(let i=0;i<4;i++){const a=540+(i%2?235:-235),b=520+floor(i/2)*360;fn(i,a,b)}};
D={fonts:[['Os','oswald',600]],f:'Os',w:600,c:'#f2f5fa',b:'#0f141d',h:'#ff3b30',dm:'#f2f5fa55',r:18,tr:['zoom','shake'],cap:{hb:'#2d7dff',hi:'#fff'},gr:.05,
bg(){bgf('#0f141d');RR(0,0,1080,170,0,'#1a2130');x.fillStyle='#ff3b30';if(t%1<.6){x.beginPath();x.arc(80,120,16,0,TAU);x.fill()}X('spotkanie zarządu',122,48,'#9fb0c8',{x:120,al:'left'});for(let i=0;i<3;i++){x.fillStyle=['#34c759','#9fb0c8','#ff3b30'][i];x.beginPath();x.arc(420+i*120,1290,38,0,TAU);x.fill()}},
sc:[[0,()=>G((i,a,b)=>{face(a,b,1.7*B(u,i*.12,.3),['#355c9c','#8a4f7d','#3f7d5b','#a3672f'][i],1);X(['SZEF','ANIA','TOM','PRACOWNIK'][i],b+135,40,'#fff',{x:a})})],
[1,()=>G((i,a,b)=>{const k=i<3?E(t,at('tylko')-.2+i*.15,.3):0;face(a,b,1.7,i<3?'#355c9c':'#a3672f',1);if(k){x.globalAlpha=k;RR(a-220,b-165,440,330,18,'#1b0f14');for(let j=0;j<9;j++){x.fillStyle=['#ff3b30','#2dd4ff','#fff'][j%3]+'66';x.fillRect(a-220+rnd(j+floor(t*12))*200,b-160+j*36,240,14)}X('FAKE',b,150,'#ff3b30',{x:a});x.globalAlpha=1}})],
[2,()=>{face(540,650,0,'#a3672f');I('man',540,700,2.4,'#fff');BX(540,650,1,1);I('mag',640,560,1.9,'#ff3b30','#ff3b3022');X('OFIARA',1100,190,'#ff3b30')}],
[3,()=>{CH('Zrób przelew.|To tajne.',540,600,820,'#2d7dff','#fff',-1,110);X('HONGKONG, 2024',1060,110,'#9fb0c8')}],
[4,()=>{I('man',540,640,2.6,'#fff');X('?',400,220,'#ffd60a',{x:800,a:1-Fa('zobaczył')});I('eye',540,1080,1.1*Wd('zobaczył'),'#fff','#2d7dff')}],
[5,()=>{const n=CN('15',15);for(let i=0;i<n;i++)I('mail',220+(i%5)*160,400+floor(i/5)*190,.6,'#fff','#2d7dff');X(n+' PRZELEWÓW',1100,150)}],
[6,()=>{X(CN('25',25)+' MLN $',640,300,'#ff3b30');I('coin',540,1000,1.3,'#ffd60a','#8a6a00')}],
[7,()=>{I('cam',300,620,1.5,'#fff','#2d7dff');LN([[460,620],[620,620]],'#fff',14,O(u,.4,.4));I('bot',800,620,1.5,'#ff3b30','#fff');X('TWARZE Z SIECI',1050,130)}],
[8,()=>X('WNIOSEK',700,230)],
[9,()=>{I('cam',540,600,2.4,'#fff','#2d7dff');ST('TO NIE DOWÓD',740,130,'dowód',0,'#ff3b30','#0f141d')}],
[10,()=>{I('coin',290,640,1.6,'#ffd60a','#8a6a00');LN([[450,560],[620,430],[760,560]],'#34c759',22,O(t,at('inną')-.1,.5));LN([[450,720],[760,720]],'#ff3b30',22);I('no',605,720,.7,'#ff3b30');I('lock',860,640,1.3,'#fff','#0f141d');X('INNA DROGA',1080,150)}],
[11,()=>{I('phone',540,640,2.4,'#fff','#34c759',{rot:sin(t*40)*.05});X('ODDZWOŃ',1110,190,'#34c759')}]]}
