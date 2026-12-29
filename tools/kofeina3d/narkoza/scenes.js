function scale1(){return G0(mesh(rbox(.95,.75,.2,.08),mat(0x20283a,{roughness:.3,clearcoat:1}),[0,.42,0]),...[-.3,-.2,-.1,0,.1,.2,.3].map((x,i)=>mesh(rbox(.1,.03,.02,.008),mat(0x5fff90,{emissive:0x30ff70,emissiveIntensity:1}),[x,.42+[0,0,.16,-.12,.06,0,0][i],.11],null,false)))}
function cube0(){const m=mat(0xbfeaff,{roughness:.08,clearcoat:1,transparent:true,opacity:.85});return G0(mesh(rbox(.45,.45,.45,.07),m,[-.24,.24,0]),mesh(rbox(.42,.42,.42,.07),m,[.26,.22,.05]),mesh(rbox(.4,.4,.4,.07),m,[0,.66,0]))}
HOOK(CV,'NARKOZA','TO NIE SEN',[['',moon(),-.75,.9,0,'sen'],['ból',syr(),.75,.85,1,'narkoza',{bg:YL}]]);
BD(2,'JAK DZIAŁA',[0,1.5,9.5,-.05,1],[0,2.2,7.4,0,2.1],(t,S)=>{S.base(t,{bpm:62,ves:sm(A(2)+.3,A(2)+1.2,t),fade:.8});zap(S,S.o.mbr,t,w(2,'mózgu')-.2,0x9a7aff,.9)},[['mózgu','mózg',[.1,3.1,.4],190,140,{bg:YL}]]);
BRN(3,4,'MÓZG CICHNIE',[['hamulec',3,[0,.1,.5],0x9a7aff,'hamulec mocniej',200,160],['ból',4,[-.5,.4,.3],0x4fc8ff,'ból: cisza',400,-20],['pamięć',4,[.45,-.1,.4],0x5fe07a,'pamięć: cisza',110,240]],[]);
SH(5,CB,'KTO CIĘ PILNUJE',[['oddechu',grp([cell(0xbfe8ff),0,.55]),-1,.75,'oddech'],['serca',grp([heart3(),0,.62]),0,.65,'serce'],['ciśnienia',scale1(),1.02,.85,'ciśnienie']]);
SH(6,CR,'NAJCZĘSTSZY STRACH',[['obudzę',headH(0x6b3d1c,-1),0,1.15,'„obudzę się w trakcie”',RD]],{hp:{smile:-.4,lid:0,brow:[.8,-.3]}});
SH(7,CG,'JAK CZĘSTO?',[['osoba',headH(),-.8,.7],['badaniu',sheet(0x2fb56a),.8,.75]],{big:['osoba','1 na 19 000',105],sub:[['tysięcy','zgłoszenia w badaniu NAP5',CX,785,42]]});
SH(8,CO,'CO JEST CZĘSTSZE',[['nudności',headH(0x6b3d1c,-1),-.8,1,'nudności'],['dreszcze',cube0(),.8,1,'dreszcze',{bg:'#9fd8ff'}]],{hp:{smile:-.1}});
SH(9,CR,'SPOSÓB A',[['śniadanie',dinner(),-.8,.95,'śniadanie'],['nic',phone(),.8,.95,'nic nie mówisz']],{k:'A',hp:{smile:.4,lid:.3}});
BD(10,'DLACZEGO TO GROŹNE',[0,1.6,7,0,1.2],[0,1.5,6.4,0,1.2],(t,S)=>{S.base(t,{bpm:80,ves:0,st:1,fade:.3});S.o.mlu.opacity=lerp(BS.lu,.75,sm(w(10,'płuc')-.2,w(10,'płuc')+.3,t));S.o.mlu.emissive.set(0xff4020);S.o.mlu.emissiveIntensity=.5*sm(w(10,'płuc')-.2,w(10,'płuc')+.3,t)},[['płuc','jedzenie w płucach',[.4,1.6,.2],120,-190,RD]],{hp:{smile:-.4}});
SH(11,CG,'SPOSÓB B',[['jedzenia',dinner(),-.8,.95,'zwykle 6 h bez jedzenia'],['picia',glass(0x6fd0ff,0),.85,.95,'2 h bez picia']],{k:'B',hp:{smile:.95}});
SH(12,CB,'POWIEDZ LEKARZOWI',[['lekach',pile(),-1,.75,'leki'],['alergiach',flower(),0,.8,'alergie'],['papierosach',cig(),1.02,.75,'alkohol, papierosy']]);
QS(13,[['jak','jak dokładnie'],['świadomość','gaśnie świadomość?']],()=>hbrain());
END(14,'CO PAMIĘTASZ?','pamiętasz','napisz w komentarzu','Nat. Rev. Neurosci. 2008, NAP5 (RCoA), ESA, CAS',CV);
