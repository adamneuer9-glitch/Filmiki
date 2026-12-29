const T0=(i,s,d=-.05)=>w(i,s)+d;
HOOK(SPC,'NA WENUS DOBA TRWA','DŁUŻEJ NIŻ ROK',[['',std(venus(.52),.52),-.75,1,0,'doba: 243 dni'],['możliwe',grp([sun(),0,.62,0,.62]),.8,1,1,'rok: 225 dni',{bg:YL}]]);
ORB(2,'ROK: DOOKOŁA SŁOŃCA',t=>225*sm(A(2)+.3,T0(2,'ziemskich'),t),{ov:(t,S,z,d)=>cnt(d,pop(t,A(2)+.25)*z)});
PLN(3,'DOBA: JEDEN OBRÓT',[[venus(.74,1),0,0]],{rot:t=>-.6-6.2832*sm(A(3)+.3,T0(3,'243'),t),ov:(t,S,z)=>cnt(243*sm(A(3)+.3,T0(3,'243'),t),pop(t,A(3)+.25)*z)});
ORB(4,'NAJPIERW ROK, POTEM DOBA',t=>mix([[A(4)+.1,[0]],[T0(4,'słońce',.3),[225]],[T0(4,'dopiero'),[225]],[T0(4,'obrót',.3),[243]]],t)[0],{ov:(t,S,z,d)=>{chip('rok: 225 dni ✓',CX,430,54,{k:pop(t,T0(4,'słońce',.3))*z,bg:YL});chip('doba: 243 dni ✓',CX,520,54,{k:pop(t,T0(4,'obrót',.25))*z})}});
PLN(5,'KRĘCI SIĘ NA ODWRÓT',[[G0(std(globe(),-.5)),-.62,1.7,'Ziemia ↺',1.05],[venus(.5,1),.72,-1.7,'Wenus ↻']],{ov:(t,S,z)=>chip('wschód na zachodzie',CX,440,50,{k:pop(t,T0(5,'zachodzie',-.3))*z,bg:YL})});
ORB(6,'OD WSCHODU DO WSCHODU',t=>116.8*sm(T0(6,'jednego'),T0(6,'117',.1),t),{ov:(t,S,z,d)=>{cnt(d,pop(t,T0(6,'jednego'))*z);chip('flaga znów patrzy na Słońce',CX,530,42,{k:pop(t,T0(6,'117',.15))*z})}});
ORB(7,'DLACZEGO KRÓCEJ?',t=>116.8*sm(T0(7,'okrąża'),T0(7,'skraca',.3),t),{ov:(t,S,z)=>{chip('okrąża Słońce ↺',CX,425,50,{k:pop(t,T0(7,'okrąża'))*z,bg:YL});chip('obraca się ↻',CX,512,50,{k:pop(t,T0(7,'obraca'))*z})}});
SH(8,CB,'DWIE RÓŻNE DOBY',[['gwiazdową',std(venus(.42,1),.45),-.8,1,'gwiazdowa: 243 dni'],['słoneczną',grp([sun(),0,.62,0,.6]),.8,1,'słoneczna: 117 dni',{bg:YL}]]);
SH(9,CR,'NAJCZĘSTSZY MIT',[['bliżej',grp([sun(),0,.62,0,.62]),-.75,1,'bliżej Słońca'],['goręcej',bulb(1),.8,1,'zawsze goręcej?']],{ov:(t,S,z)=>big('=',CX,S.at(0,1.5)[1],150,'#fff',pop(t,T0(9,'goręcej'))*z)});
SH(10,CO,'NAJGORĘTSZA PLANETA',[['merkury',std(mesh(SPH,mat(0xa8a29a,{roughness:.9}),null,.3),.32),-.8,1,'Merkury'],['wenus',std(venus(.52),.54),.7,1,'ponad 450 °C',RD]]);
{const s=venus(.62),a=mesh(SPH,mat(0xffc060,{transparent:true,opacity:.28,roughness:.2,depthWrite:false}),null,.84,false);a.renderOrder=5;s.add(a);PLN(11,'WINNA ATMOSFERA',[[s,0,-.6]],{ov:(t,S,z)=>{chip('CO₂',S.at(.95,0)[0],S.at(0,2)[1],56,{k:pop(t,T0(11,'dwutlenku'))*z,bg:YL});chip('ciepło nie ucieka',660,985,50,{k:pop(t,T0(11,'zatrzymuje'))*z,...RD})}})}
QS(12,[['wolno','dlaczego tak wolno?'],['drugą','dlaczego na odwrót?']],()=>std(venus(.55),0));
END(13,'KTÓRA DOBA?','zapytaj','gwiazdowa czy słoneczna','NASA Science: Venus Facts, NASA Space Place',SPC);
