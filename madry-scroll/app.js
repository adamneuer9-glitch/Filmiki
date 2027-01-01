{
const $=i=>document.getElementById(i),feed=$('feed'),KEY='madry-scroll-v1',VK='madry-scroll-glos',BK=KEY+'-kopia';
const TOPICS={psychologia:'Psychologia',biznes:'Biznes',historia:'Historia',nauka:'Nauka',zdrowie:'Zdrowie',ai:'AI',drogi:'Drogi',ukryte:'Ukrywane',testy:'W testach'};
const LIMITS=[0,5,10,20],STEPS=[1,3,7,21,60],MAPS=['seen','saved','quiz','mem','rate','like','rep','note','no','w','days'],GOAL=3;
const WHY=['Dobrze wytłumaczone','Zaskakujące','Nudne','Za trudne','Za szybko','Słaby głos','Słaby obraz'];
const day=(add=0)=>{const d=new Date();d.setDate(d.getDate()+add);return [d.getFullYear(),d.getMonth()+1,d.getDate()].map(n=>String(n).padStart(2,'0')).join('-')};
for(const c of CARDS)c.qs=[[c.q,c.o,c.k,c.p]];
const ALL=[...FILMS,...CARDS],by=k=>{const id=k.split('~')[0];return ALL.find(c=>c.id===id)};
const pool=()=>(S.prefs.cards?ALL:FILMS).filter(c=>S.prefs.topics.includes(c.t)&&(c.st||!c.f||S.prefs.old!==false));
const fresh=()=>({epoch:0,seen:{},saved:{},quiz:{},mem:{},rate:{},like:{},rep:{},note:{},no:{},w:{},days:{},prefs:{t:0,v:5,limit:0,cards:false,topics:Object.keys(TOPICS)}});
let S=fresh(),res=null;
try{S=Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch{}
// starsze ustawienia: dochodzą nowe tematy, dawny limit znika (można go znów włączyć)
// poza Claude (własna strona, testy) filmy leżą w folderze v
const OWN=/github\.io$|^localhost$|^127\./.test(location.hostname);
const url=f=>!OWN&&FILMS.find(c=>c.f===f)?.u||'v/'+f+'.mp4';
const up=p=>!p?.t?fresh().prefs:p.v>=5?p:p.v===4?{...p,v:5,topics:[...new Set([...p.topics,'ukryte','testy'])]}:{...p,v:5,cards:!!(p.v&&p.cards),limit:p.v>=3?p.limit:0,topics:[...new Set([...p.topics,...(p.v?[]:['zdrowie']),'ai','drogi','ukryte','testy'])]};
S.prefs=up(S.prefs);
// Łączenie zapisów z dwóch urządzeń: przy każdym wpisie wygrywa nowszy
function merge(a,b){
  const e=Math.max(a.epoch||0,b.epoch||0),o={epoch:e,prefs:(b.prefs?.t||0)>(a.prefs?.t||0)?up(b.prefs):a.prefs};
  for(const k of MAPS){o[k]={};for(const src of [a[k]||{},b[k]||{}])for(const id in src)
    if((k==='days'||by(id))&&(src[id].t>e||e&&src[id].k===e)&&(!o[k][id]||src[id].t>o[k][id].t))o[k][id]=src[id]}
  return o}
const newer=(a,b)=>(a.epoch||0)>(b.epoch||0)||(a.prefs.t||0)>(b.prefs?.t||0)||MAPS.some(k=>Object.keys(a[k]||{}).some(id=>a[k][id].t>(b[k]?.[id]?.t||0)));

let ref=null,ready=false,busy=false,dirty=false,fail=false,rt;
async function push(){
  if(!ref||!ready)return;
  if(busy){dirty=true;return}
  busy=true;
  try{await ref.set(JSON.parse(JSON.stringify(S)));sync(true);fail=false}catch{sync(false);fail=true;clearTimeout(rt);rt=setTimeout(push,15000)}
  busy=false;if(dirty){dirty=false;push()}}
let pt;function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}clearTimeout(pt);pt=setTimeout(()=>{pt=0;push()},600)}
// zamykasz apkę zaraz po kliknięciu: zapis nie czeka; po powrocie internetu próbuje ponownie
const flush=()=>{if(pt){clearTimeout(pt);pt=0;push()}};
addEventListener('pagehide',flush);addEventListener('online',()=>{if(fail)push()});
const sync=ok=>$('sync').textContent=ok?'Postępy i oceny zapisują się na Twoim koncie, więc widać je też na innym urządzeniu.':'Postępy i oceny są teraz zapisane tylko w tej przeglądarce.';

// ---------- pytania i pamięć: każda odpowiedź ustawia termin powtórki
const keyOf=(c,n)=>c.id+'~'+n,isSaved=id=>!!S.saved[id]?.on,stars=id=>S.rate[id]?.s||0;
function grade(k,ok){const m=S.mem[k],s=ok?Math.min(STEPS.length-1,m&&m.d<=day()?m.s+1:m?m.s:0):0;
  // poprawna odpowiedź przed terminem nie przyspiesza powtórek
  if(!(ok&&m&&m.d>day()))S.mem[k]={s,d:day(STEPS[s]),n:(m?.n||0)+1,t:Date.now()};
  S.quiz[k+'']={ok:ok?1:0,d:day(),t:Date.now()};save();goal();return S.mem[k]}
