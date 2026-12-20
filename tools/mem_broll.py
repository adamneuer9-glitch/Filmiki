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
import re
EMO=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
ERE=re.compile('([\U0001F300-\U0001FAFF☀-➿⭐️]+)')
def runs(l): return [p for p in ERE.split(l) if p]
def lw(d,l,ft,fs):
    return sum((fs*1.15*len([c for c in p if c!='️'])) if ERE.fullmatch(p) else d.textlength(p,font=ft) for p in runs(l))
def card(lines,out,fs=72,cy=0.5):
    W,H=1080,1920;im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    ft=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf',fs)
    lh=int(fs*1.38);tot=lh*len(lines);y0=int(H*cy-tot/2);pad=int(fs*0.42);R=int(fs*0.36)
    ws=[lw(d,l,ft,fs) for l in lines]
    bg=Image.new('RGBA',(W,H),(0,0,0,0));bd=ImageDraw.Draw(bg)
    for k,w in enumerate(ws):
        y=y0+k*lh;bd.rounded_rectangle(((W-w)/2-pad,y-6,(W+w)/2+pad,y+lh+6),R,fill=(255,255,255,255))
    sh=Image.new('RGBA',(W,H),(0,0,0,0));sh.paste((0,0,0,110),mask=bg.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(14))
    im.alpha_composite(sh,(0,8));im.alpha_composite(bg)
    for k,(l,w) in enumerate(zip(lines,ws)):
        x=(W-w)/2;y=y0+k*lh+int(fs*0.12)
        for p in runs(l):
            if ERE.fullmatch(p):
                for c in p:
                    if c=='️':continue
                    e=Image.new('RGBA',(160,160),(0,0,0,0));ImageDraw.Draw(e).text((0,0),c,font=EMO,embedded_color=True)
                    e=e.crop(e.getbbox()).resize((int(fs*1.05),int(fs*1.05)),Image.LANCZOS)
                    im.alpha_composite(e,(int(x+fs*0.05),int(y+fs*0.02)));x+=fs*1.15
            else:
                d.text((x,y),p,font=ft,fill=(18,18,18));x+=d.textlength(p,font=ft)
    im.save(out)
def reel(name,segs,beats,**kw):
    parts=[]
    for i,(s_,a,b) in enumerate(segs):
        p=f'{name}_{i}.mp4';seg(s_,a,b,p);parts.append(p)
    open(f'{name}.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{name}.txt','-c','copy',f'{name}_raw.mp4'],check=True)
    ins=['-i',f'{name}_raw.mp4'];fc='[0:v]null[v0]';cur='v0'
    for k,(t0,t1,lines) in enumerate(beats):
        card(lines,f'{name}_card{k}.png',**kw);ins+=['-i',f'{name}_card{k}.png']
        fc+=f";[{cur}][{k+1}:v]overlay=0:0:enable='between(t,{t0},{t1})'[v{k+1}]";cur=f'v{k+1}'
    n=len(beats)+1
    subprocess.run(['ffmpeg','-v','error','-y',*ins,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-filter_complex',fc+f';[{cur}]format=yuv420p[v]',
      '-map','[v]','-map',f'{n}:a','-shortest','-c:v','libx264','-crf','17','-preset','slow','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{name}.mp4'],check=True)
reel('MemHorrory',[('r5.mp4',0.0,2.0),('r1.mp4',0.0,3.0),('r1.mp4',5.0,7.5),('r5.mp4',4.0,6.2)],
 [(0,99,['Top 5 rzeczy, przez które','chcę spierdolić z Vinted 😭','1. „Kupujący zgłosił problem”','2. Pełny paczkomat, kurwa 📦','3. 4/5 ⭐ bez słowa, chuj wie za co','4. „A za 5 zł?” za Ralpha 💀','5. „Aktualne?” o 3:12 w nocy'])],fs=54)
reel('MemPrezent',[('r3.mp4',12.0,14.0),('r3.mp4',14.0,16.2),('r5.mp4',2.0,4.0),('r5.mp4',5.5,7.6)],
 [(0,4.2,['Pakuję paczkę 20 minut','jak pierdolony prezent','na święta 🎁']),(4.2,99,['Kupujący: odbiera','i ani kurwa słowa,','zero opinii 💀'])],fs=72)
reel('MemPaczki',[('r5.mp4',6.0,8.0),('r3.mp4',0.0,2.0),('r3.mp4',6.0,8.2),('r3.mp4',9.0,11.6)],
 [(0,4.0,['Ja: dziś wysyłam','tylko jedną paczkę 🙂']),(4.0,99,['Ja godzinę później:','ja pierdolę 😭'])],fs=74)
print('ok')
