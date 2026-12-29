const T0=(i,s,d=-.05)=>w(i,s)+d;
HOOK(CB,'BEZ EINSTEINA','GPS BY SIĘ GUBIŁ',[['',phone(0x5fe07a),-.75,1,0,'GPS'],['złą',sat(),.8,.85,0,'satelita',{bg:YL}]]);
SH(2,CV,'JAK DZIAŁA GPS?',[['telefon',phone(0x5fe07a),-1.05,.95,'odbiera'],['satelitów',sat(),.05,.62,'kilka satelitów'],['godzina',clk(3),1.1,.62,'„u mnie jest…”',{bg:YL}]]);
SH(3,CB,'LICZY SIĘ OPÓŹNIENIE',[['opóźnienia',clk(1),-.8,.85,'opóźnienie'],['odległość',sat(),.8,.85,'odległość',{bg:GR}]]);
{const a=clock3(),b=clock3();SH(4,CO,'CZAS PŁYNIE INACZEJ',[['zegary',a,-.8,.9,'na Ziemi','',(t,o)=>o.set(.02+(t-A(4))*.6)],['czas',b,.8,.9,'na satelicie',{bg:YL},(t,o)=>o.set(.02+(t-A(4))*1.1)]])}
{const c=clock3();SH(5,CR,'RUCH SPOWALNIA CZAS',[['satelita',sat(),-.8,.85,'pędzi'],['zegar',c,.85,.8,'−7 mikrosekund',RD,(t,o)=>o.set(1+.25*(t-A(5)))]])}
{const c=clock3();SH(6,CG,'SŁABSZA GRAWITACJA',[['ziemią',globe(),-.8,1,'Ziemia'],['szybciej',c,.85,.8,'+45 mikrosekund',{bg:GR},(t,o)=>o.set(1+1.2*(t-A(6)))]])}
SH(7,CB,'WYNIK',[['mikrosekund',clk(4),0,.68,'każdej doby']],{big:['38','+38 µs']});
SH(8,CR,'BEZ POPRAWKI',[['poprawki',phone(0xff4058),-.8,1,'mapa kłamie'],['10',car(),.8,.95,'+10 km błędu dziennie',RD]],{hp:{smile:-.1}});
SH(9,CO,'NAJCZĘSTSZY MIT',[['teoria',book(0,0x8a5cff),-.75,1.05,'teoria względności'],['przydaje',clk(5),.85,.8,'„do niczego”']]);
SH(10,CG,'MASZ JĄ W KIESZENI',[['kieszeni',phone(0x5fe07a),-.7,1.1,'w telefonie'],['mapę',globe(),.8,1,'mapa',{bg:GR}]],{hp:{smile:.95}});
SH(11,CV,'CZY SATELITA ŚLEDZI?',[['satelita',sat(),-.8,.85,'tylko nadaje'],['pozycję',phone(0x3a9cff),.8,1,'telefon liczy',{bg:GR}]]);
QS(12,[['grawitacji','grawitacja'],['najmniejszych','+ świat cząstek']],()=>globe());
END(13,'SZYBCIEJ CZY WOLNIEJ?','satelicie','czas na satelicie','Ohio State University: GPS and Relativity',CB);