const dueKeys=()=>Object.keys(S.mem).filter(k=>by(k)?.qs[+k.split('~')[1]]&&S.mem[k].d<=day()).sort((a,b)=>S.mem[a].d<S.mem[b].d?-1:S.mem[a].d>S.mem[b].d?1:a.split('~')[1]-b.split('~')[1]);
const when=d=>{const n=Math.round((new Date(d+'T12:00')-new Date(day()+'T12:00'))/864e5);return n<=1?'jutro':`za ${n} dni`};
const mix=n=>{const a=[0,1,2].slice(0,n);for(let i=n-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
/** jedno pytanie; st={k,ord,i} */
const newQ=k=>({k,ord:mix(by(k).qs[+k.split('~')[1]][1].length),i:null});
const qHtml=(st,head,foot)=>{const [q,o,ok,why]=by(st.k).qs[+st.k.split('~')[1]],a=st.i!==null;
  return `<div class="kind">${head}</div><h2>${q}</h2><div class="opts">${st.ord.map(i=>`<button data-opt="${i}" ${a?'disabled':''} class="${a?(i===ok?'ok':i===st.i?'bad':''):''}">${o[i]}</button>`).join('')}</div><p aria-live="polite">${a?`<b>${st.i===ok?'Dobrze.':'Nie tym razem.'}</b> ${why} Wróci ${when(S.mem[st.k].d)}.`:'Odpowiedz z pamięci.'}</p>${foot(a)}`};
const answer=(st,i)=>{st.i=i;const ok=i===by(st.k).qs[+st.k.split('~')[1]][2];grade(st.k,ok);return ok};

// ---------- cel dnia: 3 różne pytania; seria liczy dni z celem i wybacza jeden opuszczony dzień w tygodniu
const goalOn=()=>S.prefs.goal!==false,doneToday=()=>Object.entries(S.quiz).filter(([k,x])=>x.d===day()&&k.includes('~')).length;
/** dni z celem odczytane ze starszych odpowiedzi */
function pastDays(){const D={};for(const k in S.quiz){const x=S.quiz[k];if(k.includes('~')&&x.d)(D[x.d]??=[]).push(x)}
  for(const d in D)if(D[d].length>=GOAL&&!S.days[d]){const l=D[d].reduce((a,b)=>b.t>a.t?b:a);S.days[d]={on:true,t:l.t,...(l.k?{k:l.k}:{})}}}
const dni=n=>n===1?'1 dzień':n+' dni',pyt=n=>n===1?'pytanie':n%10>1&&n%10<5&&(n%100<10||n%100>20)?'pytania':'pytań';
const week=()=>`<div class="days">${[6,5,4,3,2,1,0].map(i=>{const d=day(-i),on=!!S.days[d];return `<div class="${on?'on':''}${i?'':' now'}" aria-label="${d}: ${on?'cel zrobiony':'bez celu'}"><i>${on?'✓':''}</i>${['Nd','Pn','Wt','Śr','Cz','Pt','So'][new Date(d+'T12:00').getDay()]}</div>`}).join('')}</div>`;
function goal(){
  if(S.days[day()]||doneToday()<GOAL)return;S.days[day()]={on:true,t:Date.now()};save();count();
  if(!goalOn())return;
  const n=DOBOR.streak(S.days,day()),j=Object.values(S.mem).filter(m=>m.d<=day(1)).length,nw=pool().filter(isNew).length;
  const s=put(`<section class="koniec" data-goal><div class="in mid"><div class="kind">Cel na dziś zrobiony</div><h2>Seria: ${dni(n)}</h2>${week()}<p>${j?`Jutro czeka ${j>10?'krótka powtórka':j+' '+pyt(j)+' do powtórki'}`:'Jutro wystarczą 3 pytania'}${nw?`, a nowych filmów masz jeszcze ${nw}`:''}. Jeden opuszczony dzień w tygodniu nie przerywa serii.</p><div class="row"><button class="full" data-next>Oglądaj dalej</button><button data-open="S">Postępy</button></div></div></section>`);
  // w trakcie powtórki ekran czeka do jej końca
  let a=feed.children[cur];while(a.nextElementSibling?._q)a=a.nextElementSibling;a.after(s)}

// ---------- ekrany
const saveBtn=id=>`<button data-save="${id}" aria-pressed="${isSaved(id)}" class="${isSaved(id)?'full':''}">${isSaved(id)?'Zapisane':'Zapisz'}</button>`;
const deep=c=>`<a class="b" href="${c.l}" target="_blank" rel="noopener">Chcę głębiej</a>`;
const starRow=id=>`<div class="stars" role="group" aria-label="Ocena filmu">${[1,2,3,4,5].map(n=>`<button data-star="${n}" data-id="${id}" aria-label="${n} z 5" aria-pressed="${stars(id)===n}" class="${n<=stars(id)?'on':''}"><svg viewBox="0 0 24 24"><path d="M12 2.6l2.9 6 6.500.9-4.700 4.600 1.100 6.500L12 17.500l-5.800 3.100 1.100-6.500L2.600 9.500l6.500-.9z"/></svg></button>`).join('')}</div>`;
const whyRow=id=>stars(id)?`<div class="row why">${WHY.map((w,i)=>`<button data-why="${i}" data-id="${id}" aria-pressed="${!!S.rate[id].w?.includes(i)}" class="${S.rate[id].w?.includes(i)?'full':''}">${w}</button>`).join('')}</div>`:'';
const rateLbl=id=>stars(id)?`Ocena ${stars(id)}`:'Oceń';
const card=c=>`<section class="${c.t}" data-card="${c.id}"><div class="in"><div class="pic"><svg viewBox="0 0 320 200" aria-hidden="true">${c.s}</svg></div><div class="kind">${TOPICS[c.t]}</div><h2>${c.h}</h2><p>${c.p}</p><p class="use">${c.u}</p><div class="row">${saveBtn(c.id)}${deep(c)}</div></div></section>`;
const SPK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/><path class="w" d="M15.500 9a4.200 4.200 0 010 6M18 6.500a7.800 7.800 0 010 11"/><path class="x" d="M16 9.500l5 5M21 9.500l-5 5"/></svg>';
const IC={like:'<path d="M12 20.500S3 15.200 3 8.900C3 6 5.200 4 7.700 4 9.500 4 11.100 5 12 6.600 12.900 5 14.500 4 16.300 4 18.800 4 21 6 21 8.900c0 6.300-9 11.600-9 11.600z"/>',
  note:'<path d="M12 4c5 0 9 3.200 9 7.300s-4 7.300-9 7.300c-1 0-2-.1-2.900-.4L4.500 20.500l1-3.700C3.900 15.500 3 13.500 3 11.300 3 7.200 7 4 12 4z"/>',
  saved:'<path d="M6 3.500h12v17l-6-4.500-6 4.500z"/>',rep:'<path d="M4 11V9.500A3.500 3.500 0 017.500 6H19m-3.500-3.500L19 6l-3.500 3.500M20 13v1.500a3.500 3.500 0 01-3.500 3.500H5m3.500 3.500L5 18l3.500-3.500" fill="none"/>'};
const on=(k,id)=>k==='note'?!!(S.note[id]?.x||S.no[id]?.on):!!S[k][id]?.on;
const NAME={like:'Lubię to',note:'Komentarz',saved:'Zapisz na powtórki',rep:'Repost: więcej takich'};
const rail=id=>`<div class="rail">${['like','note','saved','rep'].map(k=>`<button data-act="${k}" data-id="${id}" aria-label="${NAME[k]}" aria-pressed="${on(k,id)}"><svg viewBox="0 0 24 24">${IC[k]}</svg></button>`).join('')}<div class="vol"><div class="vp" hidden></div><button data-vol aria-label="Głośność">${SPK}</button></div></div>`;
const film=(c,again)=>`<section class="film" data-card="${c.id}" data-film="${c.f}"><div class="box"><img src="v/${c.f}.jpg" alt="" loading="lazy"><button class="play" data-play aria-label="Odtwórz"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M5 2.500v19l16-9.500z"/></svg></button><div class="spin"></div><button class="msg" data-loud hidden>Włącz dźwięk</button><div class="hud"><div class="ttl"><div><div class="kind">${TOPICS[c.t]}${again?' · powtórka':isNew(c)?' <b class="new">Nowe</b>':''}</div><h2>${c.h}</h2></div></div><div class="trk" data-seek><i></i><b hidden></b></div><div class="row four"><button data-ratep="${c.id}">${rateLbl(c.id)}</button><button data-ask>Pytania</button><button data-info="${c.id}">Źródła</button></div>${rail(c.id)}</div><div class="fast" hidden>2× szybciej</div><div class="ask" hidden></div></div></section>`;
const info=(cls,h,p,btn)=>`<section class="koniec" data-end="${cls}"><div class="in mid"><h2>${h}</h2><p>${p}</p><div class="stats">${stats()}</div><div class="row">${btn}</div></div></section>`;
const mastered=()=>Object.values(S.mem).filter(m=>m.s>=2).length;
const stats=()=>{const d=day(),n=Object.values(S.seen).filter(x=>x.d===d).length,q=Object.entries(S.quiz).filter(([k,x])=>x.d===d&&k.includes('~'));
  return `<div><b>${n}</b>nowych dziś</div><div><b>${q.filter(([,x])=>x.ok).length}/${q.length}</b>dobrych odpowiedzi</div><div><b>${mastered()}</b>zapamiętanych</div>`};

// ---------- kanał: dokłada kolejne ekrany, zanim dojedziesz do końca
let cur=0,extra=0,since=0,told=false,used=new Set(),again=[],built='',stop=false;
// punkty, uczenie się i kolejność filmów: dobor.js
const {learn,av}=DOBOR,isNew=c=>DOBOR.isNew(S,c);
const lastFilm=()=>by([...feed.children].filter(s=>s.dataset.film).at(-1)?.dataset.card||'');
const nextNew=()=>DOBOR.pickNew(S,FILMS,{pool:pool(),used,last:lastFilm(),i:used.size});
function nextOld(){
  if(!again.length){again=DOBOR.replays(S,{pool:pool(),used});const l=lastFilm();if(again.length>1&&again[0]===l)again.push(again.shift())}
  return again.shift()}
const put=h=>{const x=document.createElement('div');x.innerHTML=h;const s=x.firstChild;feed.append(s);seer.observe(s);return s};
const recall=()=>put('<section class="nauka" data-recall><div class="in mid"></div></section>');
function more(){
  let g=0;while(!stop&&feed.children.length<cur+5&&g++<12){
    const left=S.prefs.limit?S.prefs.limit+extra-Object.values(S.seen).filter(x=>x.d===day()).length-[...used].filter(id=>!S.seen[id]).length:1;
    if(left<=0){stop=true;put(info('limit','Dzienny limit za Tobą','Opowiedz komuś jedną rzecz, którą pamiętasz. A jeśli masz ochotę, oglądaj dalej.','<button class="full" data-more>Jeszcze 5 filmów</button><button data-open="S">Postępy</button>'));return}
    let c=nextNew(),old=!c;
    if(old){if(!told){told=true;put(info('all','Wszystkie nowe filmy za Tobą','Dalej lecą powtórki: najpierw te, które oceniasz najwyżej. Nowe filmy dorobi Claude, wystarczy podać temat.','<button class="full" data-next>Oglądaj dalej</button><button data-open="S">Postępy</button>'))}c=nextOld();if(!c)return}
    used.add(c.id);put(c.f?film(c,old||!!S.seen[c.id]):card(c));if(++since>=2){since=0;recall()}}}
function build(){
  halt();feed.innerHTML='';cur=0;since=0;extra=0;told=false;stop=false;used=new Set();again=[];built=day();
  // najpierw film; zaległe pytania wchodzą po jednym co 2 filmy albo wszystkie naraz z przycisku w Postępach
  more();feed.style.scrollBehavior='auto';feed.scrollTop=0;feed.style.scrollBehavior='';show(0)}
function fillRecall(s){
  if(!s._q){const prev=[...feed.children].slice(0,cur).filter(x=>x.dataset.card).at(-1)?.dataset.card,
      shown=new Set([...feed.children].map(x=>x._q?.k)),ok=k=>!shown.has(k);
    let L=dueKeys().filter(ok);
    if(!L.length){L=Object.keys(S.seen).filter(id=>by(id)&&id!==prev).flatMap(id=>by(id).qs.map((_,n)=>id+'~'+n)).filter(k=>ok(k)&&(S.mem[k]?.s||0)<2);L.sort((a,b)=>(S.mem[a]?.s??-1)-(S.mem[b]?.s??-1)||Math.random()-.5)}
    if(L.length)s._q=newQ(L[0])}
  const b=s.firstElementChild;
  if(!s._q){b.innerHTML='<div class="kind">Szybka powtórka</div><h2>Opowiedz w jednym zdaniu, o czym był ostatni film</h2><p>Na głos albo w myślach. Mówienie z pamięci uczy bardziej niż oglądanie drugi raz.</p><div class="row"><button class="full" data-next>Następny film</button></div>';return}
  const c=by(s._q.k);s.className=c.t;
  b.innerHTML=qHtml(s._q,'Pamiętasz? '+c.h,a=>`<div class="row"><button class="${a?'full':''}" data-next>${a?'Dalej':'Pomiń'}</button>${a&&c.f?`<button data-watch="${c.id}">Obejrzyj film</button>`:''}</div>`)}

// ---------- jeden odtwarzacz przenoszony między filmami: iPhone pamięta zgodę na dźwięk dla elementu
const V=document.createElement('video');V.playsInline=true;V.setAttribute('playsinline','');V.preload='auto';V.hidden=true;
let G={v:1,m:false};try{Object.assign(G,JSON.parse(localStorage.getItem(VK)||'{}'))}catch{}
V.volume=.5;const canVol=Math.abs(V.volume-.5)<.01;V.volume=G.v; // iPhone nie pozwala stronie zmieniać głośności
let want=null,blobs={},at=null,forced=false,vt;
const load=f=>blobs[f]??=(()=>{const o={c:new AbortController()};o.p=fetch(url(f),{signal:o.c.signal}).then(r=>{if(!r.ok)throw 0;return r.blob()}).then(b=>o.u=URL.createObjectURL(b)).catch(()=>{if(blobs[f]===o)delete blobs[f];return null});
  const old=Object.keys(blobs).filter(k=>k!==at?.dataset.film&&blobs[k].u);if(old.length>2){URL.revokeObjectURL(blobs[old[0]].u);delete blobs[old[0]]}return o})();
// niedokończone pobieranie na zapas nie może zabierać internetu filmowi, który właśnie leci
const drop=()=>{for(const f in blobs)if(!blobs[f].u){const o=blobs[f];delete blobs[f];o.c.abort()}};
const nextFilm=s=>{for(let x=s?.nextElementSibling;x;x=x.nextElementSibling)if(x.dataset.film)return x};
const q$=(c,s=at)=>s?.querySelector(c);
function vol(){if(!at)return;const off=V.muted||(canVol&&V.volume===0);q$('[data-vol]').classList.toggle('off',off);q$('[data-vol]').setAttribute('aria-label',off?'Włącz dźwięk':'Głośność')}
function volPanel(){const p=q$('.vp');p.hidden=false;
  p.innerHTML=canVol?`<input type="range" min="0" max="100" value="${V.muted?0:Math.round(V.volume*100)}" aria-label="Głośność">`:'<span>Głośniej lub ciszej: przyciski z boku telefonu</span>';
  clearTimeout(vt);vt=setTimeout(()=>p.hidden=true,4000)}
const keepVol=()=>{try{localStorage.setItem(VK,JSON.stringify(G))}catch{}};
let W=null; // ile obejrzano tego filmu
// soft: wyjście z apki albo przyciskiem, a nie przewinięcie; krótkie obejrzenie nic wtedy nie znaczy
const watched=soft=>{if(!W||!W.d||W.sec<.7)return;const o=S.w[W.id],p=Math.min(1,W.max/W.d);if(soft&&p<.35)return;S.w[W.id]={p:+Math.max(p,o?.p||0).toFixed(2),n:(o?.n||0)+(W.done?0:1),t:Date.now()};W.done=1;save()};
const leave=()=>{watched(true);W=null};
function halt(){watched();W=null;res=null;slow();want=null;V.pause();V.hidden=true;V.remove();if(at){q$('.box').classList.remove('load');q$('.play').hidden=false;q$('.msg').hidden=true;q$('.vp').hidden=true}at=null}
async function run(){const s=at;res=null;if(!s)return;V.hidden=false;q$('.play').hidden=true;
  try{V.muted=G.m;await V.play();forced=false;q$('.msg',s).hidden=true}
  catch(e){if(at!==s||e.name==='AbortError')return;
    try{V.muted=true;await V.play();forced=true;if(at===s)q$('.msg').hidden=false}catch{if(at===s){V.hidden=true;q$('.play').hidden=false}}}
  vol()}
function start(s){
  if(at===s)return;halt();drop();at=s;s._t=0;const f=s.dataset.film;q$('.ask').hidden=true;s._st=null;
  W={id:s.dataset.card,max:0,sec:0,last:0,p0:0,d:0};
  V.src=blobs[f]?.u||url(f);q$('.box').insertBefore(V,q$('.play'));
  // następny film pobiera się dopiero, gdy bieżący ma zapas
  const ahead=()=>{if(at!==s)return;const b=V.buffered,e=b.length?b.end(b.length-1):0;
    if(blobs[f]?.u||V.duration&&(e>=V.duration-1||e-V.currentTime>15)){const n=nextFilm(s);if(n)load(n.dataset.film)}else setTimeout(ahead,1500)};
  setTimeout(ahead,3000);
  run()}
for(const n of['waiting','loadstart'])V.addEventListener(n,()=>at&&q$('.box').classList.add('load'));
for(const n of['playing','canplay','pause','error'])V.addEventListener(n,()=>at&&q$('.box').classList.remove('load'));
V.addEventListener('error',async()=>{const s=at;if(!s||s._t)return;s._t=1;const f=s.dataset.film;q$('.box').classList.add('load');const u=await load(f).p;if(at!==s)return;q$('.box').classList.remove('load');
  if(u&&V.src!==u){V.src=u;run()}else{q$('.msg').hidden=false;q$('.msg').textContent='Film się nie wczytał. Spróbuj ponownie'}});
addEventListener('online',()=>{if(at&&V.error)q$('[data-loud]').click()});
// przewijanie; gdy serwer nie wysyła pliku w kawałkach, przełącza na kopię w pamięci
async function jump(x){const s=at,k=V.seekable;if(k.length&&k.end(k.length-1)>=x-.5){V.currentTime=x;return}
  const busy=want!==null;want=x;if(busy)return;q$('.box').classList.add('load');const u=await load(s.dataset.film).p;if(at!==s)return;q$('.box').classList.remove('load');if(u){V.src=u;V.addEventListener('loadedmetadata',()=>{V.currentTime=want;want=null;run()},{once:true})}else want=null}
const seen=()=>{const id=at.dataset.card;if(!S.seen[id]){S.seen[id]={d:day(),t:Date.now()};save();count()}};
V.addEventListener('timeupdate',()=>{if(!at||!V.duration)return;if(W){const g=V.currentTime-W.last;if(g>0&&g<1.500){W.sec+=g;W.max=Math.max(W.max,V.currentTime)}W.last=V.currentTime;W.d=V.duration}q$('.trk i').style.backgroundSize=100*V.currentTime/V.duration+'% 100%';if(V.currentTime>8&&!forced)seen()});
V.addEventListener('ended',()=>{if(!at)return;if(W)W.max=V.duration;watched();seen();ask()});
// przytrzymanie palca: 2× szybciej, puszczenie: normalnie
let fast=false,ht,px=0,py=0,mute=0;
function slow(){clearTimeout(ht);if(!fast)return;fast=false;V.playbackRate=1;mute=Date.now();if(at)q$('.fast').hidden=true}
document.addEventListener('pointerdown',e=>{if(!at||e.button||!e.target.closest('.box')||e.target.closest('.hud,.ask,.rail,button'))return;
  px=e.clientX;py=e.clientY;clearTimeout(ht);ht=setTimeout(()=>{if(!at||V.paused)return;fast=true;V.playbackRate=2;q$('.fast').hidden=false},320)});
document.addEventListener('pointermove',e=>{if(!fast&&Math.hypot(e.clientX-px,e.clientY-py)>10)clearTimeout(ht)});
for(const n of['pointerup','pointercancel','blur'])addEventListener(n,slow);
document.addEventListener('touchmove',e=>{if(fast)e.preventDefault()},{passive:false});
document.addEventListener('contextmenu',e=>{if(e.target.closest('.box'))e.preventDefault()});
// serduszko, repost, zapis, komentarz
const paintRail=id=>document.querySelectorAll(`[data-act][data-id="${id}"]`).forEach(b=>b.setAttribute('aria-pressed',on(b.dataset.act,id)));
function react(k,id,v=!on(k,id)){S[k][id]={on:v,t:Date.now()};if(v&&S.no[id]?.on)S.no[id]={on:false,t:Date.now()};
  if(k==='saved'&&v&&!S.mem[id+'~0'])S.mem[id+'~0']={s:0,d:day(1),n:0,t:Date.now()};
  save();paintRail(id);fresher()}
// po każdej reakcji układa od nowa filmy, których jeszcze nie widać
function trim(keep){
  // zaległe pytania zostają; ekrany końca znikają razem ze swoją blokadą, żeby kanał się nie urwał
  while(feed.children.length>cur+keep&&!feed.lastChild._q){const x=feed.lastChild;if(x.dataset.card)used.delete(x.dataset.card);if(x.dataset.end==='limit')stop=false;if(x.dataset.end==='all')told=false;x.remove()}
  since=0;for(let i=feed.children.length-1;i>=0&&!('recall' in feed.children[i].dataset);i--)if(feed.children[i].dataset.card)since++}
// film, który już się pobiera, zostaje
function fresher(){const n=nextFilm(feed.children[cur]),i=n&&blobs[n.dataset.film]?[...feed.children].indexOf(n)-cur+1:2;trim(Math.max(2,i));more()}
function heart(e){const h=document.createElement('div');h.className='pop';h.innerHTML=`<svg viewBox="0 0 24 24">${IC.like}</svg>`;const b=q$('.box').getBoundingClientRect();h.style.left=e.clientX-b.left+'px';h.style.top=e.clientY-b.top+'px';q$('.box').append(h);setTimeout(()=>h.remove(),800)}
let nid=null;function noteP(id){nid=id;hold();$('nX').value=S.note[id]?.x||'';$('nN').setAttribute('aria-pressed',!!S.no[id]?.on);$('nN').className=S.no[id]?.on?'full':'';$('dN').showModal()}

// ---------- po filmie: 3 pytania, błędne wracają od razu na koniec, potem ocena
function ask(){V.pause();const c=by(at.dataset.card);at._st={L:c.qs.map((_,n)=>keyOf(c,n)),i:0,ok:0,all:c.qs.length,q:null,mode:'q',mid:!V.ended};paint()}
function rateP(){const mid=!V.ended;V.pause();at._st={mode:'r',only:true,mid};paint()}
function paint(){const a=q$('.ask'),T=at._st,c=by(at.dataset.card);a.hidden=false;
  if(T.mode==='q'){T.q??=newQ(T.L[T.i]);
    a.innerHTML=qHtml(T.q,T.i<T.all?`Pytanie ${T.i+1} z ${T.all}`:'Jeszcze raz to, co się nie udało',x=>`<div class="row">${x?`<button class="full" data-step>${T.i+1<T.L.length?'Następne pytanie':'Dalej'}</button>`:''}${T.mid?'<button data-back>Wróć do filmu</button>':'<button data-again>Obejrzyj jeszcze raz</button>'}</div>`)}
  else a.innerHTML=`<div class="kind">${T.only?TOPICS[c.t]:`Dobre odpowiedzi: ${T.ok} z ${T.all}`}</div><h2>Jak oceniasz ten film?</h2>${starRow(c.id)}<p>${stars(c.id)?'Co o tym zdecydowało? Możesz zaznaczyć kilka.':'To, co się podoba, pokazuje się częściej, a słabe filmy nie wracają.'}</p>${whyRow(c.id)}<div class="row"><button class="full" data-next>Następny film</button>${T.only||T.mid?'<button data-back>Wróć do filmu</button>':'<button data-again>Obejrzyj jeszcze raz</button>'}</div>`;
  a.scrollTop=0}
function step(){const T=at._st;T.i++;T.q=null;if(T.i>=T.L.length)T.mode='r';paint()}

const count=()=>{const n=Object.values(S.seen).filter(x=>x.d===day()).length,nw=pool().filter(isNew).length,q=doneToday(),h=`${!goalOn()||S.prefs.limit?`<span>Dziś ${n}${S.prefs.limit?' z '+(S.prefs.limit+extra):''}</span>`:''}${goalOn()?`<span>${S.days[day()]?'Seria '+dni(DOBOR.streak(S.days,day())):`Cel ${q}/${GOAL}`}</span>`:''}${nw?`<span>Nowe ${nw}</span>`:''}`;if($('cnt').innerHTML!==h)$('cnt').innerHTML=h};
/** okładki daleko od bieżącego ekranu zwalniają pamięć telefonu */
function light(){[...feed.children].forEach((x,n)=>{const m=x.dataset.film&&x.querySelector('.box>img');if(!m)return;const far=Math.abs(n-cur)>8;if(far&&m.hasAttribute('src'))m.removeAttribute('src');else if(!far&&!m.hasAttribute('src'))m.src=`v/${x.dataset.film}.jpg`})}
let timer;
function show(i){
  cur=i;const s=feed.children[i];if(!s)return;
  more();light();
  if('recall' in s.dataset)fillRecall(s);
  document.body.className=s.className;count();
  const m=ALL.length&&FILMS.length;$('bar').style.width=100*FILMS.filter(c=>S.seen[c.id]).length/m+'%';
  if(s.dataset.end)s.querySelector('.stats').innerHTML=stats();
  clearTimeout(timer);const id=s.dataset.card;
  if(s.dataset.film)start(s);else halt();
  if(id&&!s.dataset.film&&!S.seen[id])timer=setTimeout(()=>{if(document.hidden)return;S.seen[id]={d:day(),t:Date.now()};save();count()},1500)}
const seer=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const i=[...feed.children].indexOf(e.target);if(i>=0&&i!==cur)show(i)}}),{root:feed,rootMargin:'-49% 0px -49% 0px'});
const go=n=>feed.children[Math.max(0,Math.min(feed.children.length-1,cur+n))].scrollIntoView();

