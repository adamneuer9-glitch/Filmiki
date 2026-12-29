function kaps(){const g=new T.Group(),q=new T.Group();q.add(mesh(new T.CapsuleGeometry(.26,.5,12,32),mat(0xffe9c0,{roughness:.25,clearcoat:1})),mesh(new T.CylinderGeometry(.268,.268,.32,32),mat(0xff3b6a,{roughness:.25,clearcoat:1}),[0,.2,0]),mesh(new T.SphereGeometry(.268,32,16,0,6.283,0,1.5708),mat(0xff3b6a,{roughness:.25,clearcoat:1}),[0,.36,0]));q.rotation.z=-.7;g.add(q);return g}
function wall(n){const g=new T.Group();for(let r=0;r<4;r++)for(let i=0;i<4;i++){if(n===1&&(r+i*3)%4===1)continue;const b=mesh(rbox(.29,.19,.2,.03),mat(r%2?0xe58a4a:0xd97638,{roughness:.7}),[(i-1.5)*.31+(r%2?.1:-.05),.11+r*.21,0]);if(n===1)b.rotation.z=.2*Math.sin(r*3+i*5);g.add(b)}return g}
HOOK(CR,'ANTYBIOTYK NA GRYPĘ?','NIE ZADZIAŁA',[['antybiotyk',grp([kaps(),0,.4]),-.75,1,0,'antybiotyk'],['cukierka',grp([gummy(0xff5a8a),0,.55]),.75,.75,0,'taki sam efekt',{bg:YL}]]);
SH(1,CB,'GRYPA TO WIRUS',[['wirus',grp([virus(0xb06bff),0,.5]),-.8,1,'wirus',{bg:'#e2ccff'}],['bakteria',bact(),.8,1,'nie bakteria']]);
SH(2,CG,'CZYM JEST BAKTERIA',[['bakteria',bact(),-.7,1.15,'żywa komórka'],['ścianę',wall(3),.8,.95,'ma ścianę',{bg:YL}]]);
SH(3,CO,'JAK DZIAŁA PENICYLINA',[['penicylina',grp([kaps(),0,.4]),-.95,.85,'penicylina'],['ściany',wall(1),.0,.9,'psuje ścianę',RD],['pęka',bact(0x9aa88a),1.02,.8,'pęka']],{ov:(t,S,z)=>{const c=S.at(1.02,1.4);mark(0,c[0],c[1],110,pop(t,w(3,'pęka')+.2)*z)}});
SH(4,CV,'A WIRUS?',[['wirus',grp([virus(0xb06bff),0,.5]),-.8,1,'nie ma ściany'],['komórkach',grp([cell(0xff9fb0),0,.62],[virus(0xb06bff),.35,.75,.45,.4]),.8,.95,'chowa się w komórce']]);
SH(5,CR,'NIE MA W CO UDERZYĆ',[['antybiotyk',grp([kaps(),0,.4]),-.8,1,'antybiotyk'],['uderzyć',grp([virus(0xb06bff),0,.5]),.8,1,'wirus: bez zmian']],{hp:{smile:-.2},ov:(t,S,z)=>{const c=S.at(0,1.35);mark(0,c[0],c[1],120,pop(t,w(5,'nie'))*z)}});
BD(6,'OBRYWAJĄ DOBRE BAKTERIE',[0,.6,6.8,.05,.3],[.05,.5,6.2,.05,.25],(t,S)=>{S.base(t,{bpm:72,ves:0,gut:[0,1]});zap(S,S.o.mgut,t,w(6,'dobre')-.1,0x40e070,.6)},[['jelitach','jelita',[.2,.1,.4],150,-200,{bg:GR}]]);
SH(7,CG,'WRACAJĄ, ALE POWOLI',[['wracają',grp([bact(),-.3,0,0,.8],[bact(0x4fc8ff),.42,0,.1,.7]),-.75,.85,'dobre bakterie'],['miesięcy',day(),.85,.95,'nawet kilka miesięcy',{bg:YL}]]);
SH(8,CR,'NAJCZĘSTSZY PROBLEM',[['resztki',box(0xff4f5a,0xffffff),-.8,.95,'resztki z szafki',RD],['własną',phone(),.8,.95,'bez lekarza']],{hp:{smile:.1,lid:.35}});
SH(9,CO,'ODPORNE ZOSTAJĄ',[['giną',bact(0x9aa88a),-.95,.8,'wrażliwe giną'],['odporne',bact(0xff4f5a),0,.85,'odporna',RD],['mnożą',grp([bact(0xff4f5a),-.3,0,0,.7],[bact(0xff4f5a),.35,0,.1,.7],[bact(0xff4f5a),0,.62,0,.7]),1.0,.8,'mnożą się',RD]]);
SH(10,CR,'NASTĘPNYM RAZEM',[['lek',grp([kaps(),0,.4]),-.8,1,'ten sam lek'],['nie',bact(0xff4f5a),.8,1.1,'już nie działa',RD]],{hp:{smile:-.4,brow:[.5,-.3]}});
SH(11,CR,'SPOSÓB A',[['katar',headH(0x6b3d1c,-1),-1,.75,'katar'],['sąsiada',box(0xff4f5a,0xffffff),0,.75,'od sąsiada'],['przerwanie',clock3(),1.02,.65,'sam przerywasz']],{k:'A',hp:{smile:.2,lid:.4}});
SH(12,CG,'SPOSÓB B',[['badanie',tubeT(),-1,.8,'badanie'],['recepta',sheet(0x2fb56a),0,.8,'twoja recepta'],['dni',day(),1.02,.75,'tyle, ile zalecono']],{k:'B',hp:{smile:.95}});
QS(13,[['krótka','jak krótka kuracja'],['wystarczy','naprawdę wystarczy?']],()=>grp([kaps(),0,.4]));
SH(14,CB,'NIE SKRACAJ NA WŁASNĄ RĘKĘ',[['skracaj',day(),-.8,.95,'nie skracaj sam'],['lekarza',sheet(0xff4f5a),.8,1,'zapytaj lekarza',{bg:GR}]]);
END(15,'MASZ RESZTKI?','oddaj','oddaj je do apteki','BMJ 2017, Nature Microbiology 2018, UCLA Health',CG);
