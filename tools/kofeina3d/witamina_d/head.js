import {token,key,apple,gummy,face,COL,clamp as _c,T,V,Bean,human,molecule,cup,lights,bg,mat,mesh,tube,rbox,glow,field,sdf,shellMat,Flow,rbcGeo,brainGeo,SPH,SPHL,ESO,GUT,VES,clamp,lerp,sm,back,pop,rnd} from './lib.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import TL from './tl.json';
const W=1080,H=1920,CX=500,CY=820,F=30,TAN=Math.tan(Math.PI/12);
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d');document.body.append(cv);
const gc=document.createElement('canvas'),r=new T.WebGLRenderer({canvas:gc,antialias:true,preserveDrawingBuffer:true});r.setSize(W,H,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.toneMapping=T.NeutralToneMapping;r.toneMappingExposure=1.05;
const ENV=new T.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;
const L=[];for(const l of TL.lines)L[l.id]=l;const A=i=>L[i].a,B=i=>L[i].b;
/** czas, w którym pada słowo zaczynające się od s w linii i */
const w=(i,s)=>{const q=L[i].words.find(q=>q.w.toLowerCase().replace(/[„”]/g,'').startsWith(s));if(!q)throw Error('brak slowa '+s+' w '+i);return q.a};
const bl=(t,...c)=>Math.max(0,...c.map(q=>Math.exp(-(((t-q)/.07)**2)))), blink=t=>bl(t%3.7,1.3)+bl(t%5.3,4.1);
const env=t=>{const f=t*30,i=Math.floor(f),e=k=>TL.env[clamp(k,0,TL.env.length-1)]||0;return lerp(e(i),e(i+1),f-i)*.75+(e(i-1)+e(i+2))*.125};
function talk(t){let wide=0;for(const l of TL.lines)if(t>=l.a&&t<=l.b)for(const q of l.words)if(t>=q.a&&t<q.b){const c=(q.s||q.w).toLowerCase(),k=c[Math.min(c.length-1,Math.floor((t-q.a)/(q.b-q.a)*c.length))];wide=/[ouóuwł]/.test(k)?-1:/[eiyę]/.test(k)?.9:.2}const e=env(t);return {open:clamp(e<.05?0:Math.pow(e,.8)*1.05,0,1),wide}}
function mk(c1,c2,c3,lo={}){const s=new T.Scene();s.background=bg(c1,c2,c3);s.environment=ENV;s.environmentIntensity=.42;s.key=lights(s,lo);const cam=new T.PerspectiveCamera(30,W/H,.1,120);cam.setViewOffset(W,H,W/2-CX,H/2-CY,W,H);s.add(cam);return {s,cam}}
const look=(cam,p,q)=>{cam.position.set(...p);cam.up.set(0,1,0);cam.lookAt(...q)};
const BH=2.42;
/** przypina obiekt do ekranu: stopy w (px,py), wysokość hpx */
function pin(o,px,py,hpx,h=BH,d=3){const k=TAN*d/960;o.position.set((px-CX)*k,(CY-py)*k,-d);o.scale.setScalar(hpx*k/h)}
function host(S){const b=new Bean('pill');S.cam.add(b.g);b.g.traverse(o=>{o.castShadow=false;o.receiveShadow=false});return b}
const floor=(S,y=0,o=.35)=>{const m=new T.Mesh(new T.PlaneGeometry(60,60).rotateX(-Math.PI/2),new T.ShadowMaterial({opacity:o}));m.position.y=y;m.receiveShadow=true;S.s.add(m)};
const mix=(ks,t)=>{ // klatki kluczowe [t,[...]]
  if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<ks[i][0]){const k=sm(ks[i-1][0],ks[i][0],t);return ks[i-1][1].map((v,j)=>lerp(v,ks[i][1][j],k))}return ks.at(-1)[1]};
