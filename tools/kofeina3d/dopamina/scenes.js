const nz=(h,c,a,s=.35)=>a*Math.exp(-(((h-c)/s)**2));
HOOK(CV,'DOPAMINA TO NIE','HORMON SZCZĘŚCIA',[['',heart3(),-.7,.7],['chcę',phone(),.75,1,1,'chcę jeszcze!',{bg:YL}]].map((d,n)=>n?d:[d[0],grp([d[1],0,.6]),d[2],d[3]]));
BRN(2,3,'SKĄD SIĘ BIERZE',[['grupa',2,[0,-.45,.05],0x2fffd0,'tu powstaje',200,150],['motywacja',3,[-.15,.05,.55],0xffd23c,'motywacja',-10,-190],['nawyków',3,[.35,.3,.2],0xff8ab0,'nawyki',190,-90]],[['wysyłają',3,[[0,-.45,.05],[-.1,-.2,.35],[-.15,.05,.55]],0x2fffd0],['wysyłają',3,[[0,-.45,.05],[.25,0,.15],[.35,.3,.2]],0x2fffd0]]);
CV2(4,'NAGRODA Z ZASKOCZENIA',h=>.8+nz(h,5,1.0,.7),10,[[0,'przed'],[5,'nagroda'],[10,'po']],()=>[[A(4)+.2,.1],[w(4,'nagrodę'),3.4],[w(4,'strzela')+.25,5],[B(4),7]],[['strzela','dopamina ↑',CX-170,560,50,{bg:GR}]],{col:0x2fd0b8});
CV2(5,'NAGRODA PRZEWIDZIANA',h=>.8+nz(h,5,.06,.7),10,[[0,'przed'],[5,'nagroda'],[10,'po']],()=>[[A(5)+.1,.1],[B(5),9]],[['zmian','prawie bez zmian',CX+60,440,50]],{col:0xffd23c,hp:{smile:.2}});
CV2(6,'NAGRODY NIE MA',h=>.8-nz(h,5,.6,.7),10,[[0,'przed'],[5,'brak nagrody'],[10,'po']],()=>[[A(6)+.1,.1],[w(6,'spada')+.3,5],[B(6),7]],[['spada','dopamina ↓',CX+60,440,54,RD]],{col:0xff4058,hp:t=>t>w(6,'nie')?{smile:-.5,brow:[.4,-.4]}:{}});
SH(7,CB,'MÓZG LICZY RÓŻNICĘ',[['dostał',gift(),-.95,.95,'co dostał'],['oczekiwał',grp([gift(),0,0,0,.6]),.95,1,'czego oczekiwał']],{ov:(t,S,z)=>big('−',CX,S.at(0,1.4)[1],150,'#fff',pop(t,w(7,'różnicę'))*z)});
SH(8,CV,'DLATEGO TELEFON WCIĄGA',[['telefon',phone(),0,1.1,'następny filmik: ?',{bg:YL}]],{ov:(t,S,z)=>{[-1,1].forEach((s,n)=>big('?',CX+s*230,S.at(0,1.6)[1]+10*Math.sin(t*5+n),130,'#ffd23c',pop(t,w(8,'nigdy')+n*.12)*z))}});
SH(9,CR,'NAJCZĘSTSZY MIT',[['chcieć',phone(),-.95,.9,'chcieć'],['lubić',grp([heart3(),0,.62]),.95,.75,'lubić']],{ov:(t,S,z)=>big('=',CX,S.at(0,1.4)[1],150,'#fff',pop(t,w(9,'samo')-.3)*z)});
SH(10,CG,'TO DWIE RÓŻNE RZECZY',[['',phone(),-.95,.9,'chcieć'],['',grp([heart3(),0,.62]),.95,.75,'lubić']],{ov:(t,S,z)=>{const y=S.at(0,1.4)[1];big('=',CX,y,150,'#fff',z);mark(0,CX,y,130,pop(t,A(10)+.02)*z)}});
SH(11,CO,'DETOKS DOPAMINOWY?',[['detoks',glass(0x9be86a,0),-.8,1.05,'detoks'],['mózg',grp([mesh(brainGeo(),mat(0xf2a3b4,{roughness:.5}),null,.42),0,.5]),.8,1.05,'mózg jej potrzebuje',{bg:GR}]],{ov:(t,S,z)=>{const c=S.at(-.8,1.5);mark(0,c[0],c[1],140,pop(t,w(11,'wypłukać')-.1)*z)}});
SH(12,CG,'CO NAPRAWDĘ POMAGA',[['przerwa',phone(0x556080),-.8,1,'przerwa'],['zmieniasz',day(),.8,1,'nowy nawyk',{bg:GR}]]);
SH(13,CR,'SPOSÓB A',[['telefon',grp([phone(),0,0]),-.8,1,'telefon przy łóżku'],['powiadomienia',bulb(1),.8,1,'ciągłe powiadomienia']],{k:'A',hp:{smile:.3,lid:.35}});
{const ck=clock3();ck.set(6);SH(14,CG,'SPOSÓB B',[['wyłączone',phone(0x556080),-1,.9,'cisza'],['stałe',ck,0,.75,'stałe pory'],['nagroda',gift(),1,.85,'nagroda po pracy']],{k:'B',hp:{smile:.95}})}
QS(15,[['media','jak wpływają na nią media'],['społecznościowe','społecznościowe u ludzi?']],()=>phone());
END(16,'ILE RAZY DZIŚ?','telefon','napisz w komentarzu','Schultz 2016, Berridge i Robinson 2016, Harvard Health 2020',CO);
