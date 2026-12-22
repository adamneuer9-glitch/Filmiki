#!/usr/bin/env python3
"""Karuzele 2 zdjęć z prawdziwych nagrań Mixkit (Stock Video Free License): napis + kadr.
Użycie: vr_real.py KATALOG_KLIPOW KATALOG_WYJ [nazwa...]"""
import sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
# nazwa: (id klipu, [(sekunda, środek kadru 0-1, napis), (…)])
P={
"VR200_telefon":(25582,[(6.5,.42,"Myślała, że piszę z inną"),(13.1,.42,"A ja o 3 w nocy pytałem o wymiary kurtki")]),
"VR201_lozko":(42269,[(6.6,.70,"Ona: pewnie myśli o innej"),(0.3,.42,"On: ciekawe, czy ta kurtka jest jeszcze dostępna")]),
"VR202_portfel":(18299,[(0.6,.60,"Sprawdzam, czy stać mnie na nową kurtkę"),(9.6,.55,"Stać mnie na metkę")]),
"VR203_kurier":(31267,[(2.0,.30,"Ja: w tym miesiącu nic nie zamawiam"),(9.4,.36,"Kurier: to dopiero pierwsza tura")]),
"VR204_myslalem":(8744,[(2.4,.35,"4 dni myślałem, czy kupić tę kurtkę"),(9.7,.40,"Ktoś inny myślał 4 minuty")]),
"VR205_inpost":(8741,[(8.6,.35,"Mama: z kim ty tak piszesz?"),(1.7,.38,"Paczkomat: paczka czeka na odbiór")]),
"VR206_dwa_w_nocy":(25592,[(1.8,.42,"Budzisz się i czujesz, że coś jest nie tak"),(7.1,.50,"Przypominasz sobie, co zamówiłaś o 2 w nocy")]),
"VR207_grudzien":(4526,[(1.5,.40,"Liczę, ile wydałam w grudniu"),(8.9,.40,"Już nie liczę")]),
"VR208_kot":(1535,[(3.2,.32,"Nowy czarny sweter leży na łóżku od 4 minut"),(0.1,.32,"Kot: dziękuję, właśnie takiego szukałem")]),
"VR209_o_niczym":(42978,[(0.3,.38,"Ona: o czym myślisz?\nOn: o niczym"),(9.8,.42,"On w głowie: to był jeden egzemplarz")]),
"VR210_babcia":(4781,[(0.2,.55,"Babcia, gdy przyjeżdżasz w samej bluzie"),(6.4,.60,"Babcia, gdy masz na sobie ciepłą kurtkę")]),
}
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
for c in ("tools/fonts/Montserrat-ExtraBold.ttf","tools/fonts/Montserrat-Bold.ttf"):
    if os.path.exists(c): F=c; break
def wrap(d,t,f,w):
    o=[]
    for par in t.split("\n"):
        l=""
        for x in par.split():
            if d.textlength((l+" "+x).strip(),font=f)>w: o.append(l); l=x
            else: l=(l+" "+x).strip()
        o.append(l)
    return o
def slide(src,t,cx,txt,out):
    r=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",src,"-frames:v","1","-f","image2pipe","-c:v","png","-"],capture_output=True,stdin=subprocess.DEVNULL)
    import io; im=Image.open(io.BytesIO(r.stdout)).convert("RGB"); W,H=im.size
    s=1200/H; im=im.resize((round(W*s),1200),Image.LANCZOS); x=max(0,min(im.width-1080,round(im.width*cx-540)))
    c=Image.new("RGB",(1080,1920),"white"); c.paste(im.crop((x,0,x+1080,1200)),(0,560))
    d=ImageDraw.Draw(c); z=68; f=ImageFont.truetype(F,z); L=wrap(d,txt,f,790); h=len(L)*z*1.2; y=max(262,535-h)
    for l in L: d.text((90,y),l,font=f,fill="#111"); y+=z*1.2
    f2=ImageFont.truetype(F,34); d.text((90,1790),"Vintage Room",font=f2,fill="#666")
    c.save(out,quality=93)
if __name__=="__main__":
    V,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); N=sys.argv[3:] or list(P)
    J=[(f"{V}/{P[n][0]}.mp4",t,cx,x,f"{O}/{n}_{i}.jpg") for n in N for i,(t,cx,x) in enumerate(P[n][1],1)]
    with ThreadPoolExecutor(6) as p: list(p.map(lambda a:slide(*a),J))
    print(len(J),"zdjęć",F)
