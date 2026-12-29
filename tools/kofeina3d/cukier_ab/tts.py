import json,os,subprocess,sys,time,urllib.request,concurrent.futures as cf,hashlib
import numpy as np
VOICE=os.environ.get('VOICE','pl-PL-Grant:MAI-Voice-2.1')
# (scena, tekst do napisów, tekst dla lektora lub None)
L=[
(0, 'hook', 'Biała bułka może podnieść cukier szybciej niż jabłko.', None),
(1, 'hook', 'A przecież to cukier złożony!', None),
(2, 'chain', 'Glukoza i fruktoza to cukry proste. Skrobia to długi łańcuch glukozy.', None),
(3, 'chain', 'Enzymy tną go na kawałki i do krwi trafia ta sama glukoza.', None),
(4, 'gi', 'Indeks glikemiczny: biała bułka 75, cukier stołowy 65, jabłko 36, kasza jęczmienna 28.', 'Indeks glikemiczny: biała bułka siedemdziesiąt pięć, cukier stołowy sześćdziesiąt pięć, jabłko trzydzieści sześć, kasza jęczmienna dwadzieścia osiem.'),
(5, 'gi', 'Liczy się nie nazwa, tylko błonnik, ilość i to, z czym jesz.', None),
(6, 'A', 'Oto sposób A: słodki napój, biała bułka i pączek.', 'Oto sposób A: słodki napój, biała bułka i pączek.'),
(7, 'B', 'A oto sposób B: kasza, warzywa, jajko i cały owoc.', 'A oto sposób B: kasza, warzywa, jajko i cały owoc.'),
(8, 'chart', 'Po 30 minutach w A cukier ostro rośnie. W B rośnie łagodniej.', 'Po trzydziestu minutach w A cukier ostro rośnie. W B rośnie łagodniej.'),
(9, 'chart', 'Po 2–3 godzinach w A może przyjść zjazd i głód. W B zwykle dłużej czujesz sytość.', 'Po dwóch, trzech godzinach w A może przyjść zjazd i głód. W B zwykle dłużej czujesz sytość.'),
(10, 'day', 'Przez cały dzień A to huśtawka, a B to łagodne fale.', None),
(11, 'weeks', 'Po kilku tygodniach: u osób z cukrzycą dieta o niskim indeksie, jak B, obniżała średni cukier i zły cholesterol.', None),
(12, 'years', 'Po latach: jeden, dwa słodkie napoje dziennie wiążą się z ryzykiem cukrzycy typu 2 wyższym o 26%.', 'Po latach: jeden, dwa słodkie napoje dziennie wiążą się z ryzykiem cukrzycy typu drugiego wyższym o dwadzieścia sześć procent.'),
(13, 'heart', 'A dużo błonnika wiąże się z mniejszym ryzykiem chorób serca.', None),
(14, 't1', 'Co robić? Po pierwsze: najpierw warzywa i białko, a pieczywo na końcu.', None),
(15, 't2', 'Po drugie: cały owoc zamiast soku i woda zamiast słodkiego napoju.', None),
(16, 't3', 'Po trzecie: pełne ziarno i co najmniej 25 gramów błonnika dziennie.', 'Po trzecie: pełne ziarno i co najmniej dwadzieścia pięć gramów błonnika dziennie.'),
(17, 't4', 'Po czwarte: kilka minut spaceru po jedzeniu.', None),
(18, 't5', 'A słodycze? Mała porcja po posiłku, zamiast na pusty żołądek.', None),
(19, 'end', 'Zacznij od jednej zmiany. Którą wybierasz?', None),
]
ID=[l[0] for l in L];L=[l[1:] for l in L]
def tts(i):
    s=L[i][2] or L[i][1]; p=f"tts/{i:02d}_{hashlib.md5((VOICE+'28'+s).encode()).hexdigest()[:8]}.mp3"
    if not os.path.exists(p):
        x=f"<speak version='1.0' xml:lang='pl-PL'><voice name='{VOICE}'><prosody rate='+28%'>{s}</prosody></voice></speak>".encode()
        for k in range(5):
            try:
                r=urllib.request.Request('https://eastus.tts.speech.microsoft.com/cognitiveservices/v1',data=x,method='POST',headers={'Ocp-Apim-Subscription-Key':'proxy-injected','Content-Type':'application/ssml+xml','X-Microsoft-OutputFormat':'audio-24khz-96kbitrate-mono-mp3','User-Agent':'tts'})
                d=urllib.request.urlopen(r,timeout=60).read(); assert len(d)>2000; open(p,'wb').write(d);break
            except Exception as e: print(i,k,e); time.sleep(4*(k+1))
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-af','atempo=1.13','-ar','48000','-ac','1','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).copy()
SR=48000
def trim(a):
    a=a.copy()
    e=np.abs(a); w=480; r=np.array([e[k:k+w].max() for k in range(0,len(a),w)]); ok=np.where(r>.012)[0]
    a=a[max(0,ok[0]*w-3800):min(len(a),(ok[-1]+1)*w+2400)]
    # skróć ciche przerwy w środku zdania do 0,17 s
    r=np.array([np.abs(a[k:k+w]).max() for k in range(0,len(a),w)]);q=r<.012;out=[];k=0;f=240
    while k<len(q):
        j=k
        while j<len(q) and q[j]==q[k]: j+=1
        seg=a[k*w:j*w]
        if q[k] and 0<k and j<len(q) and len(seg)>.2*SR: h=int(.085*SR); seg=np.concatenate([seg[:h]*np.r_[np.ones(h-f),np.linspace(1,0,f)],seg[-h:]*np.r_[np.linspace(0,1,f),np.ones(h-f)]])
        out.append(seg);k=j
    return np.concatenate(out)
with cf.ThreadPoolExecutor(3) as ex: A=[trim(a) for a in ex.map(tts,range(len(L)))]
t=.12; out=[];tl=[];ps=None
buf=np.zeros(SR*200,np.float32)
for i,(l,a) in enumerate(zip(L,A)):
    if ps and l[0]!=ps: t+=.04
    elif ps: t+=.04
    if ID[i]==99: t+=.4
    ps=l[0]; a=a*(.16/ (np.sqrt(np.mean(a[np.abs(a)>.01]**2))+1e-9)); k=int(t*SR); buf[k:k+len(a)]+=a
    tl.append(dict(id=ID[i],sc=l[0],text=l[1],a=round(t,3),b=round(t+len(a)/SR,3))); t+=len(a)/SR
total=t+1.5; buf=buf[:int(total*SR)]; np.save('voice.npy',buf)
env=[float(np.sqrt(np.mean(buf[int(f/30*SR):int((f+1)/30*SR)]**2))) for f in range(int(total*30))]
json.dump(dict(total=total,lines=tl,env=[round(min(1,e/.24),3) for e in env]),open('tl.json','w'),ensure_ascii=False)
import wave
with wave.open('voice.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(buf,-1,1)*32767).astype('<i2').tobytes())
for l in tl: print(l)
print('total',total)
