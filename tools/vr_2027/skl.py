import numpy as np,cv2,sys,math,glob
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); k,n=int(sys.argv[1]),int(sys.argv[2]); W,H,N,B=1080,1920,285,90; GY=1232
F=np.load("ogien.npy",mmap_mode="r"); b6,b7=[cv2.resize(cv2.imread(f"bg{y}.png"),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255 for y in(2026,2027)]
b7*=np.array([.75,.72,.8],np.float32)
def spr(m,f):
    a=cv2.imread(f"kl/{m}_n{f:02d}.png",-1).astype(np.float32)/255; c=cv2.imread(f"kl/{m}_k{f:02d}.png",-1).astype(np.float32)/255
    al=c[...,3:]; o=np.concatenate([c[...,:3]*al+a[...,:3]*a[...,3:]*(1-al),al+a[...,3:]*(1-al)],-1); return o
SP={(m,f):spr(m,f) for m in("przed","po") for f in range(0,24,2)}
def font(s,w):
    f=ImageFont.truetype("/home/user/filmiki/tools/fonts/TikTokSans.ttf",s)
    try:
        ax=f.get_variation_axes(); f.set_variation_by_axes([w if "eight" in str(a["name"]) else a["default"] for a in ax])
    except Exception: pass
    return f
def napis(lines,y,s=76,w=800):
    im=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(im); f=font(s,w)
    for i,l in enumerate(lines): d.text((485,y+i*s*1.2),l,font=f,anchor="mm",fill="white",stroke_width=7,stroke_fill=(0,0,0,255))
    return np.array(im)[...,[2,1,0,3]].astype(np.float32)/255
T1=napis(["ja wychodzę z 2026"],400); T2=napis(["konto puste,","ale kurtka jest"],385); T3=napis(["vintageroom.pl"],585,46,700)
rng=np.random.default_rng(2); E=np.stack([rng.uniform(0,W,170),rng.uniform(0,1,170),rng.uniform(.5,1.6,170),rng.uniform(1.5,5,170),rng.uniform(0,6.3,170)],1)
def ogien(i):
    i=min(i,F.shape[0]-1); f=cv2.resize(F[i],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); t=f[...,0]/140
    c=np.stack([(t-.7)*1.3,(t-.26)*1.35,t*2.3],-1); return np.clip(c,0,1.3),np.clip(f[...,1]/255,0,1)
for i in range(k,N,n):
    g=i-B; mx=np.clip((g-3)/14,0,1); fl=.86+.09*math.sin(i*.9)+.05*math.sin(i*2.3+1) if g>0 else 1
    im=b6*(1-mx)+b7*fl*mx
    if g>=0:
        c,d=ogien(int(g*1.25)); im=im*(1-.45*d[...,None])+.05*d[...,None]
        im=1-(1-np.clip(im,0,1))*(1-np.clip(c,0,1)*.96)
        r=np.zeros_like(c); h=H-GY; r[GY:]=c[GY-h:GY][::-1]; r=cv2.resize(cv2.GaussianBlur(cv2.resize(r,(270,480)),(0,0),9),(W,H)); im=im+r*.38
    p=i/N; D=10.5-6.3*p; hh=2027*1.9/D; fy=1066+2027*1.15/D; ph=int((i/30*20.5)%24)//2*2; s=hh/530
    m=np.clip(g/6,0,1); sp=SP["przed",ph]*(1-m)+SP["po",ph]*m
    M=np.float32([[s,0,540-283*s],[0,s,fy-800*s]]); q=cv2.warpAffine(sp,M,(W,H),flags=cv2.INTER_CUBIC)
    # cien do widza
    Ms=np.float32([[s,0,540-283*s],[0,-s*.8,fy+800*s*.8-12]]); cz=cv2.warpAffine(sp[...,3],Ms,(W,H)); cz=cv2.resize(cv2.GaussianBlur(cv2.resize(cz,(270,480)),(0,0),4),(W,H)); cz[:int(fy-25)]=0
    im=im*(1-(.35+.3*m)*np.clip(cz,0,1)[...,None])
    a=np.clip(q[...,3:],0,1); im=im*(1-a)+np.clip(q[...,:3],0,1)*(1-.12*m)
    # zapalniczka: iskra z rekawa leci lukiem za plecy
    if 57<=i<B:
        u=(i-57)/(B-57); D2=10.5-6.3*57/N; x0=540+175*2027/2027*(6.2/D2); y0=fy-hh*.42; x=x0+(560-x0)*u+130*math.sin(u*3.14); y=y0+(1195-y0)*u-430*math.sin(u*3.14); R=16*(1-.55*u)
        z=np.zeros((H,W),np.float32); cv2.circle(z,(int(x),int(y)),int(R),1,-1,cv2.LINE_AA); gl=cv2.GaussianBlur(z,(0,0),R*1.6)*3; 
        if u>.75: gl*=1-a[...,0]; z*=1-a[...,0]
        im=im+gl[...,None]*np.array([.1,.45,1.])+z[...,None]*np.array([.5,.85,1.])
    if g>4:
        z=np.zeros((H,W),np.float32)
        for x,y0,v,r,fz in E:
            yy=1350-((y0*1500+g*v*7)%1500); aa=min(1,g/20)*(.4+.6*abs(math.sin(i*.2+fz))); cv2.circle(z,(int(x+45*math.sin(g*.05+fz)),int(yy)),int(r),aa,-1,cv2.LINE_AA)
        im=im+(z+cv2.GaussianBlur(z,(0,0),7)*1.6)[...,None]*np.array([.08,.45,1.])
    if 0<=g<12: im=im+np.array([.55,.8,1.])*(1-g/12)**2*.95
    sm=cv2.resize(np.clip(im-.72,0,1).astype(np.float32),(270,480)); im=im+cv2.resize(cv2.GaussianBlur(sm,(0,0),10),(W,H))*.55
    if 0<=g<34:
        A=26*math.exp(-g/10); T=np.float32([[1.03,0,-16+A*math.sin(g*2.1)],[0,1.03,-28+A*math.cos(g*2.7)]]); im=cv2.warpAffine(np.clip(im,0,1).astype(np.float32),T,(W,H),borderMode=cv2.BORDER_REFLECT)
    for t,al in((T1,1-np.clip((g+2)/4,0,1)),(T2,np.clip((g-30)/6,0,1)),(T3,np.clip((g-110)/10,0,1))):
        if al>0: aa=t[...,3:]*al; im=im*(1-aa)+t[...,:3]*aa
    im=im+np.random.default_rng(i).normal(0,.012,(H,W,1)); cv2.imwrite(f"kf/{i:04d}.jpg",(np.clip(im,0,1)*255).astype(np.uint8),[1,94])
