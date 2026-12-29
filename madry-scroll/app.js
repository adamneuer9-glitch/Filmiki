{
const $=i=>document.getElementById(i),feed=$('feed'),KEY='madry-scroll-v1';
const TOPICS={psychologia:'Psychologia',biznes:'Biznes',historia:'Historia',nauka:'Nauka'};
const LIMITS=[5,10,15],STEPS=[1,3,7,21,60];
const day=(add=0)=>{const d=new Date();d.setDate(d.getDate()+add);return [d.getFullYear(),d.getMonth()+1,d.getDate()].map(n=>String(n).padStart(2,'0')).join('-')};
const by=id=>CARDS.find(c=>c.id===id);
const fresh=()=>({epoch:0,seen:{},saved:{},quiz:{},prefs:{t:0,limit:10,topics:Object.keys(TOPICS)}});
let S=fresh();
try{S=Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch{}

// Łączenie zapisów z dwóch urządzeń: przy każdym wpisie wygrywa nowszy
function merge(a,b){
  const e=Math.max(a.epoch||0,b.epoch||0),o={epoch:e,prefs:(b.prefs?.t||0)>(a.prefs?.t||0)?b.prefs:a.prefs};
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
const quiz=c=>{const a=S.quiz[c.id];return `<section class="${c.t}" data-k="q-${c.id}"><div class="in mid"><div class="kind">Pytanie z wcześniejszej karty</div><h2>${c.q}</h2><div class="opts">${c.o.map((o,i)=>`<button data-quiz="${c.id}" data-i="${i}" ${a?'disabled':''} class="${a?(i===c.k?'ok':i===a.i?'bad':''):''}">${o}</button>`).join('')}</div><p aria-live="polite">${a?(a.i===c.k?'Dobrze. ':'Nie tym razem. Poprawna odpowiedź jest zaznaczona. ')+c.h+'.':'Odpowiedz z pamięci, bez cofania.'}</p></div></section>`};
const review=c=>`<section class="${c.t}" data-k="r-${c.id}"><div class="in mid"><div class="kind">Powtórka zapisanej karty</div><h2>${c.q}</h2><div data-ans><button class="full" data-show="${c.id}">Pokaż odpowiedź</button></div></div></section>`;
function end(){
  const d=day(),n=Object.values(S.seen).filter(x=>x.d===d).length,q=Object.entries(S.quiz).filter(([,x])=>x.d===d),ok=q.filter(([id,x])=>x.i===by(id).k).length,sv=Object.values(S.saved).filter(x=>x.on).length;
  const left=CARDS.filter(c=>S.prefs.topics.includes(c.t)&&!S.seen[c.id]).length;
  return `<div class="in mid"><h2>${left?'Na dziś wystarczy':'To już wszystkie karty'}</h2><p>${left?'Kolejna porcja czeka jutro. Teraz odłóż telefon i opowiedz komuś jedną rzecz, którą pamiętasz.':'Zapisane karty będą wracać jako powtórki. Nowe trzeba dopisać: poproś o nie Claude i podaj tematy.'}</p><div class="stats"><div><b>${n}</b>kart dziś</div><div><b>${ok}/${q.length}</b>dobrych odpowiedzi</div><div><b>${sv}</b>zapisanych</div></div><div class="row"><button class="full" data-open="S">Przejrzyj zapisane</button></div></div>`}

let plan=[],built='',cur=0,revs=[];
function build(keep){
  const d=day(),key=keep&&feed.children[cur]?.dataset.k;
  if(built!==d||!keep)revs=Object.keys(S.saved).filter(id=>S.saved[id].on&&S.saved[id].due<=d&&S.seen[id]?.d!==d).slice(0,5);
  else revs=revs.filter(id=>S.saved[id]?.on&&S.saved[id].due<=d);
  built=d;
  const done=Object.keys(S.seen).filter(id=>S.seen[id].d===d).sort((a,b)=>S.seen[a].t-S.seen[b].t);
  const next=CARDS.filter(c=>S.prefs.topics.includes(c.t)&&!S.seen[c.id]).slice(0,Math.max(0,S.prefs.limit-done.length)).map(c=>c.id);
  plan=[...done,...next];
  let h=revs.map(id=>review(by(id))).join('');
  plan.forEach((id,i)=>{h+=card(by(id));if(i%3===2)h+=quiz(by(plan[i-2]))});
  feed.innerHTML=h+`<section class="koniec" data-k="end">${end()}</section>`;
  [...feed.children].forEach(s=>seer.observe(s));
  const all=[...feed.children];
  let at=key?all.findIndex(s=>s.dataset.k===key):-1;
  if(at<0)at=revs.length?0:all.findIndex(s=>s.dataset.card?!S.seen[s.dataset.card]:s.dataset.k==='end'||(s.dataset.k[0]==='q'&&!S.quiz[s.dataset.k.slice(2)]));
  feed.style.scrollBehavior='auto';feed.scrollTop=all[at].offsetTop;feed.style.scrollBehavior='';
  show(at)}
let timer;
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
  if(id&&!S.seen[id])timer=setTimeout(()=>{if(document.hidden)return;S.seen[id]={d:day(),t:Date.now()};save()},1500)}
const seer=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const i=[...feed.children].indexOf(e.target);if(i>=0&&i!==cur)show(i)}}),{root:feed,rootMargin:'-49% 0px -49% 0px'});
const go=n=>feed.children[Math.max(0,Math.min(feed.children.length-1,cur+n))].scrollIntoView();

