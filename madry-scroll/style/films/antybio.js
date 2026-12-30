// styl: zielony terminal
const G='#4dff88',D='#1c6b3a',R='#ff6b5a',Y_='#ffe66b';
async function init(){await font('Vt','vt323',400)}
const tx=(s,X,Y,px,c=G,o={})=>{x.save();x.shadowColor=c;x.shadowBlur=18;T(s,X,Y,px,'Vt',c,{mw:880,...o});x.restore()};
const type=(s,X,Y,px,k,c=G)=>tx(s.slice(0,floor(cl(k)*s.length+.01)),X,Y,px,c,{al:'left'});
const cell=(X,Y,s,c)=>{x.fillStyle=c;x.fillRect(X,Y,s-3,s-3)};
const BUG=['..#..#..#..','...#.#.#...','..#######..','.##.###.##.','###########','.#########.','#.#######.#','..#.....#..'],MOUSE=['.##......##.','####....####','.##########.','..########..','..#.####.#..','..########..','...##..##...','....####....'];
const spr=(A,X,Y,s,c,f=1)=>{x.save();x.shadowColor=c;x.shadowBlur=16;A.forEach((r,j)=>[...r].forEach((q,i)=>{if(q==='#'&&rnd(i*7+j*31)<f)cell(X+(i-r.length/2)*s,Y+(j-A.length/2)*s,s,c)}));x.restore()};
function mol(X,Y,s,sd,c,k=1){const P=[];for(let i=0;i<6;i++)P.push([X+cos(i*PI/3)*s,Y+sin(i*PI/3)*s]);x.save();x.shadowColor=c;x.shadowBlur=14;line([...P,P[0]],c,s*.1,k);for(let i=0;i<6;i++)if(rnd(sd+i)>.45){const a=i*PI/3+(rnd(sd+i+9)-.5);const e=[P[i][0]+cos(a)*s*.8,P[i][1]+sin(a)*s*.8];line([P[i],e],c,s*.1,k);x.fillStyle=c;x.fillRect(e[0]-s*.13,e[1]-s*.13,s*.26,s*.26)}x.restore()}
const bar=(Y,k,l)=>{x.strokeStyle=G;x.lineWidth=5;x.strokeRect(130,Y,820,70);for(let i=0;i<27*k;i++)cell(142+i*29.8,Y+12,28,G);tx(l,540,Y-50,64)};
const SC=[
 [0,(u,t)=>{for(let j=0;j<3;j++)for(let i=0;i<3;i++)mol(260+i*280,620+j*250,72,floor(t*5+i*3+j*7),G);tx('> AI PROJEKTUJE LEK_',540,290,110)}],
 [1,(u,t)=>{tx('PO CO?',540,680,330)}],
 [2,(u,t)=>{[0,1,2].forEach(i=>spr(BUG,240+i*300,560+(i%2)*60+sin(t*4+i)*10,22,i===1&&t>at('przeżywać')?Y_:G));for(let i=0;i<3;i++){const q=(t*.9+i/3)%1;tx('o',240+i*300,1120-q*(i===1?430:460),90,'#fff',{a:q<.9?1:0})}tx('lek odbity: oporność',540,1230,90,Y_,{a:E(t,at('przeżywać')-.1,.2)})}],
 [3,(u,t)=>{type('> MIT, 2025',120,320,90,u*2);type('> start: generuj()',120,430,90,u*1.5-.6);type('> cel: bakterie oporne',120,540,90,u*1.2-1.1);mol(540,900,150,floor(t*7),G)}],
 [4,(u,t)=>{for(let i=0;i<90;i++)mol(130+(i%10)*92,520+floor(i/10)*82,24,i+floor(t*3),i%7?D:G);RR(110,560,860,360,0,'#020a05ee');tx('>'+round(36*O(u,.2,1.5))+' MLN',540,680,300);tx('pomysłów',540,850,110)}],
 [5,(u,t)=>{bar(430,E(u,0,1.2),'komputer wybiera');for(let i=0;i<24;i++){const k=t>at('chemicy')-.1&&i>4;mol(190+(i%6)*140,680+floor(i/6)*150,40,i*3,k?'#123d22':G)}tx('chemicy robią kilka',540,1290,84,Y_,{a:E(t,at('chemicy')-.1,.2)})}],
 [6,(u,t)=>{mol(310,640,100,11,G,u*2);mol(770,640,100,24,Y_,u*2-.4);tx('NG1',320,950,150);tx('DN1',760,950,150,Y_)}],
 [7,(u,t)=>{const b=t>S0(8)-.08,v=b?u-(S0(8)-S0(7)):u,c=b?Y_:G;tx(b?'DN1':'NG1',540,260,170,c);spr(BUG,540,760,52,R,1-E(v,.7,1.2));mol(lerp(100,540,cl(v/.6)),760,60,b?24:11,c);tx(b?'groźny gronkowiec: pokonany':'oporna rzeżączka: pokonana',540,1200,86,c,{a:E(v,1.2,.2)})}],
 [9,(u,t)=>{if(t<S0(10)-.08)tx('HACZYK?',540,680,280,Y_);else{spr(MOUSE,540,640,60,G);tx('TO BYŁO U MYSZY',540,1080,140,Y_)}}],
 [11,(u,t)=>{tx('DROGA DO APTEKI',540,260,120);[['myszy','OK',G,0],['bezpieczeństwo','...',Y_,at('bezpieczeństwa')-.1],['testy na ludziach','...',Y_,at('ludziach')-.3],['apteka','?',R,at('ludziach')+.3]].forEach(([a,b,c,z],i)=>{if(t>z){tx('['+b+']',130,450+i*180,110,c,{al:'left'});tx(a,360,450+i*180,100,c,{al:'left',mw:570})}})}],
 [13,(u,t)=>{tx('WIĘKSZOŚĆ ODPADA',540,280,120,R);for(let i=0;i<20;i++){const dead=u>.3+i*.08&&i!==13;mol(210+(i%5)*165,510+floor(i/5)*190+(dead?0:0),46,i*5,dead?'#3a1512':G)}}],
 [14,(u,t)=>{tx('A TY?',540,680,330)}],
 [15,(u,t)=>{tx('PRZEZIĘBIENIE = WIRUS',540,290,110);for(let i=0;i<12;i++){const a=i/12*TAU+t*.4;line([[540+cos(a)*190,700+sin(a)*190],[540+cos(a)*270,700+sin(a)*270]],R,16);x.fillStyle=R;x.beginPath();x.arc(540+cos(a)*280,700+sin(a)*280,24,0,TAU);x.fill()}x.strokeStyle=R;x.lineWidth=18;x.beginPath();x.arc(540,700,190,0,TAU);x.stroke();tx('WIRUS',540,700,130,R);tx('antybiotyk: 0 efektu',540,1180,110,Y_,{a:E(t,at('wirusy')-.1,.2)})}]];
function draw(t){x.fillStyle='#020a05';x.fillRect(0,0,1080,1920);x.save();x.globalAlpha=.22;for(let i=0;i<18;i++)for(let j=0;j<16;j++){const v=floor(t*4+i*5+j*3);T(rnd(v*.37+j)>.5?'1':'0',30+i*60,((j*120+t*60*(.5+rnd(i)))%1920),40,'Vt','#1a5c33')}x.restore();x.fillStyle='#020a05b0';x.fillRect(80,180,920,1220);play(SC,t);x.fillStyle='#0005';for(let y=0;y<1920;y+=7)x.fillRect(0,y,1080,2);cap(t,{f:'Vt',px:76,c:'#dfffe9',dim:'#3f7a55',Y:1480,mw:840,lh:1,box:'#020a05',pad:16})}
