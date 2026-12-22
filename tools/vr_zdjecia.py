#!/usr/bin/env python3
"""Realistyczne zdjęcia z publicznych generatorów na Hugging Face (bez konta, mają dzienny limit).
Użycie: vr_zdjecia.py KATALOG nazwa=seed ...   (prompty w PROMPTS)"""
import sys,json,re,urllib.request
A="Unedited vertical smartphone photo posted by an ordinary person, slightly crooked casual framing, natural skin texture, mixed indoor light, light noise. "
TATA="a stocky Polish man aged 55 with a grey moustache, thinning grey hair, white sleeveless undershirt and dark blue tracksuit bottoms"
OJC="a Polish father aged 52 with short grey hair, thin-frame glasses and a red checked flannel shirt"
KUBA="a skinny 22-year-old Polish man with a buzz cut and a plain grey hoodie"
PROMPTS={
"pralka_1":A+"A 21-year-old Polish man with messy brown hair in a grey t-shirt crouches in a cramped old apartment bathroom with beige tiles and puts a cream cable-knit wool sweater into a white front-loading washing machine. Plain wall in the upper part of the picture.",
"pralka_2":A+"A real brown short-haired dachshund stands on a bathroom rug in front of a white front-loading washing machine, wearing a tiny shrunken cream cable-knit wool sweater that fits it perfectly, looking proudly into the camera. Beige tiles, plain wall in the upper part.",
"stopnie_1":A+"In the hallway of an old Polish flat, "+TATA+" stands next to a wall thermostat with one finger on it and looks sternly and proudly at the camera. Plain wallpaper in the upper part.",
"stopnie_2":A+"Family dinner in a Polish flat: at the head of the table sits "+TATA+", smiling and relaxed, eating soup, while his wife, teenage son and daughter sit around the table in thick winter puffer jackets, woolly hats and gloves, freezing and annoyed, breath visible in the cold air. Plain wall in the upper part.",
"kot_1":A+"Photo taken from above: one brand new perfectly clean black knitted sweater laid flat on a light grey bedspread in an ordinary bedroom, daylight from a window.",
"kot_2":A+"Photo taken from above: a fluffy white cat lies in the middle of a black knitted sweater on a light grey bedspread, the black sweater is completely covered in white cat hair, the cat stares into the camera without any guilt, daylight from a window.",
"wiertarki_1":A+"In a bedroom doorway "+OJC+" stands with arms crossed and looks at the camera with disappointment, next to an open wardrobe packed with winter jackets. Plain wall in the upper part.",
"wiertarki_2":A+"In a cluttered home garage "+OJC+" stands proudly with hands on hips in front of a wall with fourteen different cordless drills hanging in rows, smiling with pure happiness. Fluorescent light.",
"galeria_1":A+"In a shopping mall clothing store "+KUBA+" holds the price tag of a dark green puffer jacket on a hanger and stares at it in quiet shock, eyes wide. Bright store light, plain white ceiling in the upper part.",
"galeria_2":A+"In a shopping mall clothing store "+KUBA+" very carefully lays a dark green puffer jacket down on a shelf with both hands, as if it were a sleeping newborn baby, tense face, while a big security guard in a black suit stands behind him and watches. Bright store light, plain white ceiling in the upper part.",
}
def gen(name,seed,out):
    B="https://tongyi-mai-z-image-turbo.hf.space/gradio_api/"
    body=json.dumps({"data":[PROMPTS[name],"720x1280 ( 9:16 )",seed,8,3.0,False,[]]}).encode()
    r=urllib.request.Request(B+"call/generate",body,{"Content-Type":"application/json"})
    e=json.load(urllib.request.urlopen(r,timeout=40))["event_id"]
    t=urllib.request.urlopen(B+"call/generate/"+e,timeout=100).read().decode()
    m=re.search(r'https://[^"]+?\.(?:png|webp|jpg|jpeg)',t)
    if not m: print(name,"BLAD",t[-400:]); return
    open(f"{out}/{name}_{seed}.png","wb").write(urllib.request.urlopen(m.group(0),timeout=60).read()); print(name,"ok")
if __name__=="__main__":
    for a in sys.argv[2:]:
        n,s=a.split("=")
        try: gen(n,int(s),sys.argv[1])
        except Exception as x: print(n,"BLAD",repr(x), getattr(x,"read",lambda:b"")()[:300])
