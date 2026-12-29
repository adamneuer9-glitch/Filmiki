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
for i in range(2,20): add(A(i)-.32,whoosh(.42),.10 if i not in (3,5,9) else .04)
add(0,whoosh(.45,2200),.13);add(.08,pop(330),.1);add(.18,pop(430),.1)
add(w(0,'szybciej')-.1,pop(520),.14);add(w(0,'jabłko')-.05,pop(400),.12);add(w(1,'złożony')-.05,down(),.09)
add(A(2)-.08,pop(430),.12);add(w(2,'fruktoza')-.1,pop(520),.12);add(w(2,'skrobia')-.15,whoosh(.6,1500),.11)
a,b=w(3,'tną')-.1,L[3]['b']-.55
for k in range(9): add(a+(b-a)*k/8,click(),.13);add(a+(b-a)*k/8+.45,pop(330+25*k),.06)
for k,f in (('biała',300),('cukier',340),('jabłko',470),('kasza',540)): add(w(4,k)-.1,whoosh(.4,1300),.07);add(w(4,k)+.12,pop(f),.14)
for k in ('błonnik','ilość','czym'): add(w(5,k)-.08,pop(480),.13)
for i,ks in ((6,('słodki','biała','pączek')),(7,('kasza','warzywa','jajko','cały')),(14,('warzywa','białko','pieczywo')),(15,('cały','soku','woda','słodkiego')),(16,('pełne','ziarno')),(18,('posiłku',)),(12,('jeden','dwa'))):
    for n,k in enumerate(ks): add(w(i,k)+.05,thump(70),.22);add(w(i,k)+.05,pop(360+50*n),.09)
add(w(8,'cukier')-.2,whoosh(.7,2600),.12);add(w(8,'ostro')-.1,pop(300),.12);add(w(8,'łagodniej')-.1,chime(660),.05)
add(w(9,'zjazd')-.35,down(),.11);add(w(9,'głód'),glug(),.12);add(w(9,'dłużej')-.05,chime(784),.06)
add(w(10,'huśtawka')-.05,pop(300),.12);add(w(10,'łagodne')-.05,chime(660),.06)
add(w(11,'średni')-.1,down(),.06);add(w(11,'zły')-.1,down(),.06);add(w(11,'zły')+.6,chime(784),.06)
r=w(12,'wyższym')-.1
for k in range(12): add(r+k*.075,tick(),.07)
add(r+.9,thump(50),.3)
for t in np.arange(A(13),L[13]['b'],.8): add(t,thump(),.26);add(t+.2,thump(54),.17)
for k in (w(15,'soku')+.15,w(15,'słodkiego')+.2,w(18,'pusty')+.15): add(k,pop(210),.15)
add(w(18,'posiłku')+.2,chime(880),.07)
for k in range(8): add(w(16,'25')-.1+k*.06,tick(),.07)
for t in np.arange(A(17),L[17]['b'],np.pi/10): add(t,thump(90),.11)
for k in range(4): add(A(19)+.2+k*.16,pop(380+70*k),.12)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same');duck=1-.45*np.clip(e/.06,0,1)
m=v+fx*duck;f=int(.35*SR);m[-f:]*=np.linspace(1,0,f);m=np.tanh(m*1.05)/1.02
with wave.open('mix.wav','wb') as q:q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(m,-1,1)*32767).astype('<i2').tobytes())
print('szczyt',np.abs(m).max(),'fx/voice rms',np.sqrt((fx**2).mean())/np.sqrt((v**2).mean()))
