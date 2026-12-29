import json,os,subprocess,sys,time,urllib.request,concurrent.futures as cf,hashlib
import numpy as np
VOICE=os.environ.get('VOICE','pl-PL-Grant:MAI-Voice-2.1')
# (scena, tekst do napisów, tekst dla lektora lub None)
L=[
(0, 'x', 'Melatonina to nie jest tabletka nasenna.', None),
(1, 'x', 'To hormon nocy. Mówi ciału jedno: zrobiło się ciemno.', None),
(2, 'x', 'Gdy gaśnie światło, szyszynka w mózgu zaczyna ją wypuszczać.', None),
(3, 'x', 'Krew niesie sygnał po całym ciele. Robisz się senny.', None),
(4, 'x', 'Ale jasne światło wieczorem ten sygnał osłabia.', None),
(5, 'x', 'Tabletka przesuwa zegar w mózgu. Nie wyłącza cię jak lek nasenny.', None),
(6, 'x', 'Ile daje? W badaniach zasypiano średnio o 7 minut szybciej.', 'Ile daje? W badaniach zasypiano średnio o siedem minut szybciej.'),
(7, 'x', 'Najczęstszy problem: bierzesz ją tuż przed snem i czekasz na cud.', None),
(8, 'x', 'Nowsza analiza wskazuje, że lepiej działa kilka godzin wcześniej.', None),
(9, 'x', 'Drugi problem to jakość. W USA zbadano 25 żelków z melatoniną.', 'Drugi problem to jakość. W Stanach zbadano dwadzieścia pięć żelków z melatoniną.'),
(10, 'x', 'Aż 22 miały złą dawkę na etykiecie. Jeden nie miał jej wcale.', 'Aż dwadzieścia dwa miały złą dawkę na etykiecie. Jeden nie miał jej wcale.'),
(11, 'x', 'Oto sposób A: telefon w łóżku, mocne światło i coraz większa dawka.', None),
(12, 'x', 'A oto sposób B: ciemno, stała pora snu i mała dawka z apteki.', None),
(13, 'x', 'Najbardziej przydaje się przy zmianie strefy czasowej i rozregulowanym zegarze.', None),
(14, 'x', 'A czego nauka nie wie? Jak działa brana latami, zwłaszcza u dzieci.', None),
(15, 'x', 'Nie śpisz od tygodni? Szukaj przyczyny z lekarzem, a nie większej dawki.', None),
(16, 'x', 'O której dziś odkładasz telefon?', None),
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
