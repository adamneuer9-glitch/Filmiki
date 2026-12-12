import math,sys,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=sys.argv[1]; R='/home/user/Filmiki/rolki/ekrany_wlasne/0512_portfel_zakupy/'
W,H,FPS=1080,1920,30; CUT=6.4
def prep(f,y0):
    im=Image.open(R+f).convert('RGB'); k=W/im.width; im=im.resize((W,round(im.height*k)),Image.LANCZOS)
    return im.crop((0,y0,W,y0+H))
A=prep('02_profil_portfel_4995zl.png',190); B=prep('03_portfel_potwierdz_tozsamosc.png',421)
import numpy as np
def box(im,y,h,x0=40,x1=1040):
    d=ImageDraw.Draw(im)
    for t in range(8): d.rounded_rectangle((x0-t,y-t,x1+t,y+h+t),24,outline=(255,214,0))
    return im
A=box(A,388,120); B=box(B,617,190,110,970)
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',50)
POV=["POV: masz 4995 zł na Vinted","i chcesz to wypłacić przed świętami"]
fs=sorted(glob.glob(S+'/cut/*.png'))
PANEL=Image.new('RGBA',(W,H),(0,0,0,0)); pd=ImageDraw.Draw(PANEL)
for yy in range(880,H): pd.line((0,yy,W,yy),fill=(8,8,10,int(255*min(1,(yy-880)/170))))
K=W/576
for i,f in enumerate(fs):
    t=i/FPS
    if t<CUT: z=1+0.05*t/CUT; bg=A; cy=448
    else: z=1.03+0.04*(t-CUT)/3; bg=B; cy=710
    bw,bh=round(W*z),round(H*z); b=bg.resize((bw,bh),Image.LANCZOS)
    ox=(bw-W)//2; oy=round(cy*z-cy); fr=b.crop((ox,oy,ox+W,oy+H)).convert('RGBA')
    fr.alpha_composite(PANEL)
    p=Image.open(f).convert('RGBA')
    # usuń znak wodny przy prawej krawędzi
    q=np.array(p).astype(np.int16); rgb=q[...,:3]; mx=rgb.max(2); mn=rgb.min(2); sat=mx-mn
    m=np.zeros(mx.shape,bool)
    reg=np.zeros(mx.shape,bool); reg[560:,430:]=True
    m|=reg&(((sat<45)&((mx>150)|(mx<70)))|((rgb[...,0]>170)&(rgb[...,2]<120))|((rgb[...,1]>170)&(rgb[...,0]<90)))
    ear=np.zeros(mx.shape,bool); ear[330:560,310:]=True
    m|=ear&(sat<32)&(mx>70)
    mm=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
    q[...,3]=np.where(np.array(mm)>0,0,q[...,3]); p=Image.fromarray(q.astype(np.uint8),'RGBA')
    s=K*(1.0 if t<CUT else 1.0+0.06*min(1,(t-CUT)/2))
    pw,ph=round(576*s),round(864*s); p=p.resize((pw,ph),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2.2,percent=140,threshold=2))
    x=(W-pw)//2; y=H-ph+60
    if CUT<=t<CUT+0.3: x+=round(16*math.sin(t*90))
    fr.alpha_composite(p,(x,y))
    d=ImageDraw.Draw(fr)
    # biała plakietka POV zakrywa stary napis
    y0=y+round(548*s); 
    d.rounded_rectangle((70,y0,1010,y0+round(118*s)),26,fill='white')
    for k,l in enumerate(POV):
        w=d.textlength(l,font=F); d.text(((W-w)/2,y0+round(118*s)/2-62+k*64),l,font=F,fill='black')
    if CUT<=t<CUT+0.12: fr.alpha_composite(Image.new('RGBA',(W,H),(255,255,255,int(255*(1-(t-CUT)/0.12)*0.85))))
    fr.convert('RGB').save(f'{S}/ff/{i:04d}.jpg',quality=97)
print(len(fs))