// ---------- okna
const mini=id=>stars(id)?'★'.repeat(stars(id))+'☆'.repeat(5-stars(id)):'bez oceny';
function gust(){const M=learn(S,FILMS),T=Object.entries(M.t).map(([k])=>[TOPICS[k],av(M.t,k)]).sort((a,b)=>b[1]-a[1]),up=T.filter(x=>x[1]>.3).slice(0,3),dn=T.filter(x=>x[1]<-.3).slice(-2);
  return `<h3>Czego apka się nauczyła</h3><p>${up.length?'Pokazuje częściej: '+up.map(x=>x[0]).join(', ')+'.':'Jeszcze za mało sygnałów. Daj kilka serduszek.'}${dn.length?' Rzadziej: '+dn.map(x=>x[0]).join(', ')+'.':''}</p>`}
function list(){
  const row=c=>`<details class="${c.t}"><summary>${c.h}<span>${mini(c.id)}</span></summary><div><p>${c.p}</p>${c.f?starRow(c.id):''}<div class="row">${c.f?`<button class="full" data-watch="${c.id}">Obejrzyj</button>`:''}${saveBtn(c.id)}${c.l?deep(c):''}</div></div></details>`;
  const sv=Object.keys(S.saved).filter(isSaved).filter(by).sort((a,b)=>S.saved[b].t-S.saved[a].t).map(by),nw=pool().filter(isNew),r=FILMS.filter(c=>stars(c.id)).sort((a,b)=>stars(b.id)-stars(a.id)),rest=FILMS.filter(c=>!stars(c.id)&&!nw.includes(c));
  const n=FILMS.filter(c=>S.seen[c.id]).length,tq=FILMS.length*3,tm=Object.keys(S.mem).filter(k=>by(k)?.f&&S.mem[k].s>=2).length,due=dueKeys().length;
  $('lS').innerHTML=`<input id="find" type="search" enterkeyhint="search" autocomplete="off" placeholder="Szukaj filmu" aria-label="Szukaj filmu"><p id="none" hidden>Nie ma takiego filmu. Dopisz temat w komentarzu pod dowolnym filmem.</p><div id="hits" class="list" hidden></div><div class="list" id="full"><div class="stats"><div><b>${n}/${FILMS.length}</b>filmów</div><div><b>${tm}/${tq}</b>zapamiętanych pytań</div><div><b>${due}</b>do powtórki dziś</div></div>
  ${goalOn()?`<h3>${DOBOR.streak(S.days,day())?'Seria: '+dni(DOBOR.streak(S.days,day())):'Zacznij serię dzisiaj'}</h3>${week()}<p class="sm">${S.days[day()]?'Cel na dziś zrobiony.':`Dzisiejszy cel: ${doneToday()} z ${GOAL} pytań.`} Jeden opuszczony dzień w tygodniu nie przerywa serii.</p>`:''}
  ${due?`<div class="row"><button class="full" data-review>Powtórz teraz: ${Math.min(10,due)} ${pyt(Math.min(10,due))}</button></div>`:''}
  ${nw.length?`<h3>Nowe, czekają na Ciebie: ${nw.length}</h3>`+nw.map(row).join(''):''}
  <div class="tp">${Object.entries(TOPICS).map(([t,v])=>{const F=FILMS.filter(c=>c.t===t),a=F.length*3,m=F.flatMap(c=>c.qs.map((_,i)=>S.mem[keyOf(c,i)])).filter(Boolean),p=m.reduce((x,y)=>x+Math.min(1,(y.s+1)/3),0)/a;return `<div><span>${v}</span><i style="background-size:${Math.round(p*100)}% 100%"></i><span>${Math.round(p*100)}%</span></div>`}).join('')}</div>
  <p class="sm">Pasek rośnie, gdy odpowiadasz dobrze w kolejnych powtórkach. Zapamiętane = dobrze co najmniej trzy razy z przerwami.</p>
  ${gust()}
  ${sv.length?'<h3>Zapisane</h3>'+sv.map(row).join(''):''}<h3>Twój ranking</h3>${r.length?r.map(row).join(''):'<p>Po pierwszej ocenie zobaczysz tu filmy od najlepszego.</p>'}${rest.length?'<h3>Jeszcze bez oceny</h3>'+rest.map(row).join(''):''}</div>`;
  const flat=t=>t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ł/g,'l');
  $('find').oninput=e=>{const v=flat(e.target.value.trim()),L=v?FILMS.filter(c=>flat([c.h,c.p,TOPICS[c.t],...(c.g||[])].join(' ')).includes(v)):[];$('full').hidden=!!v;$('hits').hidden=!L.length;$('hits').innerHTML=L.map(row).join('');$('none').hidden=!v||!!L.length}}
