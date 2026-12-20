import math,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=sys.argv[1]; R='/home/user/Filmiki/rolki/ekrany_wlasne/0512_portfel_zakupy/'
W,H,FPS=1080,1920,30; T=8.6; CUT=5.0
def prep(f,y0):
    im=Image.open(R+f).convert('RGB'); k=W/im.width; im=im.resize((W,round(im.height*k)),Image.LANCZOS)
    return im.crop((0,y0,W,y0+H))
A=prep('02_profil_portfel_4995zl.png',190); B=prep('03_portfel_potwierdz_tozsamosc.png',550)
# highlight boxes (in cropped coords)
def box(im,y,h,x0=40,x1=1040):
    d=ImageDraw.Draw(im); 
    for t in range(8): d.rounded_rectangle((x0-t,y-t,x1+t,y+h+t),24,outline=(255,214,0))
    return im
A=box(A,448-60,120); B=box(B,488,190,110,970)
zb=Image.open(S+'/zb_cut.png').convert('RGBA').crop((212,0,1078,700))
zs=W*1.18/zb.width; zb=zb.resize((round(zb.width*zs),round(zb.height*zs)),Image.LANCZOS)
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',56)
FC=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',48)
POV=["POV: masz 4995 zł na Vinted","i chcesz to wypłacić","przed świętami"]
CAP=[(0.4,2.3,"I to był moment, kiedy poczułem,"),(2.3,4.9,"że mogę z tego żyć.")]
def text_c(d,y,s,f,stroke=7):
    w=d.textlength(s,font=f); d.text(((W-w)/2,y),s,font=f,fill='white',stroke_width=stroke,stroke_fill='black')
n=round(T*FPS)
for i in range(n):
    t=i/FPS
    if t<CUT:
        z=1+0.06*t/CUT; bg=A
        cy=448
    else:
        z=1.04+0.05*(t-CUT)/(T-CUT); bg=B; cy=580
    bw,bh=round(W*z),round(H*z); b=bg.resize((bw,bh),Image.BILINEAR)
    ox=(bw-W)//2; oy=round(cy*z-cy); fr=b.crop((ox,oy,ox+W,oy+H)).convert('RGBA')
    # gradient bottom
    g=Image.new('L',(1,H)); 
    for y in range(H): g.putpixel((0,y),int(max(0,min(200,(y-900)/700*200))))
    fr.alpha_composite(Image.merge('RGBA',[Image.new('L',(W,H),0)]*3+[g.resize((W,H))]))
    # character: bob, and push-in after cut
    if t<CUT: s=1.0; dy=round(6*math.sin(t*2.2))
    else:
        p=min(1,(t-CUT)/0.25); s=1.0+0.10*min(1,(t-CUT)/2.5); dy=round(-14*(1-p))
    zw,zh=round(zb.width*s),round(zb.height*s); z2=zb.resize((zw,zh),Image.BILINEAR)
    x=(W-zw)//2; y=H-zh+30+dy
    # shake at cut
    if CUT<=t<CUT+0.3: x+=round(18*math.sin(t*90)); 
    fr.alpha_composite(z2,(x,y))
    d=ImageDraw.Draw(fr)
    [text_c(d,860+k*70,l,F) for k,l in enumerate(POV)]
    for a,b2,c in CAP:
        if a<=t<b2:
            w=d.textlength(c,font=FC); d.rounded_rectangle(((W-w)/2-22,1600,(W+w)/2+22,1682),18,fill=(0,0,0,215)); d.text(((W-w)/2,1610),c,font=FC,fill='white')
    if CUT<=t<CUT+0.12:
        fr.alpha_composite(Image.new('RGBA',(W,H),(255,255,255,int(255*(1-(t-CUT)/0.12)*0.85))))
    fr.convert('RGB').save(f'{S}/fr/{i:04d}.jpg',quality=92)
print(n)
