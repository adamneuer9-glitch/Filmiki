const T0=(i,s,d=-.05)=>w(i,s)+d;
{const q=wheel();HOOK(CR,'JEDNA LICZBA','ZMIENIA DECYZJĘ',[['',q,-.7,.78,0,'przypadek'],['decyzję',price('45%',0xffd23c),.85,.95,0,'twoja decyzja',{bg:YL}]],1,t=>{q.w.rotation.z=3*t})}
{const q=wheel();SH(2,CB,'KOŁO FORTUNY',[['kołem',q,-.7,.85,'ustawione',null,(t,o)=>{o.w.rotation.z=6*Math.min(t-A(2),2.6)}],['10',price('10',0x3a9cff),.45,.7,'',null],['65',price('65',0xff5a6a),1.25,.7,'',null]])}
SH(3,CV,'PYTANIE',[['krajów',globe(),-.75,1.05,'państwa ONZ'],['procent',price('? %',0xffd23c),.8,1.05,'ile z Afryki?',{bg:YL}]]);
BARS(4,'CO ODPOWIADALI?',[['25','po „10”',25,0x3a9cff,-.75],['45','po „65”',45,0xff5a6a,.75]]);
SH(5,CO,'EFEKT KOTWICY',[['koło',wheel(),-.75,.82,'zupełnie bez związku'],['kotwicy',anchor(),.85,.95,'kotwica',{bg:YL}]]);
BRN(6,6,'PIERWSZA LICZBA',[['wbija',6,[0,.25,.6],0xffd23c,'pierwsza liczba',200,-70]],[['odsuwasz',6,[[0,.25,.6],[.2,.05,.62],[.38,-.1,.5]],0x2fffd0]]);
SH(7,CR,'WIDZISZ TO W SKLEPIE',[['przekreślone',price('400',0xffffff,1),-.75,1.1,'kotwica',RD],['200',price('200',0x5fe07a),.8,1.1,'„tanio!”',{bg:GR}]]);
SH(8,CO,'NAJCZĘSTSZY MIT',[['mnie',hbrain(.42),-.75,1,'„na mnie nie działa”'],['działa',anchor(),.9,.9,'a jednak?']]);
SH(9,CB,'DZIAŁA NA KAŻDEGO',[['fachowców',headH(0x6b3d1c),-.75,.95,'fachowcy też'],['sposób',bulb(1),.85,1,'trzeba mieć sposób',{bg:GR}]]);
SH(10,CR,'SPOSÓB A',[['cenę',price('900',0xff5a6a),-.75,1.05,'cena sprzedawcy'],['targowanie',coins(6),.85,1,'i od niej w dół']],{k:'A',hp:{smile:.3,lid:.35}});
SH(11,CG,'SPOSÓB B',[['swoją',sheet(0x3fce62),-.75,1.05,'najpierw twoja cena',{bg:GR}],['cudzą',price('900',0x9a9ab0),.85,.95,'potem cudza']],{k:'B',hp:{smile:.95}});
QS(12,[['kotwica','dlaczego kotwica'],['mocno','trzyma tak mocno?']],()=>anchor());
END(13,'KIEDY OSTATNIO?','przekreślona','przekreślona cena','Tversky i Kahneman 1974, Science',CR);
