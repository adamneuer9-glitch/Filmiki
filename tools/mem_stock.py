import subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1]; OUT='/home/user/Filmiki/rolki/1212_vt/'
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',56)
def txt(lines,path):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    y=820-len(lines)*36
    for l in lines:
        w=d.textlength(l,font=F); d.text(((1080-w)/2,y),l,font=F,fill='white',stroke_width=3,stroke_fill=(0,0,0,200)); y+=72
    im.save(path)
def seg(src,ss,dur,out):
    vf="scale=-2:1920,crop=1080:1920,setsar=1,fps=30" 
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(dur),'-i',f'{S}/v/{src}.mp4','-vf',vf,'-an','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',out],check=True)
REELS={
 'MemObiad':{'music':'400','segs':[('45718',0.8,2.3,0),('45725',0.5,2.3,0),('49015',1.5,3.0,1),('49017',2.0,2.4,1)],
   'txt':[["Obiad, kiedy Vinted","wypłaci kasę"],["Obiad, kiedy portfel","każe potwierdzić tożsamość"]]},
 'MemKupujacy':{'music':'282','segs':[('41174',0.3,3.4,0),('42137',1.0,3.0,0),('31155',3.5,3.0,0)],
   'txt':[["Co mówię do kupującego,","który zapłacił od razu,","bez „a za ile?”"]]},
 'MemPakowanie':{'music':'369','segs':[('23327',1.0,2.8,0),('42137',6.0,3.4,0),('42164',2.0,3.2,0)],
   'txt':[["Pakuję 20 minut jak prezent,","a kupujący nawet","nie wystawi opinii"]]},
}
for name,r in REELS.items():
    parts=[]; t=0; ovl=[]
    for i,(src,ss,dur,ti) in enumerate(r['segs']):
        p=f'{S}/{name}_{i}.mp4'; seg(src,ss,dur,p); parts.append(p); ovl.append((t,t+dur,ti)); t+=dur
    open(f'{S}/{name}.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{S}/{name}.txt','-c','copy',f'{S}/{name}_cat.mp4'],check=True)
    pngs=[]
    for k,l in enumerate(r['txt']): pth=f'{S}/{name}_t{k}.png'; txt(l,pth); pngs.append(pth)
    inputs=['-i',f'{S}/{name}_cat.mp4']; 
    for p in pngs: inputs+=['-i',p]
    inputs+=['-i',f"{S}/m/{r['music']}.mp3"]
    fc=''; last='[0:v]'
    for k in range(len(pngs)):
        a=min(o[0] for o in ovl if o[2]==k); b=max(o[1] for o in ovl if o[2]==k)
        fc+=f"{last}[{k+1}:v]overlay=0:0:enable='between(t,{a},{b})'[v{k}];"; last=f'[v{k}]'
    mi=len(pngs)+1
    fc+=f"[{mi}:a]atrim=0:{t},afade=t=in:d=0.2,afade=t=out:st={t-0.8}:d=0.8,loudnorm=I=-14:TP=-1.5[a]"
    subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',fc,'-map',last,'-map','[a]','-c:v','libx264','-crf','17','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',OUT+name+'.mp4'],check=True)
    print(name,round(t,1))
