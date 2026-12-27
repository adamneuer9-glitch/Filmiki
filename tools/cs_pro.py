"""Rolki CS2 z akcjami pro graczy: fragi na bicie, płynne zmiany tempa, dźwięk broni z gry.
Klipy: CounterStrike-25K (Anirudhh Ramesh, CC BY-NC 4.0), poza repo. Użycie: cs_pro.py <katalog klipów> <katalog public/cs> <nazwa...>"""
import os,sys,json,subprocess as sp,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor
P,PUB=sys.argv[1:3]; SR=44100; AP=os.environ.get('AUDIO') or PUB; FPS=60; W,H=1920,1080
b8,th,ma,fu='45e066e4b3','8c85c23da6','7b9376993b','7ae218d35d'
# (mecz, runda, start w bitach, koniec w bitach, [(nr fraga, bit)]); bit 0 = drop
E={
'donk':dict(m='m_donk.mp3',bpm=140,ph=0,seg=[(b8,22,-5,5,[(0,0),(1,2),(2,4)]),(b8,11,5,7,[(0,6)]),(b8,11,7,9,[(1,8)]),(b8,11,9,11,[(2,10)]),(b8,11,11,15,[(3,12),(4,14)]),
  (th,3,15,23,[(0,16),(1,18),(2,20),(3,22)]),(th,3,23,25,[(4,24)]),(b8,17,25,29,[(0,26),(1,28)]),(b8,16,29,33,[(0,30),(2,31)])]),
'm0nesy':dict(m='m_m0.mp3',bpm=129.9,ph=.46,seg=[(ma,4,-5,1,[(0,0)]),(ma,6,1,3,[(0,2)]),(ma,6,3,5,[(1,4)]),(ma,8,5,7,[(0,6)]),(ma,8,7,9,[(1,8)]),(ma,10,9,11,[(0,10)]),(ma,10,11,13,[(1,12)]),(ma,1,13,15,[(1,14)]),
  (ma,13,15,17,[(0,16)]),(ma,15,17,19,[(0,18)]),(ma,15,19,21,[(1,20)]),(ma,17,21,23,[(0,22)]),(ma,17,23,25,[(1,24)]),(ma,9,25,27,[(0,26)]),(ma,9,27,31,[(1,29)]),(ma,9,31,34,[(2,32)])]),
'zywoo':dict(m='m_zy.mp3',bpm=129.9,ph=.24,seg=[(fu,7,-5,3,[(0,0),(1,2)]),(fu,7,3,5,[(2,4)]),(fu,7,5,7,[(3,6)]),(fu,3,7,9,[(0,8)]),(fu,3,9,11,[(1,10)]),(fu,9,11,13,[(0,12)]),(fu,9,13,15,[(1,14)]),(fu,6,15,17,[(1,16)]),
  (fu,16,17,19,[(0,18)]),(fu,16,19,21,[(1,20)]),(fu,23,21,23,[(0,22)]),(fu,23,23,25,[(2,24)]),(fu,18,25,33,[(0,26),(1,28),(3,30)])])}
C={(c['m'],c['r']):c for c in json.load(open(f'{P}/clips.json'))}
def aud(p):
    return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def onset(x,k):
    a=np.abs(x[int((k-.07)*SR):int((k+.08)*SR)]).max(1); cs=np.concatenate([[0],np.cumsum(a)]); m=int(.004*SR); q=int(.012*SR); i=np.arange(q,len(a)-m)
    d=(cs[i+m]-cs[i])/m-(cs[i]-cs[i-q])/q; return k-.07+i[np.argmax(d)]/SR
def grade(im):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.minimum(255,h[...,1]*1.42); im=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)/255
    im=im+.16*(im-.5)*(1-np.abs(2*im-1))*2; return (np.clip(im*1.03,0,1)*255).astype(np.uint8)
