import subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=os.path.dirname(os.path.abspath(__file__));os.chdir(S)
# regions (orig 576x1024): caption band + both watermark spots
REG=[(40,350,496,330),(0,455,120,120),(420,750,156,140)]
def seg(src,a,b,out):
    f=f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30[v0];"
    cur='v0'
    cx,cy,cw,ch={'r1.mp4':(110,350,360,322),'r3.mp4':(115,468,350,74),'r5.mp4':(55,408,465,204)}[src]
    f+=f"[{cur}]delogo=x={cx}:y={cy}:w={cw}:h={ch},delogo=x=1:y=462:w=112:h=106,delogo=x=438:y=762:w=136:h=112[v9];";cur='v9'
    f+=f"[{cur}]hflip,scale=1080:1920:flags=lanczos,unsharp=5:5:0.8,eq=saturation=1.07:contrast=1.04[o]"
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',f,'-map','[o]','-an','-c:v','libx264','-crf','14','-preset','fast',out],check=True)
def card(lines,out,fs=66,cy=0.505):
    W,H=1080,1920;im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    ft=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',fs)
    lh=int(fs*1.32);tot=lh*len(lines);y0=int(H*cy-tot/2)
    ws=[d.textlength(l,font=ft) for l in lines];mw=max(ws)
    pad=36
    for k,(l,w) in enumerate(zip(lines,ws)):
        y=y0+k*lh
        d.rounded_rectangle(((W-w)/2-pad,y-14,(W+w)/2+pad,y+lh+4),22,fill=(255,255,255,255))
    for k,(l,w) in enumerate(zip(lines,ws)):
        d.text(((W-w)/2,y0+k*lh+2),l,font=ft,fill=(0,0,0))
    im.save(out)
def reel(name,segs,lines,**kw):
    parts=[]
    for i,(s,a,b) in enumerate(segs):
        p=f'{name}_{i}.mp4';seg(s,a,b,p);parts.append(p)
    open(f'{name}.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{name}.txt','-c','copy',f'{name}_raw.mp4'],check=True)
    card(lines,f'{name}_card.png',**kw)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{name}_raw.mp4','-i',f'{name}_card.png','-f','lavfi','-i','anullsrc=r=48000:cl=stereo',
      '-filter_complex','[0:v][1:v]overlay=0:0,format=yuv420p[v]','-map','[v]','-map','2:a','-shortest','-c:v','libx264','-crf','17','-preset','slow','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{name}.mp4'],check=True)
reel('MemHorrory',[('r5.mp4',0.0,2.0),('r1.mp4',0.0,3.0),('r1.mp4',5.0,7.5),('r5.mp4',4.0,6.2)],
 ['Top 5 horrorów sprzedawcy:','1. „kupujący zgłosił problem”','2. pełny paczkomat','3. ocena 4/5 bez słowa','4. „a za 5 zł?”','5. „aktualne?” o 3 w nocy'],fs=58,cy=0.50)
reel('MemPrezent',[('r3.mp4',12.0,14.0),('r3.mp4',14.0,16.2),('r5.mp4',2.0,4.0),('r5.mp4',5.5,7.6)],
 ['Pakuję 20 minut','jak prezent, a kupujący','nawet nie wystawi opinii'],fs=70,cy=0.50)
reel('MemPaczki',[('r3.mp4',6.0,8.2),('r3.mp4',9.0,11.6),('r3.mp4',0.0,2.0),('r5.mp4',6.0,8.0)],
 ['12 paczek naraz,','a paczkomat już','mówi mi po imieniu'],fs=70,cy=0.50)
print('ok')