function prefs(){
  $('fT').innerHTML='<legend>Tematy</legend>'+Object.entries(TOPICS).map(([k,v])=>`<label><input type="checkbox" id="t-${k}" value="${k}" ${S.prefs.topics.includes(k)?'checked':''}>${v}</label>`).join('');
  $('fL').innerHTML='<legend>Nowych filmów dziennie</legend>'+LIMITS.map(n=>`<label><input type="radio" name="lim" id="l-${n}" value="${n}" ${S.prefs.limit===n?'checked':''}>${n||'Bez limitu'}</label>`).join('');
  $('fK').innerHTML=`<legend>Dodatkowo</legend><label><input type="checkbox" id="k-cards" ${S.prefs.cards?'checked':''}>Karty do czytania</label><label><input type="checkbox" id="k-old" ${S.prefs.old!==false?'checked':''}>Starsze filmy z postacią 3D</label><label><input type="checkbox" id="k-goal" ${goalOn()?'checked':''}>Cel dnia i seria</label>`}
/** do 10 zaległych pytań jedno po drugim, zaraz za bieżącym ekranem */
function review(){const shown=new Set([...feed.children].slice(0,cur+1).map(x=>x._q?.k)),L=dueKeys().filter(k=>!shown.has(k)).slice(0,10);if(!L.length)return;
  leave();res=null;$('dS').close();for(const x of[...feed.children].slice(cur+1))if(L.includes(x._q?.k))x.remove();
  let at0=feed.children[cur];for(const k of L){const s=recall();s._q=newQ(k);at0.after(s);at0=s}
  at0.after(put(info('review','Powtórka zrobiona','Pytania z błędną odpowiedzią wrócą jutro, pozostałe później.','<button class="full" data-next>Oglądaj filmy</button>')));go(1)}
