import json,os,subprocess,sys,time,urllib.request,concurrent.futures as cf,hashlib
import numpy as np
VOICE=os.environ.get('VOICE','pl-PL-Grant:MAI-Voice-2.1')
# (scena, tekst do napisów, tekst dla lektora lub None)
L=[
('hook','Kawa wcale nie daje ci energii.',None),
('hook','Ona tylko wyłącza zmęczenie.',None),
('hook','Jestem Kofeinek i pokażę ci to od środka.',None),
('drink','Bierzesz łyk. Kofeina spływa przełykiem do żołądka.',None),
('gut','Stąd leci dalej, do jelita cienkiego.',None),
('gut','To głównie tutaj przenika przez ściankę prosto do krwi.',None),
('gut','Po około 45 minutach prawie cała jest już wchłonięta.','Po około czterdziestu pięciu minutach prawie cała jest już wchłonięta.'),
('blood','Teraz serce rozwozi ją po całym ciele.',None),
('blood','A kofeina jest sprytna: przechodzi nawet przez barierę, która chroni mózg.',None),
('syn','I tu zaczyna się magia.',None),
('syn','Przez cały dzień w mózgu zbiera się adenozyna.',None),
('syn','Siada na receptorach i mówi: zwolnij, idź spać.',None),
('syn2','Kofeina ma podobny kształt, więc zajmuje jej miejsce.',None),
('syn2','Ale receptora nie włącza. Sygnał „śpij” nie przechodzi.','Ale receptora nie włącza. Sygnał: śpij, nie przechodzi.'),
('body','Dlatego czujesz się przytomny.',None),
('body','Przy okazji może wzrosnąć ciśnienie, a nerki robią więcej moczu.',None),
('time','Ile to działa? Najwięcej kofeiny we krwi masz zwykle od 15 minut do 2 godzin po wypiciu.','Ile to działa? Najwięcej kofeiny we krwi masz zwykle od piętnastu minut do dwóch godzin po wypiciu.'),
('time','Potem rozkłada ją wątroba. Średnio po 5 godzinach zostaje połowa.','Potem rozkłada ją wątroba. Średnio po pięciu godzinach zostaje połowa.'),
('half','Czyli kawa o 16:00?','Czyli kawa o szesnastej?'),
('half','O 21:00 masz w sobie jeszcze połowę,','O dwudziestej pierwszej masz w sobie jeszcze połowę,'),
('half','a o 2:00 w nocy nadal jedną czwartą.','a o drugiej w nocy nadal jedną czwartą.'),
('crash','A adenozyna cały czas czekała.',None),
('crash','Gdy kofeina puszcza, siada z powrotem i przychodzi zjazd.',None),
('dose','Zdrowy dorosły może bezpiecznie wypić do 400 miligramów dziennie. To około 4 kaw.','Zdrowy dorosły może bezpiecznie wypić do czterystu miligramów dziennie. To około czterech kaw.'),
('dose','W ciąży tylko połowę tego.',None),
('end','Ostatnią wypij minimum 6 godzin przed snem.','Ostatnią wypij minimum sześć godzin przed snem.'),
('end','A ty o której pijesz ostatnią kawę?',None),
]
def tts(i):
    s=L[i][2] or L[i][1]; p=f"tts/{i:02d}_{hashlib.md5((VOICE+s).encode()).hexdigest()[:8]}.mp3"
    if not os.path.exists(p):
        x=f"<speak version='1.0' xml:lang='pl-PL'><voice name='{VOICE}'>{s}</voice></speak>".encode()
        for k in range(5):
            try:
                r=urllib.request.Request('https://eastus.tts.speech.microsoft.com/cognitiveservices/v1',data=x,method='POST',headers={'Ocp-Apim-Subscription-Key':'proxy-injected','Content-Type':'application/ssml+xml','X-Microsoft-OutputFormat':'audio-24khz-96kbitrate-mono-mp3','User-Agent':'tts'})
                d=urllib.request.urlopen(r,timeout=60).read(); assert len(d)>2000; open(p,'wb').write(d);break
            except Exception as e: print(i,k,e); time.sleep(4*(k+1))
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-af','atempo=1.1','-ar','48000','-ac','1','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).copy()
SR=48000
def trim(a):
    e=np.abs(a); w=480; r=np.array([e[k:k+w].max() for k in range(0,len(a),w)]); ok=np.where(r>.012)[0]
    return a[max(0,ok[0]*w-1000):min(len(a),(ok[-1]+1)*w+2400)]
with cf.ThreadPoolExecutor(3) as ex: A=[trim(a) for a in ex.map(tts,range(len(L)))]
t=.12; out=[];tl=[];ps=None
buf=np.zeros(SR*200,np.float32)
for i,(l,a) in enumerate(zip(L,A)):
    if ps and l[0]!=ps: t+=.22
    elif ps: t+=.1
    ps=l[0]; a=a*(.16/ (np.sqrt(np.mean(a[np.abs(a)>.01]**2))+1e-9)); k=int(t*SR); buf[k:k+len(a)]+=a
    tl.append(dict(sc=l[0],text=l[1],a=round(t,3),b=round(t+len(a)/SR,3))); t+=len(a)/SR
total=t+.9; buf=buf[:int(total*SR)]; np.save('voice.npy',buf)
env=[float(np.sqrt(np.mean(buf[int(f/30*SR):int((f+1)/30*SR)]**2))) for f in range(int(total*30))]
json.dump(dict(total=total,lines=tl,env=[round(min(1,e/.24),3) for e in env]),open('tl.json','w'),ensure_ascii=False)
import wave
with wave.open('voice.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(buf,-1,1)*32767).astype('<i2').tobytes())
for l in tl: print(l)
print('total',total)