def seg(a):
    n,i,m,r,f0,f1,ks=a   # ks: [(czas źródła, klatka wyjścia)]
    v=cv2.VideoCapture(f'{P}/clip/{m}_{r}.mp4'); N=int(v.get(7)); out=np.arange(f0,f1); src=np.zeros(len(out))
    for j,f in enumerate(out):
        if f<ks[0][1]: src[j]=ks[0][0]-(ks[0][1]-f)/FPS*1.0
        elif f>=ks[-1][1]:
            u=(f-ks[-1][1])/FPS; src[j]=ks[-1][0]+min(u,.1)+max(0,u-.1)*.75
        else:
            q=max(z for z in range(len(ks)) if ks[z][1]<=f); (s0,g0),(s1,g1)=ks[q],ks[q+1]; u=(f-g0)/(g1-g0); sp_=(s1-s0)/((g1-g0)/FPS)
            e=u if sp_<1.3 else .35*u+.65*u*u*(3-2*u); src[j]=s0+(s1-s0)*e
    p=np.clip(src*32,0,N-2.01); a0=int(p.min()); v.set(1,a0); buf={}
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); fl={}
    def fr(k):
        while k not in buf:
            z=a0+len(buf); ok,im=v.read()
            if not ok: im=buf[z-1]
            buf[z]=im
        return buf[k]
    Y,X=np.mgrid[0:720,0:1280].astype(np.float32)
    def at(q):
        k=int(q); t=float(q-k); A,B=fr(k),fr(k+1)
        if t<.06: return A
        if t>.94: return B
        if k not in fl:
            ga,gb=[cv2.cvtColor(cv2.resize(z,(640,360)),cv2.COLOR_BGR2GRAY) for z in(A,B)]
            fl.clear(); fl[k]=None if np.abs(ga.astype(int)-gb).mean()>38 else tuple(cv2.resize(dis.calc(*z,None),(1280,720))*2 for z in((ga,gb),(gb,ga)))
        if fl[k] is None: return A if t<.5 else B
        F,G=fl[k]; wa=cv2.remap(A,X-t*F[...,0],Y-t*F[...,1],1,borderMode=1); wb=cv2.remap(B,X-(1-t)*G[...,0],Y-(1-t)*G[...,1],1,borderMode=1)
        return cv2.addWeighted(wa,1-t,wb,t,0)
    o=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','60','-i','-','-vf','scale=1920:1080:flags=lanczos,unsharp=5:5:.7','-c:v','libx264','-preset','veryfast','-crf','14','-g','15','-pix_fmt','yuv420p',f'{P}/seg/{n}_{i:02d}.mp4'],stdin=sp.PIPE)
    for j,q in enumerate(p):
        st=(p[j+1]-q) if j+1<len(p) else 0
        if st>1.1:
            z=[at(min(N-2.01,q+st*w)).astype(np.float32) for w in(0,.3,.6)]; im=(sum(z)/3).astype(np.uint8)
        else: im=at(q)
        o.stdin.write(grade(im).tobytes())
    o.stdin.close(); return o.wait()
def fit(x,B,ph,off,T):
    m=x.mean(1); h=int(.002*SR); F=np.fft.rfft(m); fq=np.fft.rfftfreq(len(m),1/SR); F[(fq>160)]=0; m=np.fft.irfft(F,len(m))
    e=np.array([np.sqrt((m[i:i+3*h]**2).mean()) for i in range(0,len(m)-3*h,h)]); o=np.maximum(0,e[8:]-e[:-8]); P_=[];Q=[];Wt=[]
    for b in range(int((off+5*B-ph)/B),int((off+T-ph)/B)-1):
        c=ph+b*B; i=int(c/.002)-4; w=o[max(0,i-35):i+36]; j=int(np.argmax(w)); P_.append(c); Q.append(c+(j-35)*.002); Wt.append(w[j])
    P_,Q,Wt=map(np.array,(P_,Q,Wt)); ok=Wt>.35*np.percentile(Wt,80)
    for _ in range(6):
        a,b=np.polyfit(P_[ok],Q[ok],1,w=Wt[ok]); r=np.abs(Q-a*P_-b); ok=(Wt>.35*np.percentile(Wt,80))&(r<max(.008,1.5*np.median(r[ok])))
    print('  muzyka: tempo x%.5f, przesunięcie %.1f ms, bity %d/%d, reszta %.1f ms'%(a,b*1000,ok.sum(),len(ok),1000*np.median(r[ok]))); return a,b