let armed=false;
const hold=()=>{if(at){if(!V.paused)res=at;V.pause();q$('.play').hidden=false}};
function open(k){hold();if(k==='S')list();else{prefs();armed=false;$('bR').textContent='Zacznij od nowa';let b=null;try{b=localStorage.getItem(BK)}catch{}$('bB').hidden=!b}$('d'+k).showModal()}

let tap=0;
document.addEventListener('click',e=>{
  const b=e.target.closest('button');
  if(!b&&at&&e.target.closest('.box')&&!e.target.closest('.hud,.ask,.rail')){if(Date.now()-mute<400)return;
    if(tap){clearTimeout(tap);tap=0;heart(e);if(!on('like',at.dataset.card))react('like',at.dataset.card);if(V.paused)run();return}
    if(V.paused)run();else{const s0=at;tap=setTimeout(()=>{tap=0;if(at===s0){hold();res=null}},270);return}
    tap=setTimeout(()=>tap=0,270);return}
  if(e.target.tagName==='DIALOG')return e.target.close();
  if(!b)return;const D=b.dataset,s=b.closest('section');
  if('close' in D)b.closest('dialog').close();
  else if(D.open)open(D.open);
  else if('play' in D){if(at!==s)start(s);else run()}
  else if('loud' in D){if(!V.error){G.m=false;keepVol()}if(V.error){s._t=0;V.load()}else V.currentTime=0;b.hidden=true;b.textContent='Włącz dźwięk';run()}
  else if('vol' in D){const open=!q$('.vp').hidden;
    if(V.muted||V.volume===0){G.m=false;if(!G.v)G.v=1;V.volume=G.v;V.muted=false;forced=false;q$('.msg').hidden=true;volPanel()}
    else if(open||!canVol){G.m=true;V.muted=true;volPanel()}else volPanel();
    keepVol();vol()}
  else if('more' in D){extra+=5;stop=false;s.dataset.end='old';b.remove();more();go(1)}
  else if('review' in D)review();
  else if('next' in D)go(1);
  else if('again' in D){q$('.ask').hidden=true;V.currentTime=0;run()}
  else if('back' in D){q$('.ask').hidden=true;run()}
  else if('ask' in D)ask();
  else if('step' in D)step();
  else if(D.act)D.act==='note'?noteP(D.id):react(D.act,D.id);
  else if(D.chip){const v=$('nX').value.trim();if(!v.includes(D.chip))$('nX').value=(v?v+' ':'')+D.chip+'.'}
  else if('no' in D){const v=!S.no[nid]?.on;S.no[nid]={on:v,t:Date.now()};if(v)for(const k of['like','rep'])if(on(k,nid))S[k][nid]={on:false,t:Date.now()};save();paintRail(nid);if(v)res=null;$('dN').close();fresher();if(v)go(1)}
  else if('send' in D){const v=$('nX').value.trim().slice(0,600);if(v||S.note[nid])S.note[nid]={x:v,d:day(),t:Date.now()};save();paintRail(nid);$('dN').close()}
  else if(D.ratep)rateP();
  else if(D.opt){const i=+D.opt;
    if('recall' in s.dataset){answer(s._q,i);fillRecall(s)}
    else{const T=at._st,ok=answer(T.q,i);if(T.i<T.all){if(ok)T.ok++;else T.L.push(T.L[T.i])}paint()}}
  else if(D.star){const id=D.id,n=+D.star;S.rate[id]=stars(id)===n?{s:0,w:[],t:Date.now()}:{s:n,w:S.rate[id]?.w||[],t:Date.now()};save();after(b,id);if(!b.closest('dialog'))fresher()}
  else if(D.why){const id=D.id,i=+D.why,w=S.rate[id].w||[];S.rate[id]={...S.rate[id],w:w.includes(i)?w.filter(x=>x!==i):[...w,i],t:Date.now()};save();after(b,id)}
  else if(D.info){const c=by(D.info);hold();$('iH').textContent=c.h;$('iP').textContent=c.p;$('iS').textContent='Źródła: '+c.src+(c.t==='zdrowie'?'. Materiał edukacyjny, nie porada lekarska.':'');$('iL').innerHTML=c.l?deep(c):'';$('dI').showModal()}
  else if(D.watch){leave();res=null;if($('dS').open)$('dS').close();
    // ten sam film mógł już czekać dalej w kolejce
    for(const x of[...feed.children].slice(cur+1))if(x.dataset.card===D.watch)x.remove();
    if(at?.dataset.card===D.watch){q$('.ask').hidden=true;W={id:D.watch,max:0,sec:0,last:0,p0:0,d:0};run();return}
    const x=document.createElement('div');x.innerHTML=film(by(D.watch),!!S.seen[D.watch]);const n=x.firstChild;feed.insertBefore(n,feed.children[cur+1]||null);seer.observe(n);used.add(D.watch);n.scrollIntoView()}
  else if(D.save){const id=D.save,on=!isSaved(id);S.saved[id]={on,t:Date.now()};if(on&&!S.mem[id+'~0'])S.mem[id+'~0']={s:0,d:day(1),n:0,t:Date.now()};save();
    document.querySelectorAll(`[data-save="${id}"]`).forEach(x=>{x.textContent=on?'Zapisane':'Zapisz';x.className=on?'full':'';x.setAttribute('aria-pressed',on)});paintRail(id)}
});
function after(b,id){document.querySelectorAll(`[data-ratep="${id}"]`).forEach(x=>x.textContent=rateLbl(id));
  if(b.closest('dialog')){b.closest('details').querySelector('summary span').textContent=mini(id);b.closest('.stars').outerHTML=starRow(id)}else paint()}
