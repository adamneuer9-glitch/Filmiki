{
const $=i=>document.getElementById(i),feed=$('feed'),KEY='madry-scroll-v1';
const TOPICS={psychologia:'Psychologia',biznes:'Biznes',historia:'Historia',nauka:'Nauka',zdrowie:'Zdrowie'};
const LIMITS=[3,5,10],STEPS=[1,3,7,21,60];
const day=(add=0)=>{const d=new Date();d.setDate(d.getDate()+add);return [d.getFullYear(),d.getMonth()+1,d.getDate()].map(n=>String(n).padStart(2,'0')).join('-')};
const ALL=[...FILMS,...CARDS],by=id=>ALL.find(c=>c.id===id),pool=()=>(S.prefs.cards?ALL:FILMS).filter(c=>S.prefs.topics.includes(c.t));
const fresh=()=>({epoch:0,seen:{},saved:{},quiz:{},prefs:{t:0,v:2,limit:5,cards:false,topics:Object.keys(TOPICS)}});
let S=fresh();
try{S=Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch{}

// Ustawienia z pierwszej wersji (same karty) dostają temat Zdrowie i nowy limit
const up=p=>!p?.t?fresh().prefs:p.v?p:{...p,v:2,cards:false,limit:LIMITS.includes(p.limit)?p.limit:10,topics:[...new Set([...p.topics,'zdrowie'])]};
S.prefs=up(S.prefs);
// Łączenie zapisów z dwóch urządzeń: przy każdym wpisie wygrywa nowszy
function merge(a,b){
  const e=Math.max(a.epoch||0,b.epoch||0),o={epoch:e,prefs:(b.prefs?.t||0)>(a.prefs?.t||0)?up(b.prefs):a.prefs};
  for(const k of ['seen','saved','quiz']){o[k]={};for(const src of [a[k]||{},b[k]||{}])for(const id in src)
    if(by(id)&&src[id].t>e&&(!o[k][id]||src[id].t>o[k][id].t))o[k][id]=src[id]}
  return o}
const newer=(a,b)=>(a.epoch||0)>(b.epoch||0)||(a.prefs.t||0)>(b.prefs?.t||0)||['seen','saved','quiz'].some(k=>Object.keys(a[k]).some(id=>a[k][id].t>(b[k]?.[id]?.t||0)));

let ref=null,ready=false,busy=false,dirty=false;
async function push(){
  if(!ref||!ready)return;
  if(busy){dirty=true;return}
  busy=true;
  try{await ref.set(JSON.parse(JSON.stringify(S)));sync(true)}catch{sync(false)}
  busy=false;if(dirty){dirty=false;push()}}
let pt;function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}clearTimeout(pt);pt=setTimeout(push,600)}
const sync=ok=>$('sync').textContent=ok?'Postępy zapisują się na Twoim koncie, więc widać je też na innym urządzeniu.':'Postępy są teraz zapisane tylko w tej przeglądarce.';

