function sugar0(){const m=mat(0xffffff,{roughness:.5});return G0(mesh(rbox(.42,.42,.42,.04),m,[-.23,.22,0]),mesh(rbox(.42,.42,.42,.04),m,[.23,.22,.05]),mesh(rbox(.42,.42,.42,.04),m,[0,.65,0]))}
function scale2(){return G0(mesh(rbox(1,.2,.7,.07),mat(0xf2f5ff,{roughness:.25,clearcoat:1}),[0,.12,0]),mesh(rbox(.42,.5,.1,.04),mat(0x2c3150),[0,.5,-.25]),mesh(rbox(.32,.16,.02,.01),mat(0x40ff80,{emissive:0x20ff60,emissiveIntensity:.6}),[0,.6,-.19],null,false))}
HOOK(CB,'TEN ZASTRZYK','UDAJE OBIAD',[['zastrzyk',pen(0x3ac8d8),-.75,.88,0,'zastrzyk'],['obiad',dinner(),.75,1,0,'„już jadłeś”',{bg:YL}]],0);
BD(1,'HORMON SYTOŚCI',[0,.7,6.8,.05,.4],[0,.9,7.6,.05,.5],(t,S)=>{S.base(t,{bpm:70,gut:[0,1],ves:sm(w(1,'hormon')-.2,w(1,'hormon')+.6,t)});zap(S,S.o.mgut,t,w(1,'jelita')-.1,0x30d0e0,.6)},[['jelita','jelita',[.2,.1,.4],150,-190],['sytości','GLP-1: „mam dość”',[.2,.3,.4],110,-330,{bg:YL}]]);
SH(2,CV,'CZEMU RAZ W TYGODNIU',[['naturalny',clock3(),-.8,.85,'naturalny: minuty'],['lek',pen(0x3ac8d8),.75,1,'lek: ok. tydzień',{bg:GR}]]);
BRN(3,3,'MÓZG',[['głód',3,[0,-.15,.5],0x3ac8d8,'głód ciszej',200,170]],[]);
BD(4,'ŻOŁĄDEK',[.1,1,6.4,.1,.7],[.1,.95,5.8,.1,.7],(t,S)=>{S.base(t,{bpm:70,st:1,ves:0,fade:.2});zap(S,S.o.mst,t,A(4),0x30c0e0,.5)},[['wolniej','opróżnia się wolniej',[.3,.85,.4],100,-210,{bg:YL}]]);
SH(5,CB,'INSULINA',[['insulinę',tubeT(),-.8,.95,'insulina'],['cukier',sugar0(),.8,.95,'gdy cukier wysoki',{bg:YL}]]);
SH(6,CG,'WYNIK BADANIA',[['większą',pen(0x3ac8d8),-.8,.7],['schudli',scale2(),.8,.8]],{big:['15','średnio −15%',110],sub:[['rok','po 68 tygodniach (STEP 1)',CX,785,42]]});
SH(7,CR,'NAJCZĘSTSZY PROBLEM',[['nudności',headH(0x6b3d1c,-1),-.8,1,'nudności'],['biegunka',toilet(),.8,.95,'biegunka']],{hp:{smile:-.3}});
CV2(8,'PO ODSTAWIENIU',h=>h<68?1.62-1.2*(1-Math.exp(-h/24))/(1-Math.exp(-68/24)):.42+.8*(1-Math.exp(-(h-68)/18))/(1-Math.exp(-52/18)),120,[[0,'start'],[68,'odstawienie'],[120,'+rok']],()=>[[A(8)+.1,1],[w(8,'odstawieniu'),68],[w(8,'wraca'),86],[B(9)-.3,119]],[['waga','waga wraca',CX+40,440,48,RD]],{j:9,col:0x3ac8d8,hp:t=>t>w(8,'wraca')?{smile:-.4}:{}});
SH(10,CO,'CO JESZCZE ZNIKA',[['mięśni',dumb(),-.8,1,'część mięśni',RD],['tłuszcz',donut(),.8,.95,'tłuszcz']],{hp:{smile:-.1}});
SH(11,CR,'SPOSÓB A',[['internetu',phone(),-.8,1,'z internetu'],['podróbka',pen(0x8a8aa0),.8,1,'podróbka?',RD]],{k:'A',hp:{smile:.2,lid:.35}});
SH(12,CG,'SPOSÓB B',[['lekarz',sheet(0x2fb56a),-1,.8,'lekarz, apteka'],['białko',dinner(),.0,.8,'białko'],['trening',dumb(),1.02,.75,'siłownia']],{k:'B',hp:{smile:.95}});
SH(13,CR,'PILNIE DO LEKARZA',[['widzisz',headH(0x6b3d1c,-1),-.8,1,'nagle gorzej widzisz',RD],['brzuch',sheet(0xff4f5a),.8,1,'silny ból brzucha',RD]],{hp:{smile:-.4,lid:0,brow:[.7,-.3]}});
QS(14,[['długo','jak długo go brać'],['dziesiątkach','i co po dziesiątkach lat?']],()=>grp([pen(0x3ac8d8),0,-.1,0,.7]));
END(15,'CO O TYM SĄDZISZ?','napisz','napisz w komentarzu','NEJM 2021 (STEP 1), PMC9542252, EMA, SEMALEAN',CB);
