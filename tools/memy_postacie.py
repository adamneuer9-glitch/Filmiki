#!/usr/bin/env python3
"""Memy na cudzych klipach z postaciami (decyzja właściciela 12.12): kadruje tak, by stary napis i znak wodny TikToka były poza kadrem (bez rozmyć),
ucina końcówkę z logo, dokleja nasz napis. Współrzędne w pikselach źródła 576x1024."""
import sys, os, subprocess, json, textwrap
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__)); from anim import font
U = "/root/.claude/uploads/4823958a-0f90-53ee-a2d2-a09c5f598f73"
OUT = "/home/user/Filmiki/rolki/1212_postacie"; S = 1080/576
JOBS = [
 dict(name="P1_ziomek_paczka_3_tygodnie", src="1fa59d8a", end=14.05, crop=(185,330,576,575),
      caps=[(0, ["pov: sprzedawca z Vinted tłumaczy,", "czemu paczka szła *3 tygodnie* 📦"])]),
 dict(name="P2_gangster_vinted_pyta", src="316fe440", end=6.05, crop=(170,225,576,660),
      caps=[(0, ["Vinted: skąd masz *150 sprzedaży*", "w miesiąc i *zero firmy?* 🤨", "Ja:"])]),
 dict(name="P4_obiad_przed_po_wstrzymaniu", src="d5f2e180", end=10.28, crop=(0,0,576,452), crop2=(5.8,(0,604,428,1024)),
      caps=[(0, ["Obiad, kiedy Vinted", "*wypłacił kasę* 💸"]), (5.8, ["Obiad, kiedy Vinted napisał", "*„środki wstrzymane”* 🥲"])]),
]
from PIL import ImageFont, ImageFilter
EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
RED = (254, 44, 85)
def segs(line):
    out = []; hl = False
    for k, part in enumerate(line.split("*")):
        if part: out.append((part, k % 2 == 1))
    return out
def is_emo(ch): return ord(ch) > 0x2600 and ch not in "„”"
def draw_line(line, F, size):
    # zwraca obraz RGBA jednej linijki: białe zaokrąglone tło, czarny tekst, *wyróżnienie* na czerwono, emoji kolorowe
    pieces = []
    for txt, hl in segs(line):
        buf = ""
        for ch in txt:
            if is_emo(ch):
                if buf: pieces.append(("t", buf, hl)); buf = ""
                pieces.append(("e", ch, hl))
            else: buf += ch
        if buf: pieces.append(("t", buf, hl))
    d0 = ImageDraw.Draw(Image.new("RGB", (1, 1))); es = int(size * 1.1)
    W = sum(d0.textlength(t, font=F) if k == "t" else es + 6 for k, t, _ in pieces)
    padx, h = 30, int(size * 1.55)
    im = Image.new("RGBA", (int(W) + 2 * padx, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, h - 1], radius=22, fill=(255, 255, 255, 255))
    x = padx
    for k, t, hl in pieces:
        if k == "t":
            d.text((x, h // 2), t, font=F, fill=RED if hl else (12, 12, 16), anchor="lm"); x += d.textlength(t, font=F)
        else:
            e = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(e).text((0, 0), t, font=EMO, embedded_color=True)
            e = e.crop(e.getbbox()).resize((es, es)); im.alpha_composite(e, (int(x) + 3, (h - es) // 2)); x += es + 6
    return im
def cap_png(lines, path):
    size = 62; F = font(size, True)
    ims = [draw_line(l, F, size) for l in lines]
    while max(i.width for i in ims) > 1030 and size > 40:
        size -= 3; F = font(size, True); ims = [draw_line(l, F, size) for l in lines]
    H = sum(i.height for i in ims) - 10 * (len(ims) - 1)
    im = Image.new("RGBA", (1080, 290), (0, 0, 0, 0)); y = 290 - H - 10
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    for i in ims: layer.alpha_composite(i, ((1080 - i.width) // 2, y)); y += i.height - 10
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(layer.getchannel("A").point(lambda v: int(v * 0.45)))
    sh = sh.filter(ImageFilter.GaussianBlur(10)); im.alpha_composite(sh, (0, 8)); im.alpha_composite(layer)
    im.save(path)
for j in JOBS:
    src = [f for f in os.listdir(U) if f.startswith(j["src"])][0]; src = f"{U}/{src}"
    x0,y0,x1,y1 = j["crop"]; w,h = x1-x0, y1-y0; H = round(1080*h/w/2)*2
    top = max(300, (1920-H)//2 + 60)          # obraz trochę niżej, napis nad nim
    inputs = ["-i", src]
    fc = [f"[0:v]crop={w}:{h}:{x0}:{y0},scale=1080:{H}:flags=lanczos,unsharp=5:5:0.9:5:5:0.0,setsar=1[f]",
          "color=black:s=1080x1920:r=30[bg]", f"[bg][f]overlay=0:{top}:shortest=1[v0]"]
    if j.get("crop2"):
        t2,(a0,b0,a1,b1) = j["crop2"]; H2 = round(1080*(b1-b0)/(a1-a0)/2)*2
        fc[0] = fc[0].replace("[0:v]","[0:v]split[s1][s2];[s1]",1)
        fc.append(f"[s2]crop={a1-a0}:{b1-b0}:{a0}:{b0},scale=1080:{H2}:flags=lanczos,unsharp=5:5:0.9:5:5:0.0,setsar=1[f2]")
        fc.append(f"[v0][f2]overlay=0:{top}:enable='gte(t,{t2})'[v0b]")
        fc.append("[v0b]null[v0c]"); fc[2] = fc[2]
        fc = [x.replace("[v0b]null[v0c]","[v0b]copy[v0c]") for x in fc]
    last = "v0c" if j.get("crop2") else "v0"; caps = j["caps"]
    for i,(t0,txt) in enumerate(caps):
        p = f"{OUT}/_cap{i}.png"; cap_png(txt, p); inputs += ["-loop", "1", "-i", p]
        t1 = caps[i+1][0] if i+1 < len(caps) else 99
        fc.append(f"[{i+1}:v]format=rgba,fade=t=in:st={t0}:d=0.18:alpha=1[cp{i}]")
        fc.append(f"[{last}][cp{i}]overlay=0:'{max(top-300,230)}+max(0,40*(1-(t-{t0})/0.18))':enable='between(t,{t0},{t1-0.001})'[v{i+1}]"); last=f"v{i+1}"
    fc.append(f"[0:a]afade=t=out:st={j['end']-0.35}:d=0.35[au]")
    out = f"{OUT}/{j['name']}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[{last}]","-map","[au]",
        "-t",str(j["end"]),"-r","30","-c:v","libx264","-crf","16","-preset","slow","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",out],check=True)
    print(out, H, top)
for f in os.listdir(OUT):
    if f.startswith("_cap"): os.remove(f"{OUT}/{f}")