function list(){
  const ids=Object.keys(S.saved).filter(isSaved).sort((a,b)=>S.saved[b].t-S.saved[a].t);
  $('lS').innerHTML=ids.length?ids.map(id=>{const c=by(id);return `<details class="${c.t}"><summary>${c.h}</summary><div><p>${c.p}</p><p class="use">${c.u}</p><div class="row">${saveBtn(id)}${deep(c)}</div></div></details>`}).join(''):'<p>Nic tu jeszcze nie ma. Naciśnij „Zapisz” na karcie, a wróci do Ciebie jako powtórka następnego dnia.</p>'}
function prefs(){
  $('fT').innerHTML='<legend>Tematy</legend>'+Object.entries(TOPICS).map(([k,v])=>`<label><input type="checkbox" id="t-${k}" value="${k}" ${S.prefs.topics.includes(k)?'checked':''}>${v}</label>`).join('');
  $('fL').innerHTML='<legend>Nowych kart dziennie</legend>'+LIMITS.map(n=>`<label><input type="radio" name="lim" id="l-${n}" value="${n}" ${S.prefs.limit===n?'checked':''}>${n}</label>`).join('')}
let armed=false;
function open(k){if(k==='S')list();else{prefs();armed=false;$('bR').textContent='Zacznij od nowa'}$('d'+k).showModal()}

document.addEventListener('click',e=>{
  const b=e.target.closest('button');
  if(e.target.tagName==='DIALOG')return e.target.close();
  if(!b)return;const D=b.dataset;
  if('close' in D)b.closest('dialog').close();
  else if(D.open)open(D.open);
  else if(D.save){const id=D.save,on=!isSaved(id);S.saved[id]={on,step:0,due:day(1),t:Date.now()};save();
    document.querySelectorAll(`[data-save="${id}"]`).forEach(x=>{x.textContent=on?'Zapisane':'Zapisz';x.className=on?'full':'';x.setAttribute('aria-pressed',on)})}
  else if(D.quiz){const c=by(D.quiz);S.quiz[c.id]={i:+D.i,d:day(),t:Date.now()};save();const s=b.closest('section'),x=document.createElement('div');x.innerHTML=quiz(c);s.innerHTML=x.firstChild.innerHTML}
  else if(D.show){const c=by(D.show);b.parentNode.innerHTML=`<div class="list"><p><b>${c.o[c.k]}.</b> ${c.p}</p><div class="row"><button class="full" data-rate="1" data-id="${c.id}">Pamiętam</button><button data-rate="0" data-id="${c.id}">Nie pamiętam</button></div></div>`}
  else if(D.rate){const o=S.saved[D.id]||{step:0},step=+D.rate?Math.min(STEPS.length-1,(o.step||0)+1):0,n=STEPS[step];
    S.saved[D.id]={on:true,step,due:day(n),t:Date.now()};save();b.parentNode.innerHTML=`<p class="use">${n===1?'Wróci jutro.':`Wróci za ${n} dni.`}</p>`}
});
$('bS').onclick=()=>open('S');$('bU').onclick=()=>open('U');
$('dU').addEventListener('change',e=>{
  const t=[...$('fT').querySelectorAll(':checked')].map(x=>x.value);
  if(!t.length){e.target.checked=true;return}
  S.prefs={t:Date.now(),topics:t,limit:+$('fL').querySelector(':checked').value};save();build(true)});
$('bR').onclick=()=>{if(!armed){armed=true;$('bR').textContent='Na pewno? Usuń postępy i zapisane';return}
  const p=S.prefs;S=fresh();S.epoch=Date.now();S.prefs=p;save();$('dU').close();build(false)};
addEventListener('keydown',e=>{if(document.querySelector('dialog[open]')||e.target.closest?.('button,a')&&e.key===' ')return;
  if(['ArrowDown','PageDown',' ','j'].includes(e.key)){e.preventDefault();go(1)}
  if(['ArrowUp','PageUp','k'].includes(e.key)){e.preventDefault();go(-1)}});
document.addEventListener('visibilitychange',()=>{if(document.hidden)return;if(built!==day())build(false);else show(cur)});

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
