function scale0(){return G0(mesh(rbox(1,.2,.7,.07),mat(0xf2f5ff,{roughness:.25,clearcoat:1}),[0,.12,0]),mesh(rbox(.42,.5,.1,.04),mat(0x2c3150),[0,.5,-.25]),mesh(rbox(.32,.16,.02,.01),mat(0xff5a4a,{emissive:0xff3020,emissiveIntensity:.6}),[0,.6,-.19],null,false))}
function ring0(){return G0(mesh(new T.TorusGeometry(.33,.06,18,48),mat(0xffc83c,{roughness:.2,clearcoat:1}),[0,.4,0]),mesh(new T.OctahedronGeometry(.17),mat(0x8fe6ff,{roughness:.1,clearcoat:1}),[0,.88,0]))}
HOOK(CB,'PO CHIPSACH','PUCHNIESZ?',[['chipsy',crisps(),-.75,.95,0,'wieczorem'],['twarz',headH(0x6b3d1c,-1),.8,.85,0,'rano',{bg:YL}]]);
SH(1,CB,'TO NIE TŁUSZCZ',[['tłuszcz',donut(),-.8,.95,'nie tłuszcz'],['woda',glass(0x6fd0ff,0),.8,.95,'woda',{bg:'#9fd8ff'}]],{ov:(t,S,z)=>{const c=S.at(-.8,1.35);mark(0,c[0],c[1],115,pop(t,w(1,'tłuszcz')+.1)*z)}});
BD(2,'CO ROBI SÓL',[0,.8,7.2,.05,.5],[0,1,9,.05,.6],(t,S)=>{S.base(t,{bpm:76,ves:sm(w(2,'krwi')-.3,w(2,'krwi')+.5,t),gut:[0,1]})},[['jelit','jelita',[.2,.1,.4],150,-150],['krwi','sól we krwi',[.12,1.45,.4],150,110,{bg:YL}]]);
SH(3,CO,'CIAŁO ZATRZYMUJE WODĘ',[['pić',glass(0x6fd0ff,0),-.8,.95,'chce ci się pić'],['zatrzymuje',grp([cell(0x8fd4ff),0,.62]),.8,1,'więcej wody w ciele',{bg:'#9fd8ff'}]]);
SH(4,CR,'EFEKT RANO',[['waga',scale0(),-1,.8,'waga ↑'],['pierścionek',ring0(),0,.8,'pierścionek'],['buzia',headH(0x6b3d1c,-1),1.02,.85,'buzia']],{hp:{smile:-.2}});
BD(5,'NERKI SPRZĄTAJĄ',[0,.8,6,.05,.45],[0,.7,5.6,.05,.45],(t,S)=>{S.base(t,{bpm:70,ves:1,fade:.7});KG.forEach(g=>{g.material.color.set(0xffc030);g.material.opacity=.8*sm(w(5,'nerki')-.1,w(5,'nerki')+.2,t)*(.75+.25*Math.sin(t*6))})},[['nerki','nerki',[.4,.5,.1],140,-190,{bg:YL}]]);
SH(6,CR,'NAJCZĘSTSZY PROBLEM',[['sól',shaker(),0,1.15,'ukryta sól',RD]],{hp:{smile:-.1,brow:[.5,-.1]},ov:(t,S,z)=>{for(const q of[-1,1]){const c=S.at(q*.95,1.45);big('?',c[0],c[1],130,'#ffd23c',pop(t,w(6,'nie'))*z)}}});
SH(7,CO,'GDZIE JEJ NAJWIĘCEJ',[['chleb',bread(),-1,.85,'chleb'],['zupka',bowl(),.0,.75,'zupki i sosy'],['solniczka',shaker(),1.02,.75,'solniczka']]);
SH(8,CG,'ILE WOLNO?',[['mniej',shaker(),-.8,.75],['łyżeczka',sheet(0x2fb56a),.8,.75]],{big:['5','poniżej 5 g',110],sub:[['łyżeczka','dziennie, według WHO',CX,785,44]]});
SH(9,CR,'ILE JEMY NAPRAWDĘ',[['świecie',globe(),-.8,.95,'średnia świata'],['dwa',grp([shaker(),-.32,0,0,.9],[shaker(),.38,0,0,.9]),.8,.95,'ponad 2 razy tyle',RD]],{hp:{smile:-.3,brow:[.7,-.2]}});
BD(10,'PO LATACH',[.05,1.6,8,.05,1.2],[.05,1.7,7.4,.05,1.4],(t,S)=>{S.base(t,{bpm:98,ves:1,fade:.7});zap(S,S.o.mbr,t,w(10,'mózg')-.2,0xff4020,.6)},[['ciśnienie','ciśnienie ↑',[-.8,1.75,.2],180,-130,RD],['serce','serce',[.12,1.45,.4],170,150]],{hp:{smile:-.2}});
SH(11,CR,'SPOSÓB A',[['chipsy',crisps(),-1,.75,'chipsy'],['zupka',bowl(),0,.75,'zupka'],['dosalanie',shaker(),1.02,.75,'dosalanie']],{k:'A',hp:{smile:.3,lid:.35}});
SH(12,CG,'SPOSÓB B',[['zioła',flower(),-1,.75,'zioła, czosnek'],['cytryna',lemon(),0,.85,'cytryna'],['etykiet',sheet(),1.02,.8,'etykiety']],{k:'B',hp:{smile:.95}});
SH(13,CB,'CHORE NERKI LUB SERCE?',[['serce',grp([heart3(),0,.62]),-.8,.75,'nerki, serce'],['lekarzem',sheet(0xff4f5a),.8,1,'ustal z lekarzem',{bg:GR}]]);
QS(14,[['mało','czy bardzo mało soli'],['szkodzić','też szkodzi?']],()=>shaker());
END(15,'CO JEST NAJSŁONSZE?','słone','napisz w komentarzu','WHO, Karger 2017, Curr. Nutr. Rep. 2021, CDC',CB);
