# miękkie efekty z syntezy + lektor -> mix.wav
import json,numpy as np,wave
SR=48000;tl=json.load(open('tl.json'));v=np.load('voice.npy');n=len(v);fx=np.zeros(n);L={l['id']:l for l in tl['lines']};rng=np.random.default_rng(1)
def add(t,a,g=1.):
    k=int(t*SR); 
    if k<0: a=a[-k:];k=0
    m=min(len(a),n-k); 
    if m>0: fx[k:k+m]+=a[:m]*g
def lp(x,fc): # łagodny dolnoprzepustowy w dziedzinie FFT
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(f/fc)**4),len(x))
T=lambda d:np.arange(int(d*SR))/SR
def whoosh(d=.5,fc=1100): t=T(d);e=np.sin(np.pi*t/d)**2;x=rng.normal(size=len(t));y=lp(x,fc)-lp(x,180);return y/np.abs(y).max()*e
def pop(f=420): t=T(.13);return np.sin(2*np.pi*(f*t+f*1.6*t*t*2))*np.exp(-t*38)*np.minimum(1,t/.004)
def thump(f=62): t=T(.28);return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*30))/30*3))*np.exp(-t*17)*np.minimum(1,t/.006)
def tick(): t=T(.04);return np.sin(2*np.pi*1500*t)*np.exp(-t*140)*np.minimum(1,t/.001)
def click(): t=T(.09);return .8*np.sin(2*np.pi*190*t)*np.exp(-t*50)+.35*np.sin(2*np.pi*900*t)*np.exp(-t*110)
def chime(f): t=T(.8);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t*6)*np.minimum(1,t/.008)
def down(): t=T(.9);f=330*np.exp(-t*1.3);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/.9)**1.2
def glug(): t=T(.16);f=210+260*(t/.16)**2;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/.16)**2
def w(i,s): return next(q['a'] for q in L[i]['words'] if q['w'].lower().strip('„”').startswith(s))
A=lambda i:L[i]['a']
for i in range(2,21): add(A(i)-.32,whoosh(.42),.10 if i not in (5,7,10,11) else .03)
add(0,whoosh(.45,2200),.13);add(w(0,'nie')-.05,pop(300),.13)
add(A(2)+.2,glug(),.13);add(w(2,'rozpuszcza'),glug(),.1);add(w(2,'krwi')-.4,whoosh(.6,1500),.09)
for n,k in enumerate(('głowy','zęba','kolana')): add(w(3,k)-.05,pop(420+70*n),.13)
for k in range(8): add(w(4,'produkują')-.1+k*.25,pop(300+(k%3)*40),.07)
for k in range(5): add(w(5,'nerwy')-.1+k*.16,tick(),.1)
add(w(5,'dotyk'),pop(230),.16)
for k in (.05,.27): add(w(6,'zatyka')+k,thump(80),.25);add(w(6,'zatyka')+k,click(),.12)
add(w(6,'uspokaja')-.1,chime(660),.06);add(w(7,'ulgę'),chime(784),.05)
add(w(8,'przestawiają')-.1,whoosh(.7,2600),.11);add(w(8,'obniżyć')-.4,down(),.1)
add(w(9,'pierwszą')-.05,chime(660),.06);add(w(10,'najwięcej')-.2,pop(520),.13);add(w(11,'połowa')-.3,down(),.07);add(w(11,'trwa'),chime(784),.05)
for i,ks in ((12,('za','dwa','alkohol')),(14,('najmniejsza','skuteczna','jak')),(17,('aspiryną','naproksenem'))):
    for n,k in enumerate(ks): add(w(i,k)+.03,thump(70),.22);add(w(i,k)+.03,pop(360+50*n),.09)
add(w(13,'rośnie')-.1,thump(50),.3);add(w(13,'wrzodów')-.05,pop(230),.13);add(w(13,'nerkami')-.05,pop(210),.13)
for k in range(6): add(w(15,'najwyżej')-.1+k*.1,pop(380+30*k),.09)
add(w(15,'1200')-.1,thump(60),.26)
r=w(16,'odstęp')+.1
for k in range(7): add(r+(w(16,'6')+.1-r)*k/6,tick(),.09)
add(w(16,'6')+.1,chime(880),.06)
for k in ('aspiryną','naproksenem'): add(w(17,k)+.2,pop(200),.15)
for k in range(3): add(w(18,'dłużej')-.05+k*.2,thump(80),.18)
add(w(18,'idź')-.05,chime(784),.06)
for n,k in enumerate(('wrzody','nerki','astmę','ciąży')): add(w(19,k)-.08,pop(330+40*n),.12)
add(w(19,'najpierw')-.05,chime(660),.06)
for k in range(4): add(A(20)+.2+k*.16,pop(380+70*k),.12)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same');duck=1-.45*np.clip(e/.06,0,1)
m=v+fx*duck;f=int(.35*SR);m[-f:]*=np.linspace(1,0,f);m=np.tanh(m*1.05)/1.02
with wave.open('mix.wav','wb') as q:q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(m,-1,1)*32767).astype('<i2').tobytes())
print('szczyt',np.abs(m).max(),'fx/voice rms',np.sqrt((fx**2).mean())/np.sqrt((v**2).mean()))
