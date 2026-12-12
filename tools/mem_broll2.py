import subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=os.path.dirname(os.path.abspath(__file__));os.chdir(S)
# regions (orig 576x1024): caption band + both watermark spots
REG=[(40,350,496,330),(0,455,120,120),(420,750,156,140)]
def seg(src,a,b,out,k=1):
    f=f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{k},fps=30[v0];"
    cur='v0'
    cx,cy,cw,ch={'r1.mp4':(110,350,360,322),'r3.mp4':(115,468,350,74),'r5.mp4':(55,408,465,204),'r2.mp4':(45,155,480,180)}[src]
    f+=f"[{cur}]delogo=x={cx}:y={cy}:w={cw}:h={ch},delogo=x=1:y=462:w=112:h=106,delogo=x=438:y=762:w=136:h=112[v9];";cur='v9'
    f+=f"[{cur}]"+("crop=394:700:91:324," if src=='r2.mp4' else "")+"hflip,scale=1080:1920:flags=lanczos,unsharp=5:5:0.8,eq=saturation=1.07:contrast=1.04[o]"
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
    for i,sg in enumerate(segs):
        p=f'{name}_{i}.mp4';seg(*sg[:3],p,*sg[3:]);parts.append(p)
    open(f'{name}.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{name}.txt','-c','copy',f'{name}_raw.mp4'],check=True)
    ins=['-i',f'{name}_raw.mp4'];fc='[0:v]null[v0]';cur='v0'
    for k,(t0,t1,lines) in enumerate(beats):
        card(lines,f'{name}_card{k}.png',**kw);ins+=['-i',f'{name}_card{k}.png']
        fc+=f";[{cur}][{k+1}:v]overlay=0:0:enable='between(t,{t0},{t1})'[v{k+1}]";cur=f'v{k+1}'
    n=len(beats)+1
    subprocess.run(['ffmpeg','-v','error','-y',*ins,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-filter_complex',fc+f';[{cur}]format=yuv420p[v]',
      '-map','[v]','-map',f'{n}:a','-shortest','-c:v','libx264','-crf','17','-preset','slow','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{name}.mp4'],check=True)
import sys
W=sys.argv[1:]
R={
'MemKasa':([('r5.mp4',0.0,2.0),('r1.mp4',0.0,2.5),('r3.mp4',1.95,3.0,1.9),('r3.mp4',9.0,11.6)],
 [(0,4.5,['Rodzina: znowu kupujesz','te szmaty z lumpeksu? 🙄']),(4.5,99,['Ja po miesiącu','na Vinted:','😎💸'])]),
'MemSkrytki':([('r5.mp4',0.0,2.0),('r3.mp4',12.0,14.0),('r1.mp4',6.6,8.8),('r1.mp4',5.0,6.6)],
 [(0,4.0,['Jadę 15 minut','do paczkomatu','z 8 paczkami 📦']),(4.0,99,['„Brak wolnych skrytek”','no kurwa 💀'])]),
'MemNagranie':([('r2.mp4',2.2,4.4),('r2.mp4',4.4,6.4),('r5.mp4',4.0,6.2),('r3.mp4',14.0,15.8)],
 [(0,4.2,['Kupujący: „paczka','przyszła pusta” 🤡']),(4.2,99,['Ja z nagraniem','z pakowania:','i chuj, nie tym razem 😎'])]),
}
for n in W: reel(n,*R[n],fs=70)
print('ok')
