#!/usr/bin/env python3
"""Memy na cudzych klipach z postaciami (decyzja właściciela 12.12): kadruje tak, by stary napis i znak wodny TikToka były poza kadrem (bez rozmyć),
ucina końcówkę z logo, dokleja nasz napis. Współrzędne w pikselach źródła 576x1024."""
import sys, os, subprocess, json, textwrap
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__)); from anim import font
U = sys.argv[1] if len(sys.argv) > 1 else "."
OUT = "/home/user/Filmiki/rolki/1312_postacie"; S = 1080/576
JOBS = [
 dict(name="P1_ziomek_paczka_3_tygodnie", src="1fa59d8a", end=14.05, crop=(185,330,576,575),
      caps=[(0, ["pov: sprzedawca z Vinted tłumaczy,", "czemu paczka szła *3 tygodnie* 📦"])]),
 dict(name="P2_gangster_vinted_pyta", src="316fe440", end=6.05, crop=(170,225,576,615),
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
    im = Image.new("RGBA", (1080, H + 30), (0, 0, 0, 0)); y = 0
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    for i in ims: layer.alpha_composite(i, ((1080 - i.width) // 2, y)); y += i.height - 10
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(layer.getchannel("A").point(lambda v: int(v * 0.45)))
    sh = sh.filter(ImageFilter.GaussianBlur(10)); im.alpha_composite(sh, (0, 8)); im.alpha_composite(layer)
    im.save(path); return H
ESR_W = "/tmp/claude-0/-home-user-Filmiki/4823958a-0f90-53ee-a2d2-a09c5f598f73/scratchpad/esr.pth"
WORK = "/tmp/claude-0/-home-user-Filmiki/4823958a-0f90-53ee-a2d2-a09c5f598f73/scratchpad/esr_work"

CAP_Y = 330
JOBS = [
 ("02_najman_odwaga_z_odwaznikiem", ["Kupujący: *zgłoszę cię* 😡", "Ja:"], 0),
 ("03_najman_tu_nikogo_nie_ma", ["pov: idziesz do paczkomatu,", "a *paczki nie ma* 📦"], (340, 0, 900, 720)),
 ("04_najman_co_ty_mowisz", ["Kupujący: *5 zł* za Monclera?", "Ja:"], 120),
 ("06_kulesza_seneka_mlodszy", ["Kupujący: *gdzie moja paczka?* 😡", "Ja:"], 240),
 ("07_lil_masti_legenda_internetu", ["Ja tłumaczę kupującemu,", "czemu *nie zejdę z ceny* 💅"], 240),
 ("09_pudzian_tanio_skory_nie_sprzedam", ["Kupujący: *ostatnia cena?* 🥺", "Ja:"], 240),
 ("10_pudzian_cierpliwy_kamien_ugotuje", ["Paczka idzie *3. tydzień* 📦", "Ja:"], None),
 ("11_adamek_chleb_z_szynka_jest", ["Ile zarabiasz *na Vinted?* 💸", "Ja:"], 240),
 ("12_adamek_nie_musze_isc_do_pracy", ["Ja po *150 sprzedażach*", "na Vinted:"], 240),
 ("13_materna_zajebiste_pytanie", ["Kupujący po 3 dniach:", "*„czy jeszcze aktualne?”*", "Ja:"], None),
 ("14_boxdel_oczywiscie_ze_tak", ["Kupujący: to *oryginał?* 🤨", "Ja:"], 240),
 ("15_materna_boli_mnie_wszystko", ["Ja po spakowaniu", "*30 paczek* naraz 📦"], None),
 ("18_simlat_godnosc_mi_nie_pozwala", ["Kupujący: zejdziesz *do 10 zł?*", "Ja:"], None),
]
only = sys.argv[2:] 
for name, caps, crop in JOBS:
    if only and name[:2] not in only: continue
    src = f"{U}/{name}.mp4"; cp = f"{OUT}/_cap_{name[:2]}.png"
    ch = cap_png(caps, cp)
    top = CAP_Y + ch + 28
    if isinstance(crop, int):
        vf = f"crop=1440:1080:{crop}:0,scale=1080:810:flags=lanczos,unsharp=5:5:0.4"; x = 0
    elif crop:
        x0, y0, x1, y1 = crop; h = min(1500, 1920 - top - 200); w = round(h * (x1 - x0) / (y1 - y0)); w -= w % 2
        vf = f"crop={x1-x0}:{y1-y0}:{x0}:{y0},scale={w}:{h}:flags=lanczos,unsharp=5:5:0.4"; x = (1080 - w) // 2
    else:
        vf = "scale=1080:608:flags=lanczos,unsharp=5:5:0.4"; x = 0
    d = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src],capture_output=True,text=True).stdout)
    out = f"{OUT}/M{name[:2]}_{name[3:]}.mp4"
    fc = (f"color=black:s=1080x1920:r=30:d={d}[bg];[0:v]{vf},setsar=1[v];[bg][v]overlay={x}:{top}[b];"
          f"[b][1:v]overlay=0:'{CAP_Y}+max(0,40*(1-t/0.18))':format=auto[o];"
          f"[0:a]loudnorm=I=-14:TP=-1.5,afade=t=in:d=0.05,afade=t=out:st={max(0,d-0.25)}:d=0.25[a]")
    subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-loop","1","-i",cp,"-filter_complex",fc,"-map","[o]","-map","[a]",
                    "-t",str(d),"-r","30","-c:v","libx264","-crf","16","-preset","slow","-pix_fmt","yuv420p",
                    "-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",out],check=True)
    print(out, round(d,1))
