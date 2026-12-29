HOOK(CO,'KORTYZOL TO NIE','TWÓJ WRÓG',[['',grp([virus(0xff5a4a),0,.45]),-.75,1,0,'wróg?',RD],['wstać',grp([sun(),0,.75]),.8,.6,1,'pobudka',{bg:YL}]]);
BD(2,'SKĄD SIĘ BIERZE',[0,1.8,10,-.05,1.2],[.05,1.1,8.4,.05,.8],(t,S)=>{S.base(t,{bpm:72,ves:sm(w(2,'wypuszczają')-.1,w(2,'wypuszczają')+.7,t),fade:.7});zap(S,S.o.mbr,t,A(2)-.1,0xff8a20,.8);KG.forEach(g=>{g.position.y=.72;g.material.color.set(0xffc030);g.material.opacity=.8*sm(w(2,'nadnerczy')-.2,w(2,'nadnerczy')+.2,t)*(.75+.25*Math.sin(t*8))})},[['mózg','mózg',[0,3.2,.3],190,150],['nadnerczy','nadnercza',[.36,.72,.1],170,-170,{bg:YL}]]);
CV2(3,'PORANNY SKOK',h=>.55+(h<.6?1.05*Math.sin(h/.6*Math.PI/2):1.05*Math.exp(-(h-.6)/4)-.3*(1-Math.exp(-(h-.6)/7))),16,[[0,'pobudka'],[8,'+8 h'],[16,'wieczór']],()=>[[A(3)+.2,.02],[w(3,'skacze')-.2,.1],[B(3)+.1,.6],[w(4,'potem'),1.2],[B(4),15.3]],[],{j:4});
SC.at(-1).ov=(o=>t=>{o(t);chip('po 30–45 minutach',CX+90,430,46,{k:pop(t,w(3,'minut')-.05)*(1-sm(A(4)-.1,A(4),t)),bg:YL});chip('zwykle +38–75%',CX+90,430,48,{k:pop(t,w(4,'38')-.1)*out(t,4),bg:YL})})(SC.at(-1).ov);
BD(5,'GDY POJAWIA SIĘ STRES',[0,1.2,8,.0,.8],[0,1.1,7.4,.0,.8],(t,S)=>{S.base(t,{bpm:95,ves:sm(w(5,'cukier')-.4,w(5,'cukier')+.3,t)});S.o.mst.opacity=.3;S.o.mgut.opacity=.25;S.o.mliv.opacity=1;zap(S,S.o.mliv,t,w(5,'energii')-.1,0xffb000,.8)},[['energii','energia',[-.3,1,.3],180,-210,{bg:YL}],['cukier','cukier we krwi ↑',[.3,-.3,.2],110,150]]);
SH(6,CR,'KIEDY SZKODZI?',[['chwilę',clock3(),-.8,.85,'chwila: pomaga',{bg:GR}],['mija',grp([day(),-.18,0,-.15],[day(),.12,0,.12]),.8,.85,'ciągły stres',RD]],{hp:{smile:-.1}});
SH(7,CV,'NAJCZĘSTSZY MIT',[['zmęczone',batt(0xff5a4a,1),0,1.05,'„zmęczone nadnercza”',RD]]);
SH(8,CB,'CO MÓWIĄ BADANIA',[['naukowcy',sheet(),-.95,.95,'przegląd 2016'],['dowodów',sheet(0x2fb56a),0,.95,'brak dowodów'],['choroba',batt(0xff5a4a,1),1.02,.85,'mit',RD]],{ov:(t,S,z)=>{const c=S.at(1.02,1.45);mark(0,c[0],c[1],120,pop(t,w(8,'istnieje')-.2)*z)}});
SH(9,CG,'ZMĘCZENIE JEST PRAWDZIWE',[['sen',moon(),-1,.85,'sen'],['anemia',tubeT(),0,.85,'anemia'],['tarczyca',sheet(0xff4f5a),1.02,.85,'tarczyca']],{hp:{smile:.2,lid:.35}});
SH(10,CV,'DRUGI MIT',[['twarz',headH(),0,1.15,'opuchnięta twarz',{bg:YL}]]);
SH(11,CB,'TO RZADKA CHOROBA',[['choroba',tubeT(),-.8,.95,'duży nadmiar'],['lekarz',sheet(0xff4f5a),.8,1,'rozpoznaje lekarz',{bg:GR}]]);
SH(12,CR,'SPOSÓB A',[['mało',moon(),-1,.8,'mało snu'],['ciągły',clock3(),0,.7,'pośpiech'],['suplementy',pile(),1.02,.75,'suplementy']],{k:'A',hp:{smile:.1,lid:.4}});
{const ck=clock3();ck.set(10);SH(13,CG,'SPOSÓB B',[['stała',ck,-1,.72,'stała pora snu'],['ruch',dumb(),0,.7,'ruch'],['światło',grp([sun(),0,.75]),1.02,.55,'światło rano']],{k:'B',hp:{smile:.95}})}
QS(14,[['po','po co dokładnie'],['skok','jest poranny skok?']],()=>grp([sun(),0,.5,0,.7]));
END(15,'TWÓJ PORANEK?','wygląda','napisz w komentarzu','Endocrine Reviews 2024, BMC Endocr. Disord. 2016, NIDDK',CO);
