import numpy as np
from scipy.signal import butter,sosfilt
import wave
sr=44100; m=np.fromfile("m.raw",np.float32).reshape(-1,2); n=int(9.5*sr); m=np.pad(m,((0,max(0,n-len(m))),(0,0)))[:n]; t=np.arange(n)/sr; r=np.random.default_rng(1)
lp=lambda x,f,o=2:sosfilt(butter(o,f,"low",fs=sr,output="sos"),x,axis=0); bp=lambda x,a,b:sosfilt(butter(2,[a,b],"band",fs=sr,output="sos"),x,axis=0)
T=3.0; g=t>=T; q=np.clip(t-T,0,None); o=np.where(g[:,None],m*.75,lp(m,320)*.55)
no=r.standard_normal((n,2)); boom=lp(no,900)*2.2*np.exp(-q*2.2)[:,None]+lp(no,140)*7*np.exp(-q*1.3)[:,None]+(np.sin(2*np.pi*(48*q+14*(1-np.exp(-q*6))))*np.exp(-q*2)*.9)[:,None]+bp(no,1500,6000)*.9*np.exp(-q*14)[:,None]
o+=boom*g[:,None]*.42
kr=(r.random(n)<14/sr)*r.uniform(.3,1,n); kr=np.convolve(kr,np.exp(-np.arange(400)/60)*r.standard_normal(400))[:n]; o+=(kr*.10*np.clip(q,0,1))[:,None]+bp(no,200,900)*.05*np.clip(q,0,1)[:,None]
w=np.exp(-((t-2.75)/.2)**2); o+=bp(no,700,3500)*w[:,None]*.35
o*=np.clip((9.5-t)/.35,0,1)[:,None]*np.clip(t/.05,0,1)[:,None]; o=np.tanh(o*1.1)*.9
f=wave.open("d.wav","wb"); f.setnchannels(2); f.setsampwidth(2); f.setframerate(sr); f.writeframes((o*32767).astype("<i2").tobytes()); f.close()
