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
import re
N=len(L)
for i in range(1,N): add(A(i)-.32,whoosh(.42),.09)
add(0,whoosh(.45,2200),.13)
seen=set();k=0
src=open('scenes.js').read();ev=re.findall(r"w\((\d+),'([^']+)'\)",src)
for ln in src.split('\n'):
    m=re.search(r"\b(HOOK|SH|BD|BRN|CV2|QS|END)\((\d*)",ln)
    if m:
        for u in re.findall(r"\['([^']+)'",ln)+re.findall(r"END\(\d+,'[^']*','([^']+)'",ln):
            for i in ([0,1] if m[1]=='HOOK' else [int(m[2]),int(m[2])+1] if m[1]=='BRN' else [int(m[2])]):
                try: w(i,u);ev.append((i,u));break
                except Exception: pass
for i,z in ev:
    if (i,z) in seen: continue
    seen.add((i,z));c=w(int(i),z)-.04
    if any(abs(c-o)<.3 for o in seen if isinstance(o,float)): continue
    seen.add(c);add(c,(pop(330+(k*47)%260) if k%4 else click()),.11);
    if k%5==2: add(c,thump(70),.18)
    k+=1
for j in range(4): add(A(N-1)+.2+j*.16,pop(380+70*j),.12)
print('efekty',k)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same');duck=1-.45*np.clip(e/.06,0,1)
m=v+fx*duck;f=int(.35*SR);m[-f:]*=np.linspace(1,0,f);m=np.tanh(m*1.05)/1.02
with wave.open('mix.wav','wb') as q:q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(m,-1,1)*32767).astype('<i2').tobytes())
print('szczyt',np.abs(m).max(),'fx/voice rms',np.sqrt((fx**2).mean())/np.sqrt((v**2).mean()))
