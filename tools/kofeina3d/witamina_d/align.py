import json,difflib,re,importlib.util
tl=json.load(open('tl.json'));wh=json.load(open('wh.json'))
n=lambda s:re.sub(r'[^0-9a-ząćęłńóśźż]','',s.lower().replace(':00',''))
SP={'d3':'de trzy','d':'de','2021':'dwa tysiące dwudziesty pierwszy','37':'trzydzieści siedem','8':'osiem procent','2025':'dwa tysiące dwudziesty piąty','64':'sześćdziesiąt cztery','10002000':'od tysiąca do dwóch tysięcy','4000':'cztery tysiące','cox':'koks','2030':'dwudziestu trzydziestu','12':'jednej dwóch','46':'cztery do sześciu','1200':'tysiąc dwieście','3':'trzy','75':'siedemdziesiąt pięć','65':'sześćdziesiąt pięć','36':'trzydzieści sześć','28':'dwadzieścia osiem','30':'trzydziestu','26':'dwadzieścia sześć procent','sglt1':'es gie el te jeden','glut5':'glut pięć','glut4':'glut cztery','who':'wu ha o','50':'pięćdziesięciu','25':'dwadzieścia pięć','23':'dwóch trzech','45':'czterdziestu pięciu','15':'piętnastu','2':'dwóch','5':'pięciu','16':'szesnastej','21':'dwudziestej pierwszej','400':'czterystu','4':'czterech','6':'sześć','200':'dwieście','a1':'a jeden','a2a':'a dwa a','cyp1a2':'cyp jeden a dwa'}
toks=[(i,t) for i,l in enumerate(tl['lines']) for t in l['text'].split()]
A=[n(t) for _,t in toks];B=[n(w[0]) for w in wh]
tm=[None]*len(toks);sm=difflib.SequenceMatcher(None,A,B,autojunk=False);m=0
for op,a1,a2,b1,b2 in sm.get_opcodes():
    if op=='equal' or (op=='replace' and a2-a1==b2-b1):
        for k in range(a2-a1): tm[a1+k]=[wh[b1+k][1],wh[b1+k][2]];m+=1
print('dopasowane',m,'/',len(toks))
for i,l in enumerate(tl['lines']):
    ix=[k for k,(j,_) in enumerate(toks) if j==i];ws=[]
    for q,k in enumerate(ix):
        if tm[k] is None:
            p=next((tm[j][1] for j in reversed(ix[:q]) if tm[j]),l['a']);r=[j for j in ix[q:] if tm[j]];e=tm[r[0]][0] if r else l['b'];c=(ix.index(r[0]) if r else len(ix))-q;tm[k]=[p,p+(e-p)/c]
        a,b=tm[k];a=min(max(a,l['a']),l['b']-.1);b=min(max(b,a+.08),l['b']);ws.append(dict(w=toks[k][1],a=round(a,3),b=round(b,3),s=SP.get(n(toks[k][1]),toks[k][1])))
    for p,q in zip(ws,ws[1:]):
        if q['a']<p['a']+.05:q['a']=round(p['a']+.05,3)
        p['b']=q['a'] if q['a']-p['b']<.25 else p['b']
    l['words']=ws
json.dump(tl,open('tl.json','w'),ensure_ascii=False)
