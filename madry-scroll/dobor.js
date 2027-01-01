/* Dobór filmów: czyste funkcje bez ekranu, więc da się je testować w Node (test/dobor.test.js).
   S = zapis użytkownika (tylko czytany, nigdy tu niezmieniany), FILMS = lista filmów. */
(root=>{
const DAY=864e5,ALIAS={'zagadki':'zagadka','błędy-myślenia':'myślenie','trądzik':'skóra','uczenie':'nauka','ukryte':'śledztwo'};
const isOn=(S,k,id)=>!!S[k]?.[id]?.on,stars=(S,id)=>S.rate?.[id]?.s||0;
const quizOf=(S,id)=>[0,1,2].map(n=>S.quiz?.[id+'~'+n]).filter(Boolean);
const lastAt=(S,id)=>Math.max(S.seen?.[id]?.t||0,S.w?.[id]?.t||0);
/** ile film był wart dla użytkownika; null = brak sygnału */
function signal(S,id){
  const w=S.w?.[id],s=stars(S,id),q=quizOf(S,id).length,like=isOn(S,'like',id),rep=isOn(S,'rep',id),no=isOn(S,'no',id);
  if(!w&&!s&&!q&&!like&&!rep&&!no)return null;
  // krótkie obejrzenie filmu z serduszkiem to powtórka, a nie zniechęcenie
  const liked=like||rep||s>=4||(w?.n>1&&!!S.seen?.[id]),p=w?(w.p>=.95?2:w.p>=.6?1:liked?0:w.p<.2?-2.5:w.p<.4?-1:0):0;
  return (rep?5:0)+(like?3:0)+(isOn(S,'saved',id)?2:0)+(S.note?.[id]?.x?1:0)+(s?(s-3)*1.5:0)-(no?7:0)+p+q*.4}
/** powody oceny: słaby głos, obraz albo tempo to wina filmu, a nie tematu */
const craft=(S,id)=>{const w=S.rate?.[id]?.w||[];return stars(S,id)>0&&stars(S,id)<3&&w.some(i=>i>=4)&&!w.includes(2)};
const tags=c=>[...new Set((c.g||[]).map(g=>ALIAS[g]||g))];
/** czego się nauczyliśmy: temat, tag i styl, liczone względem średniej użytkownika; stare sygnały słabną */
function learn(S,FILMS,now=Date.now(),skip){
  // kilka filmów przerzuconych jeden po drugim to szukanie albo koniec oglądania, więc każdy z nich mówi mniej
  const fl=FILMS.map(c=>S.w?.[c.id]).filter(w=>w&&w.p<.2).map(w=>w.t),burst=w=>w&&w.p<.2&&fl.some(t=>t!==w.t&&Math.abs(t-w.t)<15000)?.4:1;
  const R=[];for(const c of FILMS){if(c.id===skip)continue;const v=signal(S,c.id);if(v===null)continue;
    const age=(now-Math.max(lastAt(S,c.id),S.like?.[c.id]?.t||0,S.rate?.[c.id]?.t||0))/DAY;R.push([c,Math.max(-5,Math.min(7,v)),Math.max(.3,.5**(age/45))*burst(S.w?.[c.id])])}
  const W=R.reduce((a,r)=>a+r[2],0),mean=R.reduce((a,r)=>a+r[1]*r[2],0)/(W+3),M={t:{},g:{},st:{},n:R.length,mean};
  const add=(m,k,v,w)=>{const o=m[k]??=[0,0];o[0]+=v*w;o[1]+=w};
  for(const [c,v,w] of R){const d=v-mean,k=craft(S,c.id)?.3:1;add(M.t,c.t,d,w*k);for(const g of tags(c))add(M.g,g,d,w*k);add(M.st,c.st||'3d',d,w)}
  return M}
const av=(m,k,pull=2)=>m[k]?m[k][0]/(m[k][1]+pull):0;
function fit(M,c){const G=tags(c);return .8*av(M.t,c.t)+1.2*(G.length?G.reduce((a,g)=>a+av(M.g,g),0)/G.length:0)+.2*av(M.st,c.st||'3d',3)}
/** przewinięty po chwili: nie liczy się jako obejrzany, ale nie jest już „nowy” */
const skips=(S,id)=>S.seen?.[id]||!S.w?.[id]||S.w[id].p>=.35?0:S.w[id].n||1;
const isNew=(S,c,now=Date.now())=>!!c.n&&!S.seen?.[c.id]&&!skips(S,c.id)&&now-new Date(c.n)<7*DAY;
/** następny nieobejrzany film albo null. o: {pool,used,last,i,now,rnd} */
function pickNew(S,FILMS,o){
  const now=o.now||Date.now(),rnd=o.rnd||Math.random,open=o.pool.filter(c=>!S.seen?.[c.id]&&!o.used.has(c.id)&&!isOn(S,'no',c.id));
  // przewinięty raz wraca najwcześniej po 3 dniach i dopiero gdy skończą się świeże; przewinięty dwa razy nie wraca
  let L=open.filter(c=>!skips(S,c.id));
  if(!L.length)L=open.filter(c=>skips(S,c.id)===1&&now-S.w[c.id].t>3*DAY);
  if(!L.length)return null;
  const M=learn(S,FILMS,now),probe=(o.i||0)%5===4&&M.n>5,T=k=>M.t[k]?.[1]||0;
  // co piąty film sprawdza temat, o którym wiemy najmniej, ale nie taki, który wyraźnie nie pasuje
  const score=c=>(probe?3/Math.sqrt(1+T(c.t))+Math.min(0,fit(M,c)):fit(M,c)*1.5)+rnd()*.8+(isNew(S,c,now)?6:0)+(c.st?0:-2)
    -(o.last&&c.t===o.last.t?2.5:0)-(o.last&&(c.st||'3d')===(o.last.st||'3d')?4:0)-(o.last?tags(c).filter(g=>tags(o.last).includes(g)).length*.6:0);
  return L.map(c=>[c,score(c)]).sort((a,b)=>b[1]-a[1])[0][0]}
/** kolejka powtórek, gdy nic nowego nie zostało: najpierw warte powrotu i dawno niewidziane */
function replays(S,o){
  const now=o.now||Date.now(),rnd=o.rnd||Math.random,L=o.pool.filter(c=>S.seen?.[c.id]||o.used.has(c.id)||skips(S,c.id)),
    ok=L.filter(c=>!isOn(S,'no',c.id)&&(!stars(S,c.id)||stars(S,c.id)>2)&&(signal(S,c.id)??0)>-1),age=c=>(now-lastAt(S,c.id))/DAY,today=new Date(now).toISOString().slice(0,10);
  const weak=c=>[0,1,2].filter(n=>{const m=S.mem?.[c.id+'~'+n];return m&&m.s===0&&m.d<=today}).length;
  const score=c=>Math.min(6,signal(S,c.id)??0)+weak(c)*1.5+Math.min(6,age(c)*.4)-(age(c)<3?20:age(c)<7?6:0)+rnd()*2;
  return (ok.length?ok:L).map(c=>[c,score(c)]).sort((a,b)=>b[1]-a[1]).map(x=>x[0])}
/** seria dni z celem; dzisiejszy brak nie liczy się jako przerwa, a jeden opuszczony dzień na 7 jest wybaczany */
function streak(days,today){
  const d0=Date.parse(today+'T00:00Z'),on=i=>!!days[new Date(d0-i*DAY).toISOString().slice(0,10)];
  let n=0,miss=-7;for(let i=on(0)?0:1;;i++){if(on(i))n++;else if(on(i+1)&&i-miss>=7)miss=i;else return n}}
const API={streak,signal,learn,fit,av,skips,isNew,pickNew,replays};
if(typeof module!=='undefined'&&module.exports)module.exports=API;else root.DOBOR=API;
})(typeof window==='undefined'?globalThis:window);
