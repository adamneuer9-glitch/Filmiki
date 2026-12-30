/* kit2: film jako obiekt D (tło, krój, kolory, sceny); t = czas filmu, u = czas sceny */
let D,t=0,u=0;
const X=(s,Y,p,c=D.c,o={})=>T(s,o.x??540,Y,p,o.f||D.f,c,{mw:860,w:D.w||'',...D.o,...o});
const Wd=(w,n=0,d=.15)=>B(t,at(w,n)-d,.35),Fa=(w,n=0,d=.15)=>E(t,at(w,n)-d,.25);
const I=(n,X0,Y,s,f=D.c,h=D.b,o={})=>ic(n,X0,Y,s,{f,h,k:D.k,w:D.kw||8,...o});
const BX=(X0,Y,w,h,c=D.b,r=D.r??20)=>{x.save();if(D.sh){x.shadowColor=D.sh[0];x.shadowBlur=D.sh[1];x.shadowOffsetY=D.sh[2];x.shadowOffsetX=D.sh[3]||0}RR(X0-w/2,Y-h/2,w,h,r,c);x.restore();if(D.k){x.strokeStyle=D.k;x.lineWidth=D.kw||8;x.beginPath();x.roundRect(X0-w/2,Y-h/2,w,h,r);x.stroke()}};
const ST=(s,Y,p,w,n=0,c=D.h,bg)=>{const k=O(t,at(w,n)-.12,.22);if(k<=0)return;x.save();x.translate(540,Y);x.rotate(-.12);const z=lerp(2.2,1,k);x.scale(z,z);x.globalAlpha*=k;F(p,D.f,D.w||'');const m=min(800,x.measureText(s).width);x.beginPath();x.roundRect(-m/2-40,-p*.72,m+80,p*1.44,14);if(bg){x.fillStyle=bg;x.fill()}x.strokeStyle=c;x.lineWidth=12;x.stroke();T(s,0,4,p,D.f,c,{w:D.w||'',mw:800});x.restore()};
/** lista: [słowo, tekst, ikona, nr wystąpienia] */
const LI=(a,Y0=470,dy=230,p=100,c=D.c,c2=D.h)=>a.forEach(([w,s,i,n=0],j)=>{const k=O(t,at(w,n)-.2,.3);if(k<=0)return;x.save();x.globalAlpha*=k;x.translate((1-k)*-120,0);if(i)I(i,215,Y0+j*dy,.85,c2,D.b);X(s,Y0+j*dy,p,c,{x:i?345:130,al:'left',mw:i?620:830});x.restore()});
const CN=(w,v,n=0,d=.7)=>round(v*E(t,at(w,n)-.35,d));const sp=v=>String(v).replace(/\B(?=(\d{3})+$)/g,' ');
const GD=(n,cols,i,s,fn,Y0=380,g=100,gy=g)=>{for(let j=0;j<n;j++)I(i,540+((j%cols)-(cols-1)/2)*g,Y0+floor(j/cols)*gy,s*B(u,.05+j*.6/n,.25),fn(j))};
const CH=(s,X0,Y,w,c,tc,side=1,p=64)=>{const q=s.split('|'),h=q.length*p*1.25+70;x.save();if(D.sh){x.shadowColor=D.sh[0];x.shadowBlur=D.sh[1];x.shadowOffsetY=D.sh[2]}x.fillStyle=c;x.beginPath();x.roundRect(X0-w/2,Y-h/2,w,h,44);x.fill();x.shadowColor='transparent';x.beginPath();x.moveTo(X0+side*(w/2-110),Y+h/2-5);x.lineTo(X0+side*(w/2-30),Y+h/2+50);x.lineTo(X0+side*(w/2-45),Y+h/2-30);x.fill();x.restore();q.forEach((l,i)=>X(l,Y+(i-(q.length-1)/2)*p*1.25+4,p,tc,{x:X0,mw:w-70,st:undefined}))};
const LN=(p,c,w,k=1)=>line(p,c,w,k),sk=(a,b)=>X(a,1120,b||150);
async function init(){for(const [n,p,w] of D.fonts)await font(n,p,w)}
function draw(t0){t=t0;x.textAlign='center';D.bg();let k=0;D.sc.forEach((s,i)=>{if(t>=S0(s[0])-.08)k=i});const tr=Array.isArray(D.tr)?D.tr[k%D.tr.length]:D.tr;go(D.sc.map(([i,f])=>[i,q=>{u=q;f()}]),t,tr);D.fg&&D.fg();say(t,{f:D.f,w:D.w||'',px:58,c:D.c,dim:D.dm,hi:D.h,...D.cap});D.gr!==0&&grain(D.gr||.07)}