const isSaved=id=>!!S.saved[id]?.on;
const saveBtn=id=>`<button data-save="${id}" aria-pressed="${isSaved(id)}" class="${isSaved(id)?'full':''}">${isSaved(id)?'Zapisane':'Zapisz'}</button>`;
const deep=c=>`<a class="b" href="${c.l}" target="_blank" rel="noopener">Chcę głębiej</a>`;
const pic=c=>`<div class="pic"><svg viewBox="0 0 320 200" aria-hidden="true">${c.s}</svg></div>`;
const card=c=>`<section class="${c.t}" data-k="c-${c.id}" data-card="${c.id}"><div class="in">${pic(c)}<div class="kind">${TOPICS[c.t]}</div><h2>${c.h}</h2><p>${c.p}</p><p class="use">${c.u}</p><div class="row">${saveBtn(c.id)}${deep(c)}</div></div></section>`;
const film=c=>`<section class="film" data-k="c-${c.id}" data-card="${c.id}" data-film="${c.f}"><div class="box"><img src="v/${c.f}.jpg" alt="" loading="lazy"><button class="play" data-play aria-label="Odtwórz"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M5 2.5v19l16-9.500z"/></svg></button><button class="msg" data-loud hidden>Włącz dźwięk</button><div class="hud"><div class="kind">${TOPICS[c.t]}</div><h2>${c.h}</h2><div class="trk" data-seek><i></i></div><div class="row">${saveBtn(c.id)}<button data-info="${c.id}">Źródła</button><button data-ask="${c.id}">Pytanie</button></div></div><div class="ask" hidden></div></div></section>`;
const askHtml=c=>{const a=S.quiz[c.id];return `<div class="kind">${a?'Twoja odpowiedź':'Sprawdź się'}</div><h2>${c.q}</h2><div class="opts">${c.o.map((o,i)=>`<button data-quiz="${c.id}" data-i="${i}" ${a?'disabled':''} class="${a?(i===c.k?'ok':i===a.i?'bad':''):''}">${o}</button>`).join('')}</div><p aria-live="polite">${a?(a.i===c.k?'Dobrze. ':'Nie tym razem. ')+c.p:'Odpowiedz z pamięci.'}</p><div class="row">${a?'<button class="full" data-next>Następny</button>':''}<button data-again>Obejrzyj jeszcze raz</button></div>`};
const quiz=c=>{const a=S.quiz[c.id];return `<section class="${c.t}" data-k="q-${c.id}"><div class="in mid"><div class="kind">Pytanie z wcześniejszej karty</div><h2>${c.q}</h2><div class="opts">${c.o.map((o,i)=>`<button data-quiz="${c.id}" data-i="${i}" ${a?'disabled':''} class="${a?(i===c.k?'ok':i===a.i?'bad':''):''}">${o}</button>`).join('')}</div><p aria-live="polite">${a?(a.i===c.k?'Dobrze. ':'Nie tym razem. Poprawna odpowiedź jest zaznaczona. ')+c.h+'.':'Odpowiedz z pamięci, bez cofania.'}</p></div></section>`};
const review=c=>`<section class="${c.t}" data-k="r-${c.id}"><div class="in mid"><div class="kind">Powtórka</div><h2>${c.q}</h2><div data-ans><button class="full" data-show="${c.id}">Pokaż odpowiedź</button></div></div></section>`;
function end(){
  const d=day(),n=Object.values(S.seen).filter(x=>x.d===d).length,q=Object.entries(S.quiz).filter(([,x])=>x.d===d),ok=q.filter(([id,x])=>x.i===by(id).k).length,sv=Object.values(S.saved).filter(x=>x.on).length;
  const left=pool().filter(c=>!S.seen[c.id]).length;
  return `<div class="in mid"><h2>${left?'Na dziś wystarczy':'To już wszystkie filmy'}</h2><p>${left?'Kolejna porcja czeka jutro. Teraz odłóż telefon i opowiedz komuś jedną rzecz, którą pamiętasz.':'Zapisane będą wracać jako powtórki. Nowe trzeba dopisać: poproś o nie Claude i podaj tematy.'}</p><div class="stats"><div><b>${n}</b>obejrzane dziś</div><div><b>${ok}/${q.length}</b>dobrych odpowiedzi</div><div><b>${sv}</b>zapisanych</div></div><div class="row"><button class="full" data-open="S">Przejrzyj zapisane</button></div></div>`}