def main(n):
    e=E[n]; B=60/e['bpm']; x=aud(f"{P}/{e['m']}"); lo=x.mean(1); F=np.fft.rfft(lo); F[np.fft.rfftfreq(len(lo),1/SR)>140]=0; env=np.abs(np.fft.irfft(F,len(lo))); w=int(.02*SR); env=np.convolve(env,np.ones(w)/w,'same')
    hold=np.array([env[i:i+int(.9*SR)].mean() for i in range(int(4*SR),int(9*SR),int(.01*SR))]); d0=4+np.argmax(hold>.62*np.percentile(env[int(9*SR):int(18*SR)],70))*.01
    drop=e['ph']+round((d0-e['ph'])/B)*B; off=drop-5*B; end=max(s[3] for s in e['seg'])+5; T=end*B+.5; NF=round(T*FPS)
    fo=lambda b:round((b+5)*B*FPS); jobs=[]; hits=[]; N=int(T*SR); g=np.zeros((N+SR,2)); duck=np.ones(N+SR); cache={}
    for i,(m,r,a,b,ks) in enumerate(e['seg']):
        if (m,r) not in cache: cache[m,r]=aud(f'{P}/clip/{m}_{r}.flac')
        z=cache[m,r]; K=[]
        for q,bt in ks:
            k=C[m,r]['kill'][q][0]; s=onset(z,k); K.append((s,fo(bt))); hits.append(dict(f=fo(bt),seg=i))
            c=z[int((s-.002)*SR):int((s+.75)*SR)].copy(); c/=np.abs(c[:int(.12*SR)]).max()+1e-6; c=np.clip(c,-1,1); u=np.arange(len(c))/SR; c*=np.exp(-np.maximum(0,u-.14)/.17)[:,None]
            y=int(fo(bt)/FPS*SR); g[y:y+len(c)]+=c; g[y:y+len(c)]+=.3*(np.sin(2*np.pi*(46*u+2.6*(1-np.exp(-u*18))))*np.exp(-u/.12))[:,None]; duck[y:y+len(c)]=np.minimum(duck[y:y+len(c)],1-.45*np.exp(-u/.09))
        jobs.append((n,i,m,r,fo(a),fo(b) if i+1<len(e['seg']) else NF,K))
    if not os.environ.get('AUDIO'):
     with ProcessPoolExecutor(4) as ex: print(n,'segmenty',list(ex.map(seg,jobs)))
     open(f'{P}/seg/{n}.txt','w').write(''.join(f"file '{n}_{i:02d}.mp4'\n" for i in range(len(jobs))))
     sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{P}/seg/{n}.txt','-c','copy',f'{PUB}/{n}.mp4'],check=True)
    a_,b_=fit(x,B,e['ph'],off,T); tt=(a_*(off+np.arange(N)/SR)+b_)*SR; y=np.stack([np.interp(tt,np.arange(len(x)),x[:,c],0,0) for c in(0,1)],1); y=np.pad(y,((0,N-len(y)),(0,0))); y=y/np.abs(y).max(); t=np.arange(N)/SR
    y=np.tanh(1.2*(y*duck[:N,None]*.75+g[:N]*.6)); f=int(.45*SR); y[-f:]*=np.linspace(1,0,f)[:,None]; y*=.84/np.abs(y).max()
    sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','256k',f'{AP}/{n}.mp3'],input=y.astype(np.float32).tobytes(),check=True)
    json.dump(dict(id=n,len=NF,drop=fo(0),beat=B*FPS,cuts=[j[4] for j in jobs],hits=[h['f'] for h in hits]),open(f'{AP}/{n}.json','w'))
    print(n,'drop utworu',round(drop,2),'długość',round(T,1),'klatek',NF,'fragów',len(hits))
if __name__=='__main__':
    for n in sys.argv[3:]: main(n)
