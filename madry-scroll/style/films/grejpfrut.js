const pil=(X0,Y,s)=>I('pill',X0,Y,s,'#fff','#3d5a80');
D={fonts:[['Bu','bungee',400]],f:'Bu',c:'#6b0f2a',b:'#ffb3a1',h:'#fff',dm:'#6b0f2a66',tr:['turn','zoom','drop'],cap:{px:50,c:'#fff',dim:'#ffffff66',hi:'#ffe066'},
bg(){bgf('#ff7f66');x.save();x.translate(540,740);x.rotate(t*.05);for(let i=0;i<12;i++){x.fillStyle=i%2?'#ff927b':'#ff7f66';x.beginPath();x.moveTo(0,0);x.arc(0,0,1600,i*TAU/12,(i+1)*TAU/12);x.fill()}x.restore();x.fillStyle='#8f1537';x.beginPath();x.ellipse(540,1960,1100,660,0,0,TAU);x.fill()},
sc:[[0,()=>{pil(540,600,2+1.7*E(t,at('dużą')-.4,.8));X('ZA DUŻO',1070,170)}],[1,()=>I('fruit',540,680,3.4*B(u,0,.5),'#ff4d6d','#ffd0c2',{rot:t*.3})],
[2,()=>{for(let i=0;i<6;i++)pil(230+i%3*300+cos(t*2+i)*20,430+floor(i/3)*230,.8*(1-E(t,at('rozkłada')-.1+i*.12,.4)));I('server',540,900,1.7,'#fff','#8f1537');X('ENZYM',1160,130)}],
[3,()=>{I('server',540,640,2.3,'#fff','#8f1537',{a:1-.6*E(t,at('wyłącza')-.2,.4)});I('fruit',760,480,1.2,'#ff4d6d','#ffd0c2');ST('OFF',650,260,'wyłącza',0,'#6b0f2a','#fff')}],
[4,()=>{x.fillStyle='#b3122f';x.fillRect(0,560,1080,260);for(let i=0;i<round(3+9*E(u,.3,1.6));i++)pil(((i*137+t*260)%1300)-100,620+(i%3)*70,.5);X('WIĘCEJ W KRWI',1040,100)}],
[5,()=>{for(let i=0;i<3;i++)I('cal',230+i*310,620,1.35*B(t,at('trzy')-.4+i*.2,.3),'#fff','#6b0f2a');X('3 DNI',1040,230)}],[6,()=>X('PRZYPADEK!',700,170)],
[7,()=>{I('cup',330,640,1.9,'#fff','#ff4d6d');X('+',640,220);I('cup',750,640,1.9,'#fff','#ffe066');X('SOK I ALKOHOL',1060,110)}],
[8,()=>LI([['cholesterol','CHOLESTEROL','drop'],['ciśnienie','CIŚNIENIE','heart']],560,320,100)],[9,()=>{for(let i=0;i<9;i++)I('pill',270+i%3*270,430+floor(i/3)*240,.95,'#fff',i%4?'#3a9d5d':'#6b0f2a')}],
[10,()=>{I('doc',540,560,2.4,'#fff','#6b0f2a');X('ULOTKA',980,130);X('ALBO APTEKA',1130,130,D.c,{a:Fa('aptece',0,.4)})}],[11,()=>{I('clock',330,620,1.7,'#fff','#6b0f2a');I('fruit',760,620,1.6,'#ff4d6d','#ffd0c2');I('no',540,620,2.6*Wd('nie'),'#6b0f2a')}]]}