// po zamknięciu okna i po powrocie do apki film leci dalej, jeśli wcześniej leciał
const resume=()=>{if(res&&res===at&&!document.hidden&&q$('.ask').hidden&&!document.querySelector('dialog[open]'))run()};
for(const d of document.querySelectorAll('dialog'))d.addEventListener('close',resume);
$('bS').onclick=()=>open('S');$('bU').onclick=()=>open('U');
$('dU').addEventListener('change',e=>{
  const t=[...$('fT').querySelectorAll(':checked')].map(x=>x.value);
  if(!t.length){e.target.checked=true;return}
  S.prefs={t:Date.now(),v:5,cards:$('k-cards').checked,old:$('k-old').checked,goal:$('k-goal').checked,topics:t,limit:+$('fL').querySelector(':checked').value};save();
  // zostaje bieżący ekran, zmienia się to, co po nim
  trim(1);used=new Set([...feed.children].map(x=>x.dataset.card).filter(Boolean));again=[];stop=false;more();count()});
// przywrócone wpisy mają znacznik k, żeby łączenie z kontem nie uznało ich za usunięte
$('bB').onclick=()=>{let o;try{o=JSON.parse(localStorage.getItem(BK))}catch{}if(!o)return;const e=S.epoch;
  for(const k of MAPS){const m={};for(const id in o[k]||{})m[id]={...o[k][id],k:e};S[k]={...m,...S[k]}}
  try{localStorage.removeItem(BK)}catch{}pastDays();save();$('dU').close();build()};
