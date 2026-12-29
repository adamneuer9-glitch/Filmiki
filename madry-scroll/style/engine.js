import * as d3 from 'd3-geo';import {feature} from 'topojson-client';
const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;document.body.append(cv);
const x=cv.getContext('2d'),TAU=Math.PI*2,{sin,cos,PI,min,max,abs,floor,round,hypot,pow}=Math;
const cl=(v,a=0,b=1)=>min(b,max(a,v)),lerp=(a,b,k)=>a+(b-a)*k;
const E=(t,a,d=.5)=>{const k=cl((t-a)/d);return k*k*(3-2*k)},O=(t,a,d=.4)=>1-pow(1-cl((t-a)/d),3);
const B=(t,a,d=.45)=>{const k=cl((t-a)/d);if(k<=0)return 0;const c=1.9;return 1+(c+1)*pow(k-1,3)+c*pow(k-1,2)};
const rnd=s=>{const v=sin(s*127.1+311.7)*43758.5453;return v-floor(v)};
let TL;const N=s=>s.toLowerCase().replace(/[^0-9a-ząćęłńóśźż]/g,'');
const at=(w,n=0)=>{let c=0;for(const q of TL.words)if(N(q.w)===N(w)&&c++===n)return q.a;throw Error('brak słowa '+w+' '+n)};
const sent=[];function mkS(){let c=[];for(const q of TL.words){c.push(q);if(/[.?!:]$/.test(q.w)){sent.push(c);c=[]}}if(c.length)sent.push(c)}
const cur=t=>{let r=null;for(const s of sent)if(s[0].a-.08<=t)r=s;return r};
const F=(px,f,w='')=>x.font=`${w} ${px}px ${f}`;
function T(s,X,Y,px,f,c,{al='center',w='',a=1,st,sw=10,rot=0,sc=1,mw}={}){if(a<=0||sc<=0)return;x.save();x.globalAlpha*=a;x.translate(X,Y);x.rotate(rot);x.scale(sc,sc);x.textAlign=al;x.textBaseline='middle';F(px,f,w);
 if(mw){const m=x.measureText(s).width;if(m>mw)F(px*mw/m,f,w)}if(st){x.lineJoin='round';x.lineWidth=sw;x.strokeStyle=st;x.strokeText(s,0,0)}x.fillStyle=c;x.fillText(s,0,0);x.restore()}
function wrap(s,w){const o=[];let l='';for(const q of s.split(' ')){const n=l?l+' '+q:q;if(x.measureText(n).width>w&&l){o.push(l);l=q}else l=n}o.push(l);return o}
const RR=(X,Y,w,h,r,c)=>{x.beginPath();x.roundRect(X,Y,w,h,r);if(c){x.fillStyle=c;x.fill()}};
const line=(p,c,w,k=1)=>{let L=0,s=[];for(let i=1;i<p.length;i++){const d=hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);s.push(d);L+=d}let r=L*k;x.beginPath();x.moveTo(...p[0]);let e=p[0];for(let i=1;i<p.length&&r>0;i++){const q=min(1,r/(s[i-1]||1));e=[lerp(p[i-1][0],p[i][0],q),lerp(p[i-1][1],p[i][1],q)];x.lineTo(...e);r-=s[i-1]}x.strokeStyle=c;x.lineWidth=w;x.lineCap=x.lineJoin='round';x.stroke();return e};
const img=u=>new Promise((r,j)=>{const i=new Image;i.onload=()=>r(i);i.onerror=j;i.src=u});
const M='node_modules/@fontsource/';
async function font(n,p,w){for(const s of ['latin','latin-ext']){const f=new FontFace(n,`url(${M}${p}/files/${p}-${s}-${w}-normal.woff2)`,{weight:w,unicodeRange:s==='latin'?'U+0000-00FF,U+2000-206F,U+2212,U+D7':'U+0100-02FF'});await f.load();document.fonts.add(f)}}
const S0=i=>sent[i][0].a;
/** sceny: [nr zdania, funkcja(czas od początku sceny, czas)] */
function play(sc,t){let k=0;for(let i=0;i<sc.length;i++)if(t>=S0(sc[i][0])-.08)k=i;const a=sc[k][0]?S0(sc[k][0])-.08:0;sc[k][1](t-a,t);return t-a}
/** napisy: całe zdanie, słowa pojawiają się z głosem */
function cap(t,{Y=1440,px=54,f,c='#fff',dim,w='',mw=860,box,pad=26,lh=1.25,st,sw=12}){const s=cur(t);if(!s)return;F(px,f,w);const q=wrap(s.map(z=>z.w).join(' '),mw);let i=0;q.forEach((l,j)=>{F(px,f,w);const ws=l.split(' '),W=x.measureText(l).width,y=Y+(j-(q.length-1)/2)*px*lh;if(box){x.fillStyle=box;x.fillRect(540-W/2-pad,y-px*.62,W+2*pad,px*1.26)}let X=540-W/2;for(const z of ws){const on=t>=s[i].a-.05;i++;if(on||dim)T(z,X,y,px,f,on?c:dim,{al:'left',w,st:on?st:undefined,sw});F(px,f,w);X+=x.measureText(z+' ').width}})}
