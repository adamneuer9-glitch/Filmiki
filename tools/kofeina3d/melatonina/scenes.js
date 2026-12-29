HOOK(['#4a56b8','#1c2468','#060a26'],'MELATONINA TO NIE','TABLETKA NASENNA',[['',tabS(),-.7,.95],['hormonem',moon(),.75,.88]].map(d=>d[0]==='hormonem'?['hormon',...d.slice(1),1,'hormon nocy',{bg:YL}]:d));
BRN(2,2,'GDY ROBI SIĘ CIEMNO',[['szyszynka',2,[0,-.1,-.15],0xffe060,'szyszynka',200,-190]],[['wypuszczać',2,[[0,-.1,-.15],[.1,-.5,0],[.05,-1.0,.1],[.05,-1.6,.1]],0xb8a8ff]],{hp:t=>({lid:.35,smile:.5})});
BD(3,'SYGNAŁ: NOC',[0,1.3,13,-.1,.6],[.1,1.3,14.2,-.1,.6],(t,S)=>S.base(t,{bpm:58,ves:sm(A(3),A(3)+1,t),fade:.9}),[],{hp:t=>({lid:lerp(.1,.7,sm(w(3,'robisz')-.2,w(3,'senny'),t)),smile:.5}),ov:(t,S,z)=>chip('robisz się senny',640,1170,46,{k:pop(t,w(3,'senny')-.1)*z,bg:'#c8bcff'})});
SH(4,CR,'ŚWIATŁO PSUJE SYGNAŁ',[['jasne',bulb(1),-.75,1.05,'jasne światło'],['wieczorem',phone(0x8fc8ff),.75,1.05,'ekran wieczorem']],{hp:{smile:-.2,brow:[.4,-.2]}});
SH(5,CB,'CO ROBI TABLETKA',[['',tabS(),-.95,.8,'melatonina'],['zegar',clock3(),.55,1.1,'zegar w mózgu',{bg:YL}]]);
SH(6,CO,'ILE NAPRAWDĘ DAJE?',[['',moon(),-1,.7],['siedem',clock3(),1,.62]].map(d=>[d[0]&&'7',...d.slice(1)]),{big:['7','7 minut',140],sub:[['szybciej','średnio szybciej zasypiasz',CX,785,42]]});
SH(7,CR,'NAJCZĘSTSZY PROBLEM',[['bierzesz',tabS(),-.75,.95,'tabletka'],['tuż',moon(),.75,.95,'tuż przed snem',RD]],{hp:{smile:-.2,brow:[.4,-.2]},ov:(t,S,z)=>{const c=S.at(.0,1.5);mark(0,c[0],c[1],130,pop(t,w(7,'cud')-.1)*z)}});
{const ck=clock3();ck.set(3);SH(8,CG,'LEPSZY MOMENT',[['nowsza',sheet(0x2fb56a),-.95,.85,'analiza 2024'],['kilka',ck,.6,1.05,'kilka godzin wcześniej',{bg:GR}]])}
SH(9,CV,'PROBLEM 2: JAKOŚĆ',[['usa',grp([gummy(0xff4f7a),0,.55]),-1.05,.55],['usa',grp([gummy(0xffb52e),0,.55]),0,.55],['usa',grp([gummy(0x5fd060),0,.55]),1.05,.55]].map(d=>['żelków',...d.slice(1)]),{big:['25','25 żelków',110]});
SH(10,CR,'PROBLEM 2: JAKOŚĆ',[['',grp([gummy(0xff4f7a),0,.55]),-1.05,.55],['',grp([gummy(0xffb52e),0,.55]),0,.55],['',grp([gummy(0x5fd060),0,.55]),1.05,.55]],{big:['22','22 z 25',120],hp:{smile:-.3,brow:[.4,-.2]},sub:[['etykiecie','inna dawka niż na etykiecie',CX,553,38,RD],['jeden','1 bez melatoniny',CX,785,42]]});
SH(11,CR,'SPOSÓB A',[['telefon',phone(),-1,.95,'telefon w łóżku'],['mocne',bulb(1),0,.95,'mocne światło'],['coraz',pile(),1.02,.75,'większa dawka']],{k:'A',hp:{smile:.4,lid:.35}});
{const ck=clock3();ck.set(10);SH(12,CG,'SPOSÓB B',[['ciemno',moon(),-1,.9,'ciemno'],['stała',ck,0,.75,'stała pora'],['mała',tabS(),1,.75,'mała dawka']],{k:'B',hp:{smile:.95}})}
SH(13,CB,'KIEDY PRZYDAJE SIĘ NAJBARDZIEJ',[['strefy',globe(),-.75,1.05,'zmiana strefy'],['rozregulowanym',clock3(),.75,.9,'rozregulowany zegar']]);
QS(14,[['latami','co po latach brania?'],['dzieci','co u dzieci?']],moon);
SH(15,CO,'NIE ŚPISZ OD TYGODNI?',[['tygodni',day(),-.8,1,'tygodnie bez snu'],['lekarzem',sheet(0xff4f5a),.8,1,'idź do lekarza',{bg:GR}]]);
END(16,'ODKŁADASZ TELEFON?','telefon','napisz, o której','J. Pineal Res. 2024, PLOS One 2013, JAMA 2023, Cochrane, NCCIH');
