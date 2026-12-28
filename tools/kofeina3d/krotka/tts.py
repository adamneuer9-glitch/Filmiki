import json,os,subprocess,sys,time,urllib.request,concurrent.futures as cf,hashlib
import numpy as np
VOICE=os.environ.get('VOICE','pl-PL-Grant:MAI-Voice-2.1')
# (scena, tekst do napisów, tekst dla lektora lub None)
L=[
(0,'hook','Kawa nie daje ci energii.',None),
(1,'hook','Ona blokuje receptory zmęczenia.',None),
(2,'hook','Zobacz, jak to działa.',None),
(3,'drink','Kofeina, czyli trimetyloksantyna, spływa do żołądka',None),
(4,'gut','i dalej, do jelita cienkiego.',None),
(5,'gut','Tam przez nabłonek kosmków dyfunduje prosto do krwi.',None),
(6,'gut','Po 45 minutach wchłanianie jest prawie pełne.','Po czterdziestu pięciu minutach wchłanianie jest prawie pełne.'),
(8,'blood','Jest lipofilna, więc przenika nawet barierę krew–mózg.','Jest lipofilna, więc przenika nawet barierę krew mózg.'),
(10,'syn','W mózgu przez cały dzień gromadzi się adenozyna.',None),
(11,'syn','Pobudza receptory A1 i A2A i wywołuje senność.','Pobudza receptory A jeden i A dwa A, i wywołuje senność.'),
(12,'syn2','Kofeina ma podobną budowę, więc zajmuje jej miejsce,',None),
(13,'syn2','ale receptora nie aktywuje. To antagonista kompetycyjny.',None),
(14,'body','Znika hamowanie neuronów i rośnie czujność.',None),
(16,'time','Najwyższe stężenie we krwi: od 15 minut do 2 godzin.','Najwyższe stężenie we krwi: od piętnastu minut do dwóch godzin.'),
(17,'time','W wątrobie rozkłada ją enzym CYP1A2. Okres półtrwania to średnio 5 godzin.','W wątrobie rozkłada ją enzym cyp jeden A dwa. Okres półtrwania to średnio pięć godzin.'),
(18,'half','Pijesz kawę o 16:00?','Pijesz kawę o szesnastej?'),
(19,'half','O 21:00 krąży jeszcze połowa,','O dwudziestej pierwszej krąży jeszcze połowa,'),
(20,'half','a o 2:00 w nocy jedna czwarta.','a o drugiej w nocy jedna czwarta.'),
(22,'crash','Gdy kofeina znika, adenozyna wraca na receptory. Stąd zjazd.',None),
(23,'dose','Limit dla zdrowego dorosłego: 400 miligramów dziennie.','Limit dla zdrowego dorosłego: czterysta miligramów dziennie.'),
(24,'dose','Dla kobiet w ciąży: 200.','Dla kobiet w ciąży: dwieście.'),
(25,'end','Ostatnia kawa? 6 godzin przed snem.','Ostatnia kawa? Sześć godzin przed snem.'),
(26,'end','A ty o której pijesz?',None),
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
    if ID[i]==25: t+=.4
    ps=l[0]; a=a*(.16/ (np.sqrt(np.mean(a[np.abs(a)>.01]**2))+1e-9)); k=int(t*SR); buf[k:k+len(a)]+=a
    tl.append(dict(id=ID[i],sc=l[0],text=l[1],a=round(t,3),b=round(t+len(a)/SR,3))); t+=len(a)/SR
total=t+1.5; buf=buf[:int(total*SR)]; np.save('voice.npy',buf)
env=[float(np.sqrt(np.mean(buf[int(f/30*SR):int((f+1)/30*SR)]**2))) for f in range(int(total*30))]
json.dump(dict(total=total,lines=tl,env=[round(min(1,e/.24),3) for e in env]),open('tl.json','w'),ensure_ascii=False)
import wave
with wave.open('voice.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(buf,-1,1)*32767).astype('<i2').tobytes())
for l in tl: print(l)
print('total',total)
