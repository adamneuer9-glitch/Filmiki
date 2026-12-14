#!/usr/bin/env python3
"""Memy Vintage Room na gotowych klipach z rolki/1312_postacie: wycina sam klip (bez starego napisu),
doklada nowy napis w stylu TikToka, zostawia dzwiek klipu, dodaje 1 s stopklatki na koncu."""
import os, sys, subprocess, tempfile, importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "rolki/1312_postacie"); OUT = os.path.join(ROOT, "rolki/vintageroom")
# funkcje napisow z memy_postacie_1312.py (bez uruchamiania jego zadan)
code = open(os.path.join(ROOT, "tools/memy_postacie_1312.py")).read()
code = code[code.index("from PIL import ImageFont, ImageFilter"):code.index("ESR_W =")]
sys.path.insert(0, os.path.join(ROOT, "tools")); from anim import font
ns = dict(font=font, Image=Image, ImageDraw=ImageDraw); exec(code, ns); cap_png = ns["cap_png"]
CAP_Y = 330
JOBS = [
 ("VR59_pudzian_pol_ceny", "M09_pudzian_tanio_skory_nie_sprzedam", ["Klient: dasz tę kurtkę", "*za pół ceny?* 🥺", "Ja:"]),
 ("VR60_najman_sweter", "M03_najman_tu_nikogo_nie_ma", ["pov: wracasz po sweter,", "nad którym myślałeś *3 dni* 😭"]),
 ("VR61_adamek_mama", "M11_adamek_chleb_z_szynka_jest", ["Mama: co ty jesz, jak wszystko", "wydajesz *na ubrania?* 🤨", "Ja:"]),
 ("VR62_materna_czwarta", "M13_materna_zajebiste_pytanie", ["Dziewczyna: po co ci", "*czwarta kurtka* North Face? 🤨", "Ja:"]),
 ("VR63_boxdel_znowu", "M14_boxdel_oczywiscie_ze_tak", ["Kolega: znowu coś kupiłeś", "na *vintageroom.pl?* 😳", "Ja:"]),
 ("VR64_materna_portfel", "M15_materna_boli_mnie_wszystko", ["Mój portfel po *nowej dostawie*", "na vintageroom.pl 💸"]),
 ("VR65_simlat_galeria", "M18_simlat_godnosc_mi_nie_pozwala", ["Kolega: kup nową w galerii", "*za pełną cenę* 🤡", "Ja:"]),
]
def clip_box(path, d):
    tmp = tempfile.mktemp(suffix=".png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(d / 2), "-i", path, "-frames:v", "1", tmp], check=True)
    a = np.asarray(Image.open(tmp).convert("L")).astype(int)
    white = (a > 245).mean(axis=1); ok = (a.mean(axis=1) > 10) & (white < 0.08)
    best = (0, 0); s = None
    for y, v in enumerate(list(ok) + [False]):
        if v and s is None: s = y
        if not v and s is not None:
            if y - s > best[1] - best[0]: best = (s, y)
            s = None
    y0, y1 = best; cols = a[y0:y1].mean(axis=0) > 10; xs = np.where(cols)[0]
    x0, x1 = int(xs.min()), int(xs.max()) + 1
    return x0, y0 + 2, (x1 - x0) // 2 * 2, (y1 - y0 - 4) // 2 * 2
sel = sys.argv[1] if len(sys.argv) > 1 else ""
for name, src, caps in JOBS:
    if sel not in name: continue
    sp = os.path.join(SRC, src + ".mp4")
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", sp], capture_output=True, text=True).stdout)
    x, y, w, h = clip_box(sp, d); cp = tempfile.mktemp(suffix=".png"); ch = cap_png(caps, cp); top = CAP_Y + ch + 28
    wm = tempfile.mktemp(suffix=".png"); im = Image.new("RGBA", (1080, 60), (0, 0, 0, 0)); F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 34)
    dr = ImageDraw.Draw(im); t = "vintageroom.pl"; dr.text(((1080 - dr.textlength(t, font=F)) / 2, 8), t, font=F, fill=(255, 255, 255, 170)); im.save(wm)
    tot = d + 1.0
    fc = (f"color=black:s=1080x1920:r=30:d={tot}[bg];[0:v]crop={w}:{h}:{x}:{y},tpad=stop_mode=clone:stop_duration=1,setsar=1[v];"
          f"[bg][v]overlay={(1080 - w) // 2}:{top}[b];[b][1:v]overlay=0:{CAP_Y}[c];[c][2:v]overlay=0:{top + h + 24}[o];[0:a]apad=pad_dur=1[a]")
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sp, "-loop", "1", "-i", cp, "-loop", "1", "-i", wm, "-filter_complex", fc, "-map", "[o]", "-map", "[a]",
                    "-t", f"{tot:.2f}", "-r", "30", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    print(out, round(tot, 1), (x, y, w, h), top + h)