$('bR').onclick=()=>{if(!armed){armed=true;$('bR').textContent='Na pewno? Usuń postępy i oceny';return}
  try{localStorage.setItem(BK,JSON.stringify(S))}catch{armed=false;$('bR').textContent='Nie udało się zrobić kopii, nic nie usunięto';return}
  const p=S.prefs;S=fresh();S.epoch=Date.now();S.prefs=p;save();$('dU').close();build()};
let drag=false;const seek=e=>{const r=q$('.trk').getBoundingClientRect();if(!V.duration)return;const x=V.duration*Math.max(0,Math.min(1,(e.clientX-r.left)/r.width)),b=q$('.trk b');jump(x);b.hidden=false;b.textContent=clock(x)+' / '+clock(V.duration);q$('.trk').classList.add('on')};
const clock=x=>(x/60|0)+':'+String(Math.floor(x%60)).padStart(2,'0');
const seekEnd=()=>{if(!drag)return;drag=false;if(at){q$('.trk b').hidden=true;q$('.trk').classList.remove('on')}};
document.addEventListener('pointerdown',e=>{if(at&&e.target.closest('[data-seek]')){drag=true;seek(e)}});
document.addEventListener('pointermove',e=>{if(drag&&at)seek(e)});for(const n of['pointerup','pointercancel'])document.addEventListener(n,seekEnd);
document.addEventListener('input',e=>{if(!e.target.closest('.vp'))return;const v=+e.target.value/100;V.volume=v;V.muted=v===0;G={v:v||G.v,m:v===0};forced=false;q$('.msg').hidden=true;keepVol();vol();clearTimeout(vt);const p=q$('.vp');vt=setTimeout(()=>p.hidden=true,3000)});
addEventListener('keydown',e=>{if(document.querySelector('dialog[open]')||e.target.closest?.('input')||e.target.closest?.('button,a')&&e.key===' ')return;
  if(e.key===' '&&at&&q$('.ask').hidden){e.preventDefault();if(V.paused)run();else{hold();res=null}return}
  if(at&&V.duration&&['ArrowLeft','ArrowRight'].includes(e.key)){e.preventDefault();jump(Math.max(0,Math.min(V.duration-.1,V.currentTime+(e.key==='ArrowLeft'?-5:5))));return}
  if(['ArrowDown','PageDown',' ','j'].includes(e.key)){e.preventDefault();go(1)}
  if(['ArrowUp','PageUp','k'].includes(e.key)){e.preventDefault();go(-1)}});
