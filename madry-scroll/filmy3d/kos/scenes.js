const T0=(i,s,d=-.05)=>w(i,s)+d;
HOOK(CR,'PUŁAPKA UTOPIONYCH','KOSZTÓW',[['',seat(),-.75,.88,0,'nudny film'],['bilet',ticket(),.8,1.05,1,'ale zapłacone!',{bg:YL}]]);
{const c=clock3();SH(2,CB,'CO NAPRAWDĘ TRACISZ',[['bilet',ticket(),-.8,1.05,'przepadło'],['tracisz',c,.85,.95,'jeszcze 2 godziny',RD,(t,o)=>c.set(.01+2*sm(T0(2,'tracisz'),T0(2,'godziny'),t))]],{ov:(t,S,z)=>{const p=S.at(-.8,1.45);mark(0,p[0],p[1],130,pop(t,T0(2,'przepadły'))*z)}})}
SH(3,CV,'BADANIE Z NARTAMI',[['dwa',mount(),-.75,1.05,'wyjazd 1'],['opłacone',mount(0x3a8a9a),.75,1.05,'wyjazd 2']],{ov:(t,S,z)=>chip('ten sam weekend',CX,430,50,{k:pop(t,T0(3,'sam'))*z,bg:YL})});
SH(4,CB,'KTÓRY WYBIERASZ?',[['sto',mount(),-.75,1.05,'100 $'],['pięćdziesiąt',mount(0x3a8a9a),.75,1.05,'50 $']],{ov:(t,S,z)=>chip('fajniejszy',S.at(.75,0)[0],430,50,{k:pop(t,T0(4,'lepiej'))*z,bg:GR})});
SH(5,CR,'PONAD POŁOWA',[['droższy',mount(),-.7,1.15,'100 $',RD],['gorszy',coins(6),.85,.95,'„bo droższy”']],{hp:{smile:.1}});
SH(6,CO,'DLACZEGO?',[['rezygnacja',grp([pg(),0,.42]),-.75,1.5,'to boli'],['przyznanie',sheet(0xff4058),.85,1,'„pomyliłem się”']],{hp:{smile:-.3,brow:[.5,-.3]}});
SH(7,CB,'TAK SAMO W BIZNESIE',[['towar',grp([carton(),-.34],[carton(0xc98a48),.33,0,.05],[carton(0xe0ac6a),0,.58]),-.7,.95,'towar leży'],['tyle',coins(6),.9,1,'„tyle kosztował”',{bg:YL}]]);
SH(8,CR,'NAJCZĘSTSZY MIT',[['wydałem',coins(7),-.75,1,'dużo wydane'],['przestać',car(),.75,.9,'więc jadę dalej?']]);
SH(9,CG,'CO SIĘ LICZY',[['wydane',coins(4,0x9a9ab0),-.8,1,'to nie wróci'],['liczy',bulb(1),.8,1.05,'co przed tobą',{bg:GR}]],{ov:(t,S,z)=>{const p=S.at(-.8,1.4);mark(0,p[0],p[1],130,pop(t,T0(9,'wróci'))*z)}});
SH(10,CR,'SPOSÓB A',[['dokładasz',coins(8),-.75,1,'kolejne pieniądze'],['ratować',coins(3,0x9a9ab0),.85,1,'poprzednie']],{k:'A',hp:{smile:.3,lid:.35}});
SH(11,CG,'SPOSÓB B',[['pytasz',sheet(0x3a78ff),-.75,1.05,'„dziś od zera?”'],['kończysz',day(),.85,1,'nie = koniec',{bg:GR}]],{k:'B',hp:{smile:.95}});
SH(12,CB,'KIEDY GRAĆ DALEJ',[['zysk',coins(8),-.7,1.05,'dalszy zysk',{bg:GR}],['koszt',coins(3,0xff6a5a),.85,1,'dalszy koszt']],{ov:(t,S,z)=>big('>',CX,S.at(0,1.5)[1],160,'#fff',pop(t,T0(12,'większy'))*z)});
QS(13,[['jedni','dlaczego jednych'],['częściej','łapie częściej?']],()=>coins(5));
END(14,'CO TY TRZYMASZ?','kosztowało','tylko dlatego, że drogo?','Arkes i Blumer 1985',CO);
