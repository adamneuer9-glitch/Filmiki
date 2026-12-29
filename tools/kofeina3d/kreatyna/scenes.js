HOOK(CR,'KREATYNA:','WYŁYSIEJESZ?',[['steryd',tubb(0xff4f5a),-.75,.95,0,'nie steryd'],['mięśniu',dumb(),.75,1,1,'co robi?',{bg:YL}]]);
SH(2,CB,'PALIWO MIĘŚNIA',[['mięsień',dumb(),-.75,1,'mięsień'],['atp',batt(0x5fe07a,3),.8,1,'ATP = paliwo',{bg:GR}]]);
CV2(3,'CIĘŻKA SERIA',h=>.15+1.55*Math.exp(-h/3.2),10,[[0,'start'],[10,'kilka sekund']],()=>[[A(3)+.2,.1],[w(3,'znika')-.2,1.2],[B(3),9.5]],[['zapas','zapas ATP',CX+110,440,48,{bg:YL}]],{col:0xff5a4a,hp:t=>t>w(3,'znika')?{smile:-.3,lid:.35,brow:[.3,-.3]}:{}});
{SH(4,CG,'CO ROBI KREATYNA',[['kreatyna',tubb(0x8a5cff),-.95,.85,'kreatyna'],['zapasową',batt(0x5fe07a,3),.0,.95,'zapas'],['odnawia',dumb(),1,.8,'znów masz siłę']])}
SH(5,CO,'EFEKT',[['powtórzenia',dumb(),-.75,1,'+1–2 powtórzenia',{bg:GR}],['treningu',clock3(),.8,.85,'mięśnie z treningu']]);
SH(6,CR,'NAJCZĘSTSZY STRACH: WŁOSY',[['badania',sheet(0xff4f5a),-.7,1,'1 badanie, 2009'],['rugbystów',grp([mesh(SPH,mat(0xb8622c,{roughness:.5}),null,[.5,.32,.32]),0,.35]),.8,1,'rugbyści']],{hp:{smile:-.1,brow:[.5,-.1]}});
SH(7,CV,'HACZYK W BADANIU',[['włosów',headH(),-.8,.85,'włosy: nie liczono',RD],['hormony',tubeT(),.8,.95,'tylko hormony']]);
SH(8,CB,'NOWSZE BADANIE (2025)',[['gramów',tubb(0x8a5cff),-.8,.75],['tygodni',day(),.8,.8]],{big:['5','5 g dziennie',115],sub:[['12','przez 12 tygodni',CX,785,44]]});
SH(9,CG,'NOWSZE BADANIE (2025)',[['hormony',tubeT(),-.8,.95,'hormony'],['włosy',headH(),.8,.85,'włosy']],{ov:(t,S,z)=>{big('=',CX,S.at(0,1.4)[1],150,'#fff',pop(t,w(9,'różnicy'))*z);chip('bez różnicy wobec placebo',CX,430,44,{k:pop(t,w(9,'różnicy')-.1)*z,bg:GR})}});
SH(10,CB,'WAGA ROŚNIE?',[['woda',glass(0x6fd0ff,0),-.75,1,'głównie woda',{bg:'#9fd8ff'}],['tłuszcz',donut(),.8,1,'nie tłuszcz']],{ov:(t,S,z)=>{const c=S.at(.8,1.35);mark(0,c[0],c[1],120,pop(t,w(10,'tłuszcz')+.2)*z)}});
SH(11,CR,'SPOSÓB A',[['podwójne',grp([tubb(0xff4f5a),-.25,0,-.2],[tubb(0xff8a2c),.3,0,.2,.8]),-.95,.75,'podwójne porcje'],['zero',phone(),.05,.85,'zero treningu'],['cud',moon(),1.02,.8,'czekanie na cud']],{k:'A',hp:{smile:.3,lid:.35}});
SH(12,CG,'SPOSÓB B',[['monohydrat',tubb(0x8a5cff),-1,.8,'monohydrat'],['codziennie',day(),0,.8,'codziennie'],['trening',dumb(),1.02,.75,'trening']],{k:'B',hp:{smile:.95}});
BD(13,'CHORE NERKI? LEKI?',[0,.8,6,.05,.45],[0,.7,5.6,.05,.45],(t,S)=>{S.base(t,{bpm:70,ves:0,fade:.7});KG.forEach(g=>g.material.opacity=.8*sm(w(13,'nerki')-.1,w(13,'nerki')+.2,t)*(.75+.25*Math.sin(t*8)))},[['nerki','najpierw lekarz',[.4,.5,.1],140,-190,RD]],{hp:{smile:.1}});
QS(14,[['mózgowi','czy pomaga mózgowi?'],['sprzeczne','wyniki są sprzeczne']],()=>hbrain());
END(15,'BIERZESZ KREATYNĘ?','napisz','napisz, jak długo','ISSN 2017, badanie z 2025 (45 mężczyzn), EFSA 2024',CR);
