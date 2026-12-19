import subprocess,sys,os,re,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=os.path.dirname(os.path.abspath(__file__));os.chdir(S);sys.path.insert(0,S)
from inp import clean
K=1080/576
CAPO={'r1':(110,350,360,322),'r3':(115,468,350,74),'r5':(55,408,465,204),'r2':None}
def capbox(src):
    c=CAPO[src]
    if not c: return None
    x,y,w,h=c;return ((576-x-w)*K,y*K,(576-x)*K,(y+h)*K)
def seg(src,a,b,out,k=1):
    cap=cv2.VideoCapture(src+'.mp4');fps=cap.get(cv2.CAP_PROP_FPS);cap.set(cv2.CAP_PROP_POS_MSEC,a*1000)
    crop="crop=394:700:91:324," if src=='r2' else ""
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','576x1024','-r',str(fps),'-i','-',
       '-vf',f"setpts=PTS*{k},fps=30,{crop}hflip,scale=1080:1920:flags=lanczos,unsharp=5:5:0.7,eq=saturation=1.07:contrast=1.04",
       '-an','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    n=int((b-a)*fps+0.5)
    for _ in range(n):
        ok,fr=cap.read()
        if not ok: break
        if fr.shape[1]!=576: fr=cv2.resize(fr,(576,1024))
        p.stdin.write(clean(fr,src).tobytes())
    p.stdin.close();p.wait()
EMO=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
ERE=re.compile('([\U0001F300-\U0001FAFF☀-➿⭐️]+)')
def runs(l): return [q for q in ERE.split(l) if q]
def lw(d,l,ft,fs): return sum((fs*1.15*len([c for c in q if c!='️'])) if ERE.fullmatch(q) else d.textlength(q,font=ft) for q in runs(l))
def card(lines,out,boxes,fs=70):
    W,H=1080,1920;im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    ft=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf',fs)
    lh=int(fs*1.32);tot=lh*len(lines);ws=[lw(d,l,ft,fs) for l in lines];tw=max(ws)
    pad=int(fs*0.6)
    bx=[b for b in boxes if b]
    if bx:
        x0=min(b[0] for b in bx)-14;y0=min(b[1] for b in bx)-14;x1=max(b[2] for b in bx)+14;y1=max(b[3] for b in bx)+14
    else:
        x0,y0,x1,y1=W/2,H*0.5,W/2,H*0.5
    cx=(x0+x1)/2;cy=(y0+y1)/2
    x0=min(x0,cx-tw/2-pad);x1=max(x1,cx+tw/2+pad);y0=min(y0,cy-tot/2-pad*0.8);y1=max(y1,cy+tot/2+pad*0.8)
    x0=max(x0,40);x1=min(x1,W-40)
    bg=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(bg).rounded_rectangle((x0,y0,x1,y1),int(fs*0.5),fill=(255,255,255,255))
    sh=Image.new('RGBA',(W,H),(0,0,0,0));sh.paste((0,0,0,120),mask=bg.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(18))
    im.alpha_composite(sh,(0,10));im.alpha_composite(bg)
    f2=fs
    while f2<fs*1.7:
        g=f2+2;fg=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf',g)
        if max(lw(d,l,fg,g) for l in lines)+1.2*g>(x1-x0) or int(g*1.32)*len(lines)+0.9*g>(y1-y0): break
        f2=g
    fs=f2;ft=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf',fs);lh=int(fs*1.32);tot=lh*len(lines);ws=[lw(d,l,ft,fs) for l in lines]
    ty=cy-tot/2
    for k,(l,w) in enumerate(zip(lines,ws)):
        x=cx-w/2;y=ty+k*lh+fs*0.1
        for q in runs(l):
            if ERE.fullmatch(q):
                for c in q:
                    if c=='️':continue
                    e=Image.new('RGBA',(160,160),(0,0,0,0));ImageDraw.Draw(e).text((0,0),c,font=EMO,embedded_color=True)
                    e=e.crop(e.getbbox()).resize((int(fs*1.05),int(fs*1.05)),Image.LANCZOS)
                    im.alpha_composite(e,(int(x+fs*0.05),int(y+fs*0.02)));x+=fs*1.15
            else:
                d.text((x,y),q,font=ft,fill=(15,15,15));x+=d.textlength(q,font=ft)
    im.save(out)