let plan=[],built='',cur=0,revs=[];
function build(keep){
  const d=day(),key=keep&&feed.children[cur]?.dataset.k;
  if(built!==d||!keep)revs=Object.keys(S.saved).filter(id=>S.saved[id].on&&S.saved[id].due<=d&&S.seen[id]?.d!==d).slice(0,5);
  else revs=revs.filter(id=>S.saved[id]?.on&&S.saved[id].due<=d);
  built=d;
  const done=Object.keys(S.seen).filter(id=>S.seen[id].d===d).sort((a,b)=>S.seen[a].t-S.seen[b].t);
  const next=pool().filter(c=>!S.seen[c.id]).slice(0,Math.max(0,S.prefs.limit-done.length)).map(c=>c.id);
  plan=[...done,...next];
  let h=revs.map(id=>review(by(id))).join('');
  let txt=[];plan.forEach(id=>{const c=by(id);if(c.f)h+=film(c);else{h+=card(c);txt.push(c);if(txt.length%3===0)h+=quiz(txt.at(-3))}});
  halt();
  feed.innerHTML=h+`<section class="koniec" data-k="end">${end()}</section>`;
  [...feed.children].forEach(s=>seer.observe(s));
  const all=[...feed.children];
  let at=key?all.findIndex(s=>s.dataset.k===key):-1;
  if(at<0)at=revs.length?0:all.findIndex(s=>s.dataset.card?!S.seen[s.dataset.card]:s.dataset.k==='end'||(s.dataset.k[0]==='q'&&!S.quiz[s.dataset.k.slice(2)]));
  feed.style.scrollBehavior='auto';feed.scrollTop=all[at].offsetTop;feed.style.scrollBehavior='';
  show(at)}
let timer;
// ---------- jeden odtwarzacz przenoszony między filmami: iPhone pamięta zgodę na dźwięk dla elementu
const V=document.createElement('video');V.playsInline=true;V.setAttribute('playsinline','');V.preload='auto';V.hidden=true;
const blobs={};let at=null,paused=false,blessed=false;
const load=f=>blobs[f]??=fetch('v/'+f+'.mp4').then(r=>{if(!r.ok)throw 0;return r.blob()}).then(b=>URL.createObjectURL(b)).catch(()=>{delete blobs[f];return null});
const q$=(c,s=at)=>s?.querySelector(c);
function halt(){V.pause();V.hidden=true;V.remove();if(at){q$('.play').hidden=false;q$('.msg').hidden=true}at=null}
async function run(){const s=at;if(!s)return;paused=false;V.hidden=false;q$('.play').hidden=true;
  try{V.muted=false;await V.play();blessed=true;q$('.msg',s).hidden=true}
  catch(e){if(at!==s||e.name==='AbortError')return;
    try{V.muted=true;await V.play();if(at===s)q$('.msg').hidden=false}catch{if(at===s){V.hidden=true;q$('.play').hidden=false}}}}
async function start(s){
  if(at===s)return;halt();at=s;const f=s.dataset.film,box=q$('.box');q$('.ask').hidden=true;
  // bez czekania: adres pliku od razu, a gotowa kopia z pamięci, jeśli już jest
  V.src=s._u||'v/'+f+'.mp4';box.insertBefore(V,q$('.play'));
  const nx=[...feed.children].slice([...feed.children].indexOf(s)+1).find(x=>x.dataset.film);
  if(nx)setTimeout(()=>{if(at===s)load(nx.dataset.film).then(u=>{if(u)nx._u=u})},2500);
  run()}
V.addEventListener('error',async()=>{const s=at;if(!s||s._u||s._t)return;s._t=1;const u=await load(s.dataset.film);if(u&&at===s){s._u=u;V.src=u;run()}else if(at===s){q$('.msg').hidden=false;q$('.msg').textContent='Film się nie wczytał. Spróbuj ponownie';s._t=0}});
V.addEventListener('timeupdate',()=>{if(!at||!V.duration)return;q$('.trk i').style.backgroundSize=100*V.currentTime/V.duration+'% 100%';
  const id=at.dataset.card;if(V.currentTime>8&&!V.muted&&!S.seen[id]){S.seen[id]={d:day(),t:Date.now()};save()}});
