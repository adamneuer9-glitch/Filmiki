// node --test madry-scroll/test/
const t=require('node:test'),A=require('node:assert'),D=require('../dobor.js');
const NOW=Date.parse('2026-12-31T12:00:00Z'),H=36e5,DAY=24*H;
const mk=(id,tm,g,n='2026-12-30',st='s'+id)=>({id,t:tm,g,n,st});
const F=[];for(let i=0;i<10;i++){F.push(mk('a'+i,'zdrowie',['skóra']));F.push(mk('b'+i,'biznes',['pieniądze']));F.push(mk('c'+i,'nauka',['kosmos']))}
const S0=()=>({seen:{},w:{},like:{},rep:{},rate:{},note:{},no:{},saved:{},quiz:{},mem:{}});
const see=(S,id,p=1,ago=5*H,seen=p>.3)=>{S.w[id]={p,n:1,t:NOW-ago};if(seen)S.seen[id]={d:'x',t:NOW-ago}};
const run=(S,n,pool=F)=>{const used=new Set(),out=[];let last=null;for(let i=0;i<n;i++){const c=D.pickNew(S,F,{pool,used,last,i,now:NOW,rnd:()=>.5});if(!c)break;used.add(c.id);last=c;out.push(c)}return out};
const fan=()=>{const S=S0();for(let i=0;i<3;i++){see(S,'a'+i,1,(5+i)*H);S.like['a'+i]={on:true,t:NOW-5*H};see(S,'b'+i,.05,(20+i)*H)}return S};
t('lubiany temat pojawia się częściej niż pomijany',()=>{const L=run(fan(),9),n=x=>L.filter(c=>c.t===x).length;A.ok(n('zdrowie')>n('biznes'),`${n('zdrowie')} vs ${n('biznes')}`)});
t('obejrzane nie wracają jako nowe, nic się nie dubluje',()=>{const S=fan(),L=run(S,99);A.ok(L.every(c=>!S.seen[c.id]));A.equal(new Set(L.map(c=>c.id)).size,L.length)});
t('przewinięty wraca dopiero po świeżych i po 3 dniach, dwa razy przewinięty nigdy',()=>{const S=S0();see(S,'a0',.05,H);see(S,'a1',.05,4*DAY);see(S,'a2',.05,9*DAY);S.w.a2.n=2;const L=run(S,99).map(c=>c.id);A.equal(L.at(-1),'a1');A.ok(!L.includes('a0')&&!L.includes('a2'));A.equal(D.isNew(S,F[0],NOW),false)});
t('„nie interesuje mnie” wyklucza film z nowych i z powtórek',()=>{const S=S0();S.no.a3={on:true,t:NOW};A.ok(!run(S,99).some(c=>c.id==='a3'));for(const c of F)see(S,c.id,1,30*DAY);A.ok(!D.replays(S,{pool:F,used:new Set(),now:NOW}).some(c=>c.id==='a3'))});
t('jest miejsce na odkrywanie: pojawia się temat bez żadnych sygnałów',()=>A.ok(run(fan(),6).some(c=>c.t==='nauka')));
t('nie ma dwóch takich samych tematów pod rząd, gdy jest wybór',()=>{const L=run(S0(),12);for(let i=1;i<12;i++)A.notEqual(L[i].t,L[i-1].t)});
t('powtórki: świeżo obejrzane i nisko ocenione na końcu albo wcale',()=>{const S=S0();see(S,'a0',1,DAY);see(S,'a1',1,20*DAY);see(S,'a2',1,20*DAY);S.rate.a2={s:1,w:[],t:NOW};const L=D.replays(S,{pool:F,used:new Set(),now:NOW,rnd:()=>.5}).map(c=>c.id);A.deepEqual(L,['a1','a0'])});
t('słaby głos nie karze tematu tak jak nuda',()=>{const g=w=>{const S=S0();see(S,'b0');see(S,'c0');see(S,'a0');S.rate.a0={s:1,w:[w],t:NOW};return D.fit(D.learn(S,F,NOW),F[3])};A.ok(g(5)>g(2))});
t('serduszko z krótką powtórką to dalej plus',()=>{const S=S0();see(S,'a0',.02);S.like.a0={on:true,t:NOW};A.ok(D.signal(S,'a0')>=3)});
t('dobór niczego nie zmienia w zapisie i działa na pustym',()=>{const S=fan(),b=JSON.stringify(S);run(S,30);D.replays(S,{pool:F,used:new Set(),now:NOW});A.equal(JSON.stringify(S),b);A.ok(D.pickNew({},F,{pool:F,used:new Set(),i:0}))});
const dn=(...L)=>Object.fromEntries(L.map(d=>['2026-12-'+String(d).padStart(2,'0'),{on:true}]));
t('seria: kolejne dni, dziś jeszcze bez celu jej nie zeruje',()=>{A.equal(D.streak({},'2026-12-31'),0);A.equal(D.streak(dn(29,30,31),'2026-12-31'),3);A.equal(D.streak(dn(29,30),'2026-12-31'),2);A.equal(D.streak(dn(30,31),'2027-01-01'),2)});
t('seria: jeden opuszczony dzień wybaczony, dwa z rzędu lub dwa w tygodniu nie',()=>{A.equal(D.streak(dn(27,28,30,31),'2026-12-31'),4);A.equal(D.streak(dn(27,30,31),'2026-12-31'),2);A.equal(D.streak(dn(26,28,30,31),'2026-12-31'),3);A.equal(D.streak(dn(29),'2026-12-31'),1)});
