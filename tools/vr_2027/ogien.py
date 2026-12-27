# prosta symulacja ognia 2D: adwekcja, cisnienie (FFT), wypor, wirowosc
import numpy as np,cv2,time
W,H=405,720; N=270; rng=np.random.default_rng(4)
kx=np.fft.rfftfreq(W)*2*np.pi; ky=np.fft.fftfreq(H)*2*np.pi; K2=(kx[None]**2+ky[:,None]**2); K2[0,0]=1
X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
u=np.zeros((H,W),np.float32); v=u.copy(); T=u.copy(); D=u.copy(); GY=462   # ziemia pod literami
lit=cv2.imread("bg2027.png"); lit=cv2.resize(lit,(W,H),interpolation=cv2.INTER_AREA); M=(lit[...,2].astype(float)>105).astype(np.float32); M[GY+8:]=0; M=cv2.GaussianBlur(M,(0,0),1.5)
edge=np.clip(M-np.roll(M,5,0),0,1)
adv=lambda a,s:cv2.remap(a,X-u*s,Y-v*s,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
out=np.zeros((N,H,W,2),np.uint8); t0=time.time()
cen=[(W*f,GY-r) for f,r in((.5,60),(.25,40),(.76,45),(.4,95),(.62,90))]
for f in range(N):
    div=np.zeros_like(u)
    if f<9:
        for i,(cx,cy) in enumerate(cen):
            if f>=i%3:
                n=cv2.resize(rng.random((24,14)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); g=np.exp(-((X-cx)**2+(Y-cy)**2)/(2*(20+3*f)**2)); g=g*(.35+n); T=np.maximum(T,g*1.7); D=np.maximum(D,g*1.2); div+=g*(1.15-.1*f)
    n=cv2.resize(rng.random((60,34)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    if f>6: T=np.maximum(T,edge*(n>.45)*1.05*min(1,(f-6)/40)+M*n*.32); D+=edge*n*.05
    v-=T*.42-.02*D; w=(np.roll(v,-1,1)-np.roll(v,1,1)-np.roll(u,-1,0)+np.roll(u,1,0))*.5; a=np.abs(w); gx=(np.roll(a,-1,1)-np.roll(a,1,1)); gy=(np.roll(a,-1,0)-np.roll(a,1,0)); l=np.hypot(gx,gy)+1e-4; u+=.32*gy/l*w; v-=.32*gx/l*w
    r=(cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),4)*4); u+=r*T*.35
    d=(np.roll(u,-1,1)-np.roll(u,1,1)+np.roll(v,-1,0)-np.roll(v,1,0))*.5-div; P=np.fft.irfft2(-np.fft.rfft2(d)/K2,s=(H,W)).astype(np.float32); u-=(np.roll(P,-1,1)-np.roll(P,1,1))*.5; v-=(np.roll(P,-1,0)-np.roll(P,1,0))*.5
    v[GY:]=np.minimum(v[GY:],0)*.3; u*=.992; v*=.988; s=1.0; u,v,T,D=adv(u,s),adv(v,s),adv(T,s),adv(D,s); T=np.clip(T*(.982 if f<60 else .968)-.004,0,2); D*=.988
    out[f,...,0]=np.clip(T*140,0,255); out[f,...,1]=np.clip(D*180,0,255)
np.save("ogien.npy",out); print("symulacja",round(time.time()-t0,1))
def kol(T,D):
    t=T[...,None]/140.; c=np.clip(np.concatenate([t*2.6,(t-.22)*1.75,(t-.62)*1.6],-1),0,1.6); return c
fr=[]
for f in(2,6,12,24,45,80,150,240): fr.append((np.clip(kol(out[f,...,0].astype(float),0)+out[f,...,1:2]/255*.10,0,1)*255).astype(np.uint8)[...,::-1])
cv2.imwrite("og.png",np.hstack(fr)[:560])