const ask=()=>{V.pause();const a=q$('.ask');a.innerHTML=askHtml(by(at.dataset.card));a.hidden=false};
V.addEventListener('ended',()=>{if(!at)return;const id=at.dataset.card;if(!S.seen[id]){S.seen[id]={d:day(),t:Date.now()};save()}ask()});
function show(i){
  cur=i;const s=feed.children[i];if(!s)return;
  document.body.className=s.className;
  const n=plan.indexOf(s.dataset.card);
  if(n>=0)$('cnt').textContent=`${n+1} z ${plan.length}`;
  else $('cnt').textContent=s.dataset.k==='end'?'Koniec':s.dataset.k[0]==='r'?'Powtórka':'Pytanie';
  $('bar').style.width=100*(i+1)/feed.children.length+'%';
  if(s.dataset.k==='end')s.innerHTML=end();
  clearTimeout(timer);
  const id=s.dataset.card;
  if(s.dataset.film)start(s);else halt();
  if(id&&!s.dataset.film&&!S.seen[id])timer=setTimeout(()=>{if(document.hidden)return;S.seen[id]={d:day(),t:Date.now()};save()},1500)}
const seer=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const i=[...feed.children].indexOf(e.target);if(i>=0&&i!==cur)show(i)}}),{root:feed,rootMargin:'-49% 0px -49% 0px'});
const go=n=>feed.children[Math.max(0,Math.min(feed.children.length-1,cur+n))].scrollIntoView();

function list(){
  const ids=Object.keys(S.saved).filter(isSaved).sort((a,b)=>S.saved[b].t-S.saved[a].t);
  $('lS').innerHTML=ids.length?ids.map(id=>{const c=by(id);return `<details class="${c.t}"><summary>${c.h}</summary><div><p>${c.p}</p>${c.u?`<p class="use">${c.u}</p>`:''}<div class="row">${c.f?`<button class="full" data-watch="${id}">Obejrzyj</button>`:''}${saveBtn(id)}${c.l?deep(c):''}</div></div></details>`}).join(''):'<p>Nic tu jeszcze nie ma. Naciśnij „Zapisz” przy filmie, a wróci do Ciebie jako powtórka następnego dnia.</p>'}
function prefs(){
  $('fT').innerHTML='<legend>Tematy</legend>'+Object.entries(TOPICS).map(([k,v])=>`<label><input type="checkbox" id="t-${k}" value="${k}" ${S.prefs.topics.includes(k)?'checked':''}>${v}</label>`).join('');
  $('fL').innerHTML='<legend>Nowych filmów dziennie</legend>'+LIMITS.map(n=>`<label><input type="radio" name="lim" id="l-${n}" value="${n}" ${S.prefs.limit===n?'checked':''}>${n}</label>`).join('');
  $('fK').innerHTML=`<legend>Dodatkowo</legend><label><input type="checkbox" id="k-cards" ${S.prefs.cards?'checked':''}>Karty do czytania</label>`}
let armed=false;
function open(k){if(at){V.pause();q$('.play').hidden=false}if(k==='S')list();else{prefs();armed=false;$('bR').textContent='Zacznij od nowa'}$('d'+k).showModal()}