document.addEventListener('visibilitychange',()=>{if(document.hidden){watched(true);hold();flush();return}if(built!==day())build();else resume()});

// zapisane w poprzedniej wersji też trafiają do powtórek
for(const id in S.saved)if(by(id)&&isSaved(id)&&!S.mem[id+'~0'])S.mem[id+'~0']={s:Math.min(4,S.saved[id].step||0),d:S.saved[id].due||day(1),n:0,t:S.saved[id].t};
pastDays();sync(false);build();
let touched=false;for(const n of['pointerdown','keydown','wheel'])addEventListener(n,()=>touched=true,{once:true,passive:true});
(async()=>{try{
  const [db,user]=await Promise.all([window.claude?.use('db'),window.claude?.use('user')]);
  if(!db||!user)return;
  const id=await user.id();if(!id)return;
  ref=db.doc('data/users/'+id+'/state');
  ref.onSnapshot(sn=>{
    if(sn.metadata?.fromCache)return;
    const r=sn.exists?sn.data():{},first=!ready;ready=true;
    const ahead=newer(S,r),behind=newer(merge(fresh(),r),S);
    if(behind){S=merge(S,r);pastDays();try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}if(first&&!touched)build();else{fresher();count();new Set([...feed.querySelectorAll('[data-act]')].map(x=>x.dataset.id)).forEach(paintRail)}}
    sync(true);if(ahead)push();
  },()=>sync(false));
}catch{sync(false)}})();
}