def reel(name,segs,beats,fs=70):
    parts=[];t=0;spans=[]
    for i,sg in enumerate(segs):
        src,a,b=sg[:3];k=sg[3] if len(sg)>3 else 1
        p=f'{name}_{i}.mp4';seg(src,a,b,p,k);parts.append(p);d=(b-a)*k;spans.append((t,t+d,src));t+=d
    open(f'{name}.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{name}.txt','-c','copy',f'{name}_raw.mp4'],check=True)
    ins=['-i',f'{name}_raw.mp4'];fc='[0:v]null[v0]';cur='v0'
    for j,(t0,t1,lines) in enumerate(beats):
        bx=[capbox(s) for (a,b,s) in spans if a<t1 and b>t0]
        card(lines,f'{name}_card{j}.png',bx,fs);ins+=['-i',f'{name}_card{j}.png']
        fc+=f";[{cur}][{j+1}:v]overlay=0:0:enable='between(t,{t0},{t1})'[v{j+1}]";cur=f'v{j+1}'
    n=len(beats)+1
    subprocess.run(['ffmpeg','-v','error','-y',*ins,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-filter_complex',fc+f';[{cur}]format=yuv420p[v]',
      '-map','[v]','-map',f'{n}:a','-shortest','-c:v','libx264','-crf','17','-preset','slow','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{name}.mp4'],check=True)
R={
'MemHorrory':([('r5',0.0,2.0),('r1',0.0,3.0),('r1',5.2,7.5),('r5',5.2,7.4)],
 [(0,99,['Top 5 rzeczy, przez które','chcę spierdolić z Vinted 😭','1. „Kupujący zgłosił problem”','2. Pełny paczkomat, kurwa 📦','3. 4/5 ⭐ bez słowa, chuj wie za co','4. „A za 5 zł?” za Ralpha 💀','5. „Aktualne?” o 3:12 w nocy'])],54),
'MemPrezent':([('r3',12.0,14.0),('r3',14.0,16.2),('r5',2.0,4.0),('r5',5.5,7.6)],
 [(0,4.2,['Pakuję paczkę 20 minut','jak pierdolony prezent','na święta 🎁']),(4.2,99,['Kupujący: odbiera','i ani kurwa słowa,','zero opinii 💀'])],70),
'MemPaczki':([('r5',6.0,8.0),('r3',0.0,2.0),('r3',6.0,8.2),('r3',9.0,11.6)],
 [(0,4.0,['Ja: dziś wysyłam','tylko jedną paczkę 🙂']),(4.0,99,['Ja godzinę później:','ja pierdolę 😭'])],72),
'MemKasa':([('r5',0.0,2.0),('r1',0.0,2.5),('r3',1.95,3.0,1.9),('r3',9.0,11.6)],
 [(0,4.5,['Rodzina: znowu kupujesz','te szmaty z lumpeksu? 🙄']),(4.5,99,['Ja po miesiącu','na Vinted:','😎💸'])],70),
'MemSkrytki':([('r5',0.0,2.0),('r3',12.0,14.0),('r1',6.6,8.8),('r1',5.2,6.6)],
 [(0,4.0,['Jadę 15 minut','do paczkomatu','z 8 paczkami 📦']),(4.0,99,['„Brak wolnych skrytek”','no kurwa 💀'])],70),
'MemNagranie':([('r2',2.2,4.4),('r2',4.4,6.4),('r5',5.2,7.4),('r3',14.0,15.8)],
 [(0,4.2,['Kupujący: „paczka','przyszła pusta” 🤡']),(4.2,99,['Ja z nagraniem','z pakowania:','i chuj, nie tym razem 😎'])],70),
'MemGrudzien':([('r3',6.0,8.2),('r3',9.0,11.6),('r3',12.0,14.0),('r1',0.0,2.4)],
 [(0,4.6,['Wszyscy w grudniu:','pierniczki, choinka 🎄']),(4.6,99,['Vintedziarz w grudniu:','śpi między paczkami','jak pojebany 😭'])],70),
}
for n in (sys.argv[1:] or R): reel(n,*R[n])
print('ok')
