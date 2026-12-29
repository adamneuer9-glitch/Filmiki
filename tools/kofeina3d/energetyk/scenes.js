HOOK(CG,'ENERGETYK:','6 GODZIN W CIELE',[['energetyka',can(),-.75,1,0,'pijesz'],['godzin',clock3(),.8,.7,0,'co dalej?',{bg:YL}]],0);
BD(1,'0–1 GODZINA',[0,1.1,9,-.05,.8],[0,1,8,0,.7],(t,S)=>{S.base(t,{bpm:80,st:1,gut:[0,1],ves:sm(w(1,'krwi')-.5,w(1,'krwi')+.3,t)})},[['kofeina','kofeina + cukier',[.2,.8,.4],140,-170,{bg:YL}]]);
BRN(2,2,'CO ROBI KOFEINA',[['receptorach',2,[.05,.15,.5],0x5fe07a,'kofeina na miejscu',190,170],['zmęczenia',2,[-.45,.35,.35],0xff5a4a,'„jesteś zmęczony”: stop',330,-60]],[]);
SH(3,CV,'TO NIE JEST ENERGIA',[['energii',batt(0xff5a4a,1),-.8,1,'bateria nadal pusta',RD],['czujesz',hbrain(),.8,1.05,'ale tego nie czujesz']],{hp:{lid:.2}});
BD(4,'SERCE',[.1,1.5,6.8,.05,1.15],[.1,1.45,6,.05,1.15],(t,S)=>{S.base(t,{bpm:110,ves:1,fade:.8})},[['mocniej','pracuje mocniej',[.15,1.45,.4],120,-200,RD]]);
SH(5,CB,'BADANIE Z 2019',[['ludzie',grp([headH(),-.35,0,0,.8],[headH(0x2c2c3c),.4,0,-.1,.8]),-.8,.85,'34 zdrowe osoby'],['litr',grp([can(),-.3,0,0,.95],[can(0x3a8cff),.3,0,.1,.95]),.8,.95,'prawie litr',RD]]);
SH(6,CR,'PO 4 GODZINACH',[['serca',grp([heart3(),0,.62]),-.8,.75,'zapis EKG zmieniony',RD],['godzinach',(k=>(k.set(4),k))(clock3()),.8,.85,'nadal po 4 godzinach']],{hp:{smile:-.3,brow:[.5,-.3]}});
CV2(7,'2–3 GODZINA: CUKIER',h=>.75+(h<.7?.95*Math.sin(h/.7*Math.PI/2):1.45*Math.exp(-((h-.7)**2)/.9)-.5*Math.exp(-((h-2.6)**2)/.5)-.0)*(h<.7?1:.66)+(h<.7?0:-.007),4,[[0,'puszka'],[2.5,'2–3 h'],[4,'4 h']],()=>[[A(7)+.1,.05],[w(7,'spaść'),2.4],[B(7),3.7]],[['zjazd','zjazd',CX+130,440,50,RD]],{col:0xffc23a,hp:t=>t>w(7,'spaść')?{smile:-.4,lid:.4}:{}});

CV2(8,'5 GODZINA: KOFEINA',h=>.12+1.5*Math.pow(.5,h/5),10,[[0,'puszka'],[5,'5 h'],[10,'10 h']],()=>[[A(8)+.1,.05],[w(8,'połowa'),4.6],[B(8),6]],[['połowa','połowa dalej krąży',CX+60,440,46,{bg:YL}]],{col:0x5fe07a});
SH(9,CR,'NAJCZĘSTSZY PROBLEM',[['sen',moon(),-.8,.9,'zły sen'],['energetyk',can(),.8,1,'rano znowu',RD]],{hp:{smile:-.2,lid:.5}});
SH(10,CO,'LIMIT DLA DOROSŁYCH',[['naraz',can(),-.8,.7],['dzień',day(),.8,.75]],{big:['200','200 mg naraz',100],sub:[['400','400 mg kofeiny na dzień',CX,785,44,{bg:YL}]]});
SH(11,CR,'SPOSÓB A',[['dwie',grp([can(),-.28],[can(0x3a8cff),.3,0,.1]),-1,.75,'2 puszki'],['wieczorem',moon(),0,.75,'wieczorem'],['alkohol',beer(),1.02,.75,'alkohol']],{k:'A',hp:{smile:.3,lid:.3}});
SH(12,CG,'SPOSÓB B',[['mała',can(),-1,.65,'mała porcja'],['woda',glass(0x6fd0ff,0),0,.75,'woda'],['drzemka',moon(),1.02,.75,'drzemka']],{k:'B',hp:{smile:.95}});
SH(13,CV,'KTO NIE POWINIEN?',[['osiemnastką',can(),-.8,.9,'zakaz sprzedaży do 18 lat',RD],['serce',grp([heart3(),0,.62]),.85,.7,'chore serce']]);
QS(14,[['serce','jak na serce działa'],['mieszanka','cała mieszanka?']],()=>can());
END(15,'ILE PUSZEK?','tygodniu','napisz w komentarzu','Shah 2019 (JAHA), EFSA 2015, BfR, Infor.pl',CG);