// ---------- nakładki 2D
const font=(s,k=800)=>`${k} ${s}px "Baloo 2"`;
function chip(t,cx,cy,s=44,{bg='#fff',fg='#1b1230',a=1,k=1,strike=0,pad=26}={}){if(a<=0||k<=.02)return;x.save();x.globalAlpha=a;x.translate(cx,cy);x.scale(k,k);x.font=font(s);const wd=x.measureText(t).width+pad*2,h=s*1.42;x.shadowColor='rgba(0,0,0,.35)';x.shadowBlur=22;x.shadowOffsetY=8;x.fillStyle=bg;x.beginPath();x.roundRect(-wd/2,-h/2,wd,h,h/2);x.fill();x.shadowColor='transparent';x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';x.fillText(t,0,s*.09);if(strike>0){x.strokeStyle='#ff2d46';x.lineWidth=13;x.lineCap='round';x.beginPath();x.moveTo(-wd/2-6,h*.32);x.lineTo(-wd/2-6+(wd+12)*strike,h*.32-h*.64*strike);x.stroke()}x.restore()}
const P=(p,S,o)=>{const v=V(...p);if(o)o.localToWorld(v);v.project(S.cam);return [(v.x+1)/2*W,(1-v.y)/2*H]};
function tag(t,S,o,p,dx,dy,a,o2={}){if(a<=.02)return;const [u,v]=P(p,S,o),k=back(clamp(a));x.save();x.globalAlpha=clamp(a*2);x.strokeStyle='#fff';x.lineWidth=5;x.beginPath();x.moveTo(u,v);const ex=clamp(u+dx*k,230,760);x.lineTo(ex,v+dy*k);x.stroke();x.fillStyle='#fff';x.beginPath();x.arc(u,v,10,0,7);x.fill();x.restore();chip(t,clamp(u+dx*k,230,760),v+dy*k,42,{k,...o2})}
const vis=(t,a,b=1e9,d=.35)=>Math.min(sm(a,a+d,t),1-sm(b-.2,b,t));
function big(t,cx,cy,s,c='#fff',k=1,al=1){if(k<=.02||al<=0)return;x.save();x.globalAlpha=al;x.translate(cx,cy);x.scale(k,k);x.font=font(s);x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.strokeStyle='rgba(12,6,30,.92)';x.lineWidth=s*.2;x.strokeText(t,0,0);x.fillStyle=c;x.fillText(t,0,0);x.restore()}
function step(t,n,name,a,b){const k=vis(t,a,b);if(k<=0)return;x.save();x.globalAlpha=k;x.font=font(46);const tw=x.measureText(name).width,wd=tw+118,X=CX-wd/2,Y=262;x.translate(0,(1-k)*-40);x.fillStyle='rgba(10,6,28,.62)';x.beginPath();x.roundRect(X,Y,wd,78,39);x.fill();x.fillStyle='#ff9a2c';x.beginPath();x.arc(X+39,Y+39,31,0,7);x.fill();x.fillStyle='#1b1230';x.textAlign='center';x.textBaseline='middle';x.font=font(n>9?38:46);x.fillText(n,X+39,Y+43);x.font=font(46);x.fillStyle='#fff';x.textAlign='left';x.fillText(name,X+84,Y+43);x.restore()}

function formula(cx,cy,k){if(k<=.02)return;x.save();x.translate(cx,cy);x.scale(k,k);x.textBaseline='middle';x.textAlign='left';const p=[['C',0],['8',1],['H',0],['10',1],['N',0],['4',1],['O',0],['2',1]],f=q=>font(q?36:58);let W0=0;for(const q of p){x.font=f(q[1]);W0+=x.measureText(q[0]).width+2}x.lineJoin='round';x.strokeStyle='rgba(12,6,30,.92)';x.lineWidth=13;for(const ps of[0,1]){let X=-W0/2;for(const q of p){x.font=f(q[1]);if(ps){x.fillStyle='#fff';x.fillText(q[0],X,q[1]*16)}else x.strokeText(q[0],X,q[1]*16);X+=x.measureText(q[0]).width+2}}x.restore()}
const SC=[]; const add=(from,S)=>{S.from=from;SC.push(S)};
