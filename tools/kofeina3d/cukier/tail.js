// ================= napisy
const CAP=[];for(const l of TL.lines){let g=[];const fl=()=>{if(g.length)CAP.push({w:g,a:g[0].a,b:g.at(-1).b});g=[]};l.words.forEach((q,i)=>{const len=g.reduce((n,z)=>n+z.w.length+1,0)+q.w.length;if(g.length&&(len>19||g.length>=4))fl();g.push(q);if(/[.?!:,]$/.test(q.w)&&g.length>1)fl()});if(g.length===1&&CAP.length&&CAP.at(-1).b>=l.a&&CAP.at(-1).w.length<4&&CAP.at(-1).w.reduce((n,z)=>n+z.w.length+1,0)+g[0].w.length<22){CAP.at(-1).w.push(g[0]);CAP.at(-1).b=g[0].b}else fl()}
function caps(t){let i=CAP.findIndex((c,i)=>t>=c.a-.06&&t<(CAP[i+1]?Math.min(CAP[i+1].a-.06,c.b+.45):c.b+.6));if(i<0)return;const c=CAP[i];let s=80;x.font=font(s);const tot=()=>c.w.reduce((n,q)=>n+x.measureText(q.w).width,0)+(c.w.length-1)*s*.26;while(tot()>750&&s>50){s-=2;x.font=font(s)}let X=CX-tot()/2;const y=1370,k=lerp(.86,1,back(clamp((t-c.a+.06)/.18)));x.save();x.translate(CX,y);x.scale(k,k);x.translate(-CX,-y);x.textAlign='left';x.textBaseline='middle';x.lineJoin='round';const ws=c.w.map(q=>{const p={q,X,w:x.measureText(q.w).width};X+=p.w+s*.26;return p});x.strokeStyle='rgba(12,6,30,.95)';x.lineWidth=s*.24;x.shadowColor='rgba(0,0,0,.45)';x.shadowBlur=18;x.shadowOffsetY=6;ws.forEach(p=>x.strokeText(p.q.w,p.X,y));x.shadowColor='transparent';ws.forEach(p=>{const on=t>=p.q.a-.04&&t<p.q.b+.03;x.fillStyle=on?'#ffb13c':'#fff';x.fillText(p.q.w,p.X,y)});x.restore()}
// ================= kompozycja
const TR=.17;const vg=(()=>{const c=document.createElement('canvas');c.width=270;c.height=480;const q=c.getContext('2d'),g=q.createRadialGradient(135,220,120,135,230,300);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.42)');q.fillStyle=g;q.fillRect(0,0,270,480);return c})();
function drawScene(S,t){S.up(t);S.s.updateMatrixWorld(true);S.cam.updateMatrixWorld(true);r.render(S.s,S.cam)}
const put=(z,a)=>{x.globalAlpha=a;const w=W*z,h=H*z;x.drawImage(gc,CX-CX*z,CY-CY*z,w,h);x.globalAlpha=1};
window.frame=t=>{let i=SC.length-1;while(i>0&&t<SC[i].from)i--;const S=SC[i],N=SC[i+1];x.setTransform(1,0,0,1,0,0);
 // wejście: zoom w głąb; poprzednia scena rośnie i znika
 const sincе=t-S.from;if(i>0&&sincе<TR){const k=sincе/TR;drawScene(SC[i-1],t);put(1.28+.25*k,1);drawScene(S,t);put(lerp(.94,1,sm(0,1,k))<1?1+.0*k:1,sm(0,1,k))}else{drawScene(S,t);const e=N?sm(N.from-.16,N.from,t):0;put(1+.28*e*e,1)}
 x.drawImage(vg,0,0,W,H);S.ov?.(t);caps(t);return i};
window.total=TL.total;window.CAP=CAP;window.starts=SC.map(s=>s.from);
document.fonts.load('800 80px "Baloo 2"','ąćęłńóśźżABC').then(()=>document.fonts.ready).then(()=>{window.ready=1});
