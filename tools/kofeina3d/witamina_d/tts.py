import json,os,subprocess,sys,time,urllib.request,concurrent.futures as cf,hashlib
import numpy as np
VOICE=os.environ.get('VOICE','pl-PL-Grant:MAI-Voice-2.1')
# (scena, tekst do napisów, tekst dla lektora lub None)
L=[
(0, 'x', 'Czy medycyna ukrywa prawdę o witaminie D3?', 'Czy medycyna ukrywa prawdę o witaminie de trzy?'),
(1, 'x', 'Nie. Badania są jawne, tylko wynik zaskakuje.', None),
(2, 'x', 'Promienie słońca tworzą w skórze witaminę D.', 'Promienie słońca tworzą w skórze witaminę de.'),
(3, 'x', 'Wątroba robi z niej zapas, a nerki formę aktywną.', None),
(4, 'x', 'Aktywna forma pomaga jelitom wchłaniać wapń. Dlatego potrzebują jej kości.', None),
(5, 'x', 'Komórki odporności też mają na nią czujniki. Stąd nadzieja, że chroni przed infekcjami.', None),
(6, 'x', 'Rok 2021: 37 badań i mały plus. Szansa infekcji niższa o około 8%.', 'Rok dwa tysiące dwudziesty pierwszy: trzydzieści siedem badań i mały plus. Szansa infekcji niższa o około osiem procent.'),
(7, 'x', 'Rok 2025: już ponad 64 tysiące osób. Ten mały plus przestał być pewny.', 'Rok dwa tysiące dwudziesty piąty: już ponad sześćdziesiąt cztery tysiące osób. Ten mały plus przestał być pewny.'),
(8, 'x', 'I nie widać, żeby większa dawka działała lepiej.', None),
(9, 'x', 'Ogromna dawka raz w roku u starszych kobiet? Było więcej upadków i złamań.', None),
(10, 'x', 'Nadmiar podnosi wapń we krwi. Grożą nudności, a nawet uszkodzenie nerek.', None),
(11, 'x', 'Oto sposób A: megadawki na własną rękę, bo tak napisał ktoś w internecie.', None),
(12, 'x', 'A oto sposób B: polskie wytyczne dla dorosłych to zwykle 1000–2000 jednostek dziennie.', 'A oto sposób B: polskie wytyczne dla dorosłych to zwykle od tysiąca do dwóch tysięcy jednostek dziennie.'),
(13, 'x', 'Górna granica dla dorosłych to 4000 jednostek, chyba że lekarz zaleci inaczej.', 'Górna granica dla dorosłych to cztery tysiące jednostek, chyba że lekarz zaleci inaczej.'),
(14, 'x', 'Efektu nie będzie od razu. Poziom we krwi rośnie tygodniami.', None),
(15, 'x', 'Masz niedobór? Wtedy uzupełnianie naprawdę ma sens.', None),
(16, 'x', 'A czego nauka nie wie? Komu dokładnie pomaga na odporność i jaki poziom jest najlepszy.', None),
(17, 'x', 'Bierzesz D3? Napisz, ile.', 'Bierzesz de trzy? Napisz, ile.'),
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
