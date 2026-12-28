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
for i in (3,4,5,8,10,12,14,16,18,22,23,25): add(A(i)-.32,whoosh(.42),.10)
add(0,whoosh(.45,2200),.13);[add(.05+.07*k,pop(300+60*k),.10) for k in range(4)]
add(w(1,'blokuje')+.2,click(),.30)
add(A(3),pop(420),.12);add(w(3,'trimetylo'),chime(784),.06)
for k in range(3): add(w(3,'spływa')-.05+k*.22,glug(),.13)
for t in np.arange(A(4),L[4]['b'],.27): add(t,pop(350+40*rng.random()),.05)
for t in np.arange(A(5),L[5]['b'],.42): add(t,pop(480+90*rng.random()),.05)
for t in np.arange(A(6),w(6,'45')+1,.17): add(t,tick(),.05)
add(w(6,'45')+1.05,chime(784),.07)
def beat(a,b,bpm):
    for t in np.arange(a,b,60/bpm): add(t,thump(),.26);add(t+.17,thump(54),.17)
beat(A(8),w(8,'barierę')-.2,100);beat(A(14),L[14]['b'],100)
h=w(8,'barierę')+.12;add(h-.35,whoosh(.8,1600),.15);add(h+.1,chime(660),.06);add(h+.22,chime(988),.05)
for k in range(2): add(w(11,'pobudza')+.1+k*.32+.42,pop(230),.17)
z=w(12,'zajmuje')-.2
for k in range(2): add(z+k*.28+.3,pop(520),.18);add(z+k*.28+.05,whoosh(.3,1800),.07)
s=w(13,'nie')-.15;add(s+.4,whoosh(.3,2600),.10);add(s+.62,click(),.14);add(w(13,'antagonista')-.05,pop(460),.1)
for i,k in ((5,'dyfunduje'),(8,'lipofilna'),(11,'wywołuje'),(14,'czujność'),(16,'15'),(17,'wątrobie'),(17,'cyp')): add(w(i,k)-.05,pop(460),.09)
for t in np.arange(w(17,'wątrobie')+.1,w(17,'średnio')-.2,.2): add(t,pop(260),.045)
add(w(17,'średnio')-.1,chime(587),.07)
for i,k,f in ((18,'16',660),(19,'21',587),(20,'2',440)): add(w(i,k)-.05,chime(f),.07)
for k in range(2): add(w(22,'wraca')-.1+k*.32+.42,pop(210),.17)
add(w(22,'stąd'),down(),.10)
for k in range(4): add(w(23,'400')-.1+k*.3+.2,pop(380+70*k),.13)
add(w(24,'200')-.1,whoosh(.4,1500),.09)
for t in np.arange(w(25,'6')-.5,w(25,'6')+1.1,.15): add(t,tick(),.05)
add(A(26)+.05,pop(420),.12);add(w(26,'pijesz'),pop(560),.12)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same');duck=1-.45*np.clip(e/.06,0,1)
m=v+fx*duck;f=int(.35*SR);m[-f:]*=np.linspace(1,0,f);m=np.tanh(m*1.05)/1.02
with wave.open('mix.wav','wb') as q:q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(m,-1,1)*32767).astype('<i2').tobytes())
print('szczyt',np.abs(m).max(),'fx/voice rms',np.sqrt((fx**2).mean())/np.sqrt((v**2).mean()))
