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
for i in (2,4,6,7,8,10,11,12,13,15,16,17): add(A(i)-.32,whoosh(.42),.10)
add(0,whoosh(.45,2200),.13);[add(.05+.07*k,pop(300+60*k),.10) for k in range(4)]
add(w(0,'te')-.1,chime(784),.06);add(w(1,'reaguje'),pop(420),.12);add(w(1,'reaguje')+.1,pop(300),.10)
add(w(2,'glukoza')-.05,pop(430),.12);add(w(2,'fruktoz')-.05,pop(520),.12)
c=w(3,'rozcina')+.18;add(w(3,'enzym')-.3,whoosh(.4,1500),.10);add(c,click(),.30);add(c+.05,pop(260),.14)
for t in np.arange(A(4),L[5]['b'],.3): add(t,pop(360+90*rng.random()),.05)
add(w(5,'nadmiar')-.1,pop(330),.12)
for t in np.arange(A(6),L[6]['b'],60/90): add(t,thump(),.24);add(t+.17,thump(54),.15)
add(w(6,'uwalnia')-.1,chime(660),.06)
add(w(7,'klucz')-.5,whoosh(.45,1800),.09);add(w(7,'klucz')+.05,click(),.30);add(w(7,'otwiera')+.05,whoosh(.5,900),.12);add(w(7,'otwiera')+.5,pop(240),.17)
for t in np.arange(w(7,'otwiera')+.7,L[7]['b'],.2): add(t,pop(420+80*rng.random()),.05)
add(w(8,'szybko')-.1,whoosh(.7,2600),.13);add(w(9,'poniżej')-.3,down(),.10);add(w(9,'zjazd')-.05,pop(200),.17);add(w(9,'apetyt')-.05,glug(),.12)
add(w(10,'wodą')-.05,glug(),.11);add(w(10,'błonnik')-.15,whoosh(.4,1400),.09)
add(w(11,'nie')-.05,chime(784),.07)
for k in range(3): add(A(12)+.15+k*.2,glug(),.13)
add(w(12,'wolny')-.05,pop(300),.16)
z=w(13,'włączają')+.2;add(z-.4,whoosh(.35,1800),.09);add(z,pop(520),.17);add(z+.05,chime(880),.07);add(z+.17,chime(1175),.05)
add(w(14,'glukozy')-.1,pop(400),.10);add(w(14,'insuliny')-.1,pop(480),.10)
add(A(15)+.17,thump(),.3);add(w(15,'odchudzanie')+.1,whoosh(.3,2600),.10)
for k in range(12): add(w(16,'50')-.35+k*.055,tick(),.07)
add(w(16,'najlepiej')+.05,whoosh(.4,1500),.09);add(w(16,'najlepiej')+.25,chime(784),.07)
add(w(17,'cukier')-.1,pop(420),.12);add(w(17,'słodzik')-.1,pop(560),.12)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same');duck=1-.45*np.clip(e/.06,0,1)
m=v+fx*duck;f=int(.35*SR);m[-f:]*=np.linspace(1,0,f);m=np.tanh(m*1.05)/1.02
with wave.open('mix.wav','wb') as q:q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(m,-1,1)*32767).astype('<i2').tobytes())
print('szczyt',np.abs(m).max(),'fx/voice rms',np.sqrt((fx**2).mean())/np.sqrt((v**2).mean()))
