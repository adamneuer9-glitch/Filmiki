#!/usr/bin/env python3
"""Kompilacja pionowych rolek w film 16:9 na YouTube (styl YT1): rozmyte tło, pion po prawej,
panel rozdziału po lewej, pasek postępu, outro. Użycie: yt_kompilacja.py out.mp4 plik|Tytuł|żółta_część ..."""
import sys, os, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from anim import font
out = sys.argv[1]; parts = [a.split("|") for a in sys.argv[2:]]
W = os.path.abspath(os.path.dirname(out)) + "/tmp"; os.makedirs(W, exist_ok=True)
dur = lambda f: float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
ds = [dur(p[0]) for p in parts]; T = sum(ds); n = len(parts)
YEL=(255,214,70)
def panel(i):
    im = Image.new("RGBA",(1920,1080),(0,0,0,0)); d = ImageDraw.Draw(im)
    t = f"ROZDZIAŁ {i+1}/{n}"; f = font(36,True)
    d.rounded_rectangle([110,300,110+d.textlength(t,font=f)+44,364],radius=32,fill=YEL)
    d.text((132,309),t,font=f,fill=(14,12,22))
    y = 410
    for txt,col in ((parts[i][1],(255,255,255)),(parts[i][2],YEL)):
        fs = 76
        while d.textlength(txt,font=font(fs,True)) > 780 and fs > 40: fs -= 4
        d.text((110,y),txt,font=font(fs,True),fill=col); y += fs + 22
    d.text((110,930),"@vint3dziaarzz",font=font(38,True),fill=(220,220,230))
    # pasek postępu: segmenty
    x0, x1 = 110, 1740; acc = 0
    for k,dk in enumerate(ds):
        a = x0 + (x1-x0)*acc/T; b = x0 + (x1-x0)*(acc+dk)/T - 6
        d.rounded_rectangle([a,1030,b,1040],radius=5,fill=YEL if k<=i else (90,90,100)); acc += dk
    return im
segs = []
for i,p in enumerate(parts):
    png = f"{W}/p{i}.png"; panel(i).save(png); s = f"{W}/s{i}.mp4"; segs.append(s)
    fc = ("[0:v]fps=30,split=2[a][b];[a]scale=1920:-2,crop=1920:1080,boxblur=30:3,eq=brightness=-0.32[bg];"
          "[b]scale=-2:980[fg];[bg][fg]overlay=1060:50[c];[c][1:v]overlay=0:0[v];"
          "[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-1.5[au]")
    subprocess.run(["ffmpeg","-v","error","-y","-i",p[0],"-loop","1","-i",png,"-filter_complex",fc,"-map","[v]","-map","[au]",
        "-t",str(ds[i]),"-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k",s],check=True)
# outro
o = Image.new("RGB",(1920,1080),(18,16,28)); d = ImageDraw.Draw(o)
d.text((960,400),"SUBSKRYBUJ",font=font(150,True),fill=YEL,anchor="mm")
d.text((960,560),"Codziennie triki i ostrzeżenia z Vinted",font=font(58),fill=(240,240,248),anchor="mm")
d.text((960,670),"TikTok / Instagram: @vint3dziaarzz",font=font(48,True),fill=(170,166,200),anchor="mm")
o.save(f"{W}/outro.png")
subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-i",f"{W}/outro.png","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t","5",
    "-vf","fps=30,fade=t=in:d=0.4","-c:v","libx264","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k",f"{W}/outro.mp4"],check=True)
segs.append(f"{W}/outro.mp4")
open(f"{W}/list.txt","w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{W}/list.txt","-c","copy","-movflags","+faststart",out],check=True)
acc=0
for i,p in enumerate(parts):
    print(f"{int(acc//60)}:{int(acc%60):02d} {p[1]} {p[2]}"); acc+=ds[i]
print(f"{int(acc//60)}:{int(acc%60):02d} Subskrybuj")