document.addEventListener('click',e=>{
  const b=e.target.closest('button');
  if(!b&&at&&e.target.closest('.box')&&!e.target.closest('.hud,.ask')){if(V.paused)run();else{V.pause();paused=true;q$('.play').hidden=false}return}
  if(e.target.tagName==='DIALOG')return e.target.close();
  if(!b)return;const D=b.dataset;
  if('close' in D)b.closest('dialog').close();
  else if(D.open)open(D.open);
  else if('play' in D){const s=b.closest('section');if(at!==s)start(s);else run()}
  else if('loud' in D){if(V.error){V.load()}else V.currentTime=0;b.hidden=true;b.textContent='Włącz dźwięk';run()}
  else if('next' in D)go(1);
  else if('again' in D){q$('.ask').hidden=true;V.currentTime=0;run()}
  else if(D.ask)ask();
  else if(D.info){const c=by(D.info);V.pause();q$('.play').hidden=false;$('iH').textContent=c.h;$('iP').textContent=c.p;$('iS').textContent='Źródła: '+c.src+(c.t==='zdrowie'?'. Materiał edukacyjny, nie porada lekarska.':'');$('iL').innerHTML=c.l?deep(c):'';$('dI').showModal()}
  else if(D.watch){$('dS').close();let s=[...feed.children].find(x=>x.dataset.card===D.watch);if(!s){const x=document.createElement('div');x.innerHTML=film(by(D.watch));s=x.firstChild;feed.insertBefore(s,feed.children[cur+1]||null);seer.observe(s)}s.scrollIntoView()}
  else if(D.save){const id=D.save,on=!isSaved(id);S.saved[id]={on,step:0,due:day(1),t:Date.now()};save();
    document.querySelectorAll(`[data-save="${id}"]`).forEach(x=>{x.textContent=on?'Zapisane':'Zapisz';x.className=on?'full':'';x.setAttribute('aria-pressed',on)})}
  else if(D.quiz){const c=by(D.quiz);S.quiz[c.id]={i:+D.i,d:day(),t:Date.now()};save();if(b.closest('.ask')){b.closest('.ask').innerHTML=askHtml(c);return}const s=b.closest('section'),x=document.createElement('div');x.innerHTML=quiz(c);s.innerHTML=x.firstChild.innerHTML}
  else if(D.show){const c=by(D.show);b.parentNode.innerHTML=`<div class="list"><p><b>${c.o[c.k]}.</b> ${c.p}</p><div class="row"><button class="full" data-rate="1" data-id="${c.id}">Pamiętam</button><button data-rate="0" data-id="${c.id}">Nie pamiętam</button></div></div>`}
  else if(D.rate){const o=S.saved[D.id]||{step:0},step=+D.rate?Math.min(STEPS.length-1,(o.step||0)+1):0,n=STEPS[step];
    S.saved[D.id]={on:true,step,due:day(n),t:Date.now()};save();b.parentNode.innerHTML=`<p class="use">${n===1?'Wróci jutro.':`Wróci za ${n} dni.`}</p>`}
});
$('bS').onclick=()=>open('S');$('bU').onclick=()=>open('U');
$('dU').addEventListener('change',e=>{
  const t=[...$('fT').querySelectorAll(':checked')].map(x=>x.value);
  if(!t.length){e.target.checked=true;return}
  S.prefs={t:Date.now(),v:2,cards:$('k-cards').checked,topics:t,limit:+$('fL').querySelector(':checked').value};save();build(true)});
$('bR').onclick=()=>{if(!armed){armed=true;$('bR').textContent='Na pewno? Usuń postępy i zapisane';return}
  const p=S.prefs;S=fresh();S.epoch=Date.now();S.prefs=p;save();$('dU').close();build(false)};
let drag=false;const seek=e=>{const r=q$('.trk').getBoundingClientRect();if(V.duration)V.currentTime=V.duration*Math.max(0,Math.min(1,(e.clientX-r.left)/r.width))};
document.addEventListener('pointerdown',e=>{if(at&&e.target.closest('[data-seek]')){drag=true;seek(e)}});
document.addEventListener('pointermove',e=>{if(drag&&at)seek(e)});for(const n of['pointerup','pointercancel'])document.addEventListener(n,()=>drag=false);
addEventListener('keydown',e=>{if(document.querySelector('dialog[open]')||e.target.closest?.('button,a')&&e.key===' ')return;
  if(['ArrowDown','PageDown',' ','j'].includes(e.key)){e.preventDefault();go(1)}
  if(['ArrowUp','PageUp','k'].includes(e.key)){e.preventDefault();go(-1)}});
document.addEventListener('visibilitychange',()=>{if(document.hidden){V.pause();if(at)q$('.play').hidden=false;return}if(built!==day())build(false);else show(cur)});

sync(false);build(false);
(async()=>{try{
  const [db,user]=await Promise.all([window.claude?.use('db'),window.claude?.use('user')]);
  if(!db||!user)return;
  const id=await user.id();if(!id)return;
  ref=db.doc('data/users/'+id+'/state');
  ref.onSnapshot(sn=>{
    if(sn.metadata?.fromCache)return;
    const r=sn.exists?sn.data():{},first=!ready;ready=true;
    const ahead=newer(S,r),behind=newer(merge(fresh(),r),S);
    if(behind){S=merge(S,r);try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}build(!first)}
    sync(true);if(ahead)push();
  },()=>sync(false));
}catch{sync(false)}})();
}
