#!/usr/bin/env python3
"""Memy Vintage Room na gotowych klipach z rolki/1312_postacie: wycina sam klip (bez starego napisu),
doklada nowy napis w stylu TikToka, zostawia dzwiek klipu, dodaje 1 s stopklatki na koncu."""
import os, sys, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "rolki/1312_postacie"); OUT = os.path.join(ROOT, "rolki/vintageroom")
# wlasny styl napisow Vintage Room: butelkowa zielen, kremowe wersaliki (Anton), wyroznienie na zloto
from PIL import ImageFilter
EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
GREEN, CREAM, GOLD = (24, 66, 48), (246, 238, 220), (226, 186, 96)
def is_emo(ch): return ord(ch) > 0x2600 and ch not in "\u201e\u201d"
def draw_line(line, F, size):
    pieces = []
    for k, part in enumerate(line.split("*")):
        buf = ""
        for ch in part:
            if is_emo(ch):
                if buf: pieces.append(("t", buf, k % 2)); buf = ""
                pieces.append(("e", ch, 0))
            else: buf += ch
        if buf: pieces.append(("t", buf, k % 2))
    d0 = ImageDraw.Draw(Image.new("RGB", (1, 1))); es = int(size * 0.95)
    W = sum(d0.textlength(t.upper(), font=F) if k == "t" else es + 8 for k, t, _ in pieces)
    padx, h = 28, int(size * 1.5)
    im = Image.new("RGBA", (int(W) + 2 * padx, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, h - 1], radius=10, fill=GREEN + (255,), outline=GOLD + (255,), width=3)
    x = padx
    for k, t, hl in pieces:
        if k == "t":
            d.text((x, h // 2 + 2), t.upper(), font=F, fill=GOLD if hl else CREAM, anchor="lm"); x += d.textlength(t.upper(), font=F)
        else:
            e = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(e).text((0, 0), t, font=EMO, embedded_color=True)
            e = e.crop(e.getbbox()).resize((es, es)); im.alpha_composite(e, (int(x) + 4, (h - es) // 2)); x += es + 8
    return im
def cap_png(lines, path):
    size = 66; mk = lambda: ImageFont.truetype(os.path.join(ROOT, "tools/fonts/Anton-PL.ttf"), size)
    ims = [draw_line(l, mk(), size) for l in lines]
    while max(i.width for i in ims) > 980 and size > 40:
        size -= 3; ims = [draw_line(l, mk(), size) for l in lines]
    gap = 10; H = sum(i.height for i in ims) + gap * (len(ims) - 1)
    im = Image.new("RGBA", (1080, H + 30), (0, 0, 0, 0)); y = 0
    for i in ims: im.alpha_composite(i, ((1080 - i.width) // 2, y)); y += i.height + gap
    im.save(path); return H
CAP_Y = 330
JOBS = [
 ("VR66_pudzian_skora", "M09_pudzian_tanio_skory_nie_sprzedam", ["Klient: *20 zł* za skórzaną", "kurtkę i biorę od ręki 🤝", "Ja:"]),
 ("VR67_najman_statystyki", "M03_najman_tu_nikogo_nie_ma", ["Ja: mam *sklep internetowy* 😎", "Mój sklep o 3 w nocy:"]),
 ("VR68_adamek_kolacja", "M11_adamek_chleb_z_szynka_jest", ["Ona: zabierzesz mnie *na kolację?* 🥺", "Ja po zakupach na vintageroom.pl:"]),
 ("VR69_materna_czynsz", "M13_materna_zajebiste_pytanie", ["Mama: a z czego zapłacisz *czynsz,*", "jak kupiłeś trzy kurtki? 🤨", "Ja:"]),
 ("VR70_boxdel_prezent", "M14_boxdel_oczywiscie_ze_tak", ["Ona: serio wydałeś kasę na *mój prezent*", "na sweter dla siebie? 😡", "Ja:"]),
 ("VR71_materna_salon", "M15_materna_boli_mnie_wszystko", ["Ja, jak zobaczę cenę *nowej*", "kurtki North Face w salonie 💸"]),
 ("VR72_simlat_po_bracie", "M18_simlat_godnosc_mi_nie_pozwala", ["Mama: weź kurtkę *po bracie,* za darmo", "Ja, co kupuję używane *od obcych:*"]),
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
# klipy z rozmytym tlem (rolki/1512_memy4, rolki/1312_memy3): klip ma 1080x810, gora podana recznie
A, B = "rolki/1512_memy4", "rolki/1312_memy3"
JOBS += [
 ("VR73_stanowski_wycena", "R_14_stanowski_warte_6_milionow", ["Kolega: wystawiłeś sweter", "po dziadku *za 20 zł?* 😂", "Ja:"], A, 548),
 ("VR74_ferdek_ostatnia_paczka", "R_16_kiepscy_wodki_do_ust_nie_wezme", ["Ja do niej po *piątej paczce*", "z vintageroom.pl w tym miesiącu 📦"], A, 548),
 ("VR75_pazdzioch_brat", "R_18_kiepscy_pazdzioch_wszystko_powiem", ["Młodszy brat, jak zobaczył,", "że kurier *znowu* przyniósł mi paczkę 👀"], A, 548),
 ("VR76_boczek_wyciag", "R_17_kiepscy_boczek_jest_pan_aresztowany", ["Ona, jak zobaczyła *wyciąg z konta*", "po dostawie na vintageroom.pl 🚨"], B, 602),
 ("VR77_halinka_nie_mam_kasy", "R_19_kiepscy_koperta_jakie_400", ["Ja: nie mam kasy, *nie idę* na miasto 😔", "Ona, co widziała moją nową kurtkę:"], B, 640),
 ("VR78_fame_pacha_pacha", "R_fame01_normalny_dzien_w_biurze", ["Ja o *3 w nocy,* jak mierzę", "czterdziesty sweter *pacha–pacha* 📏"], B, 576),
 ("VR79_fame_ile_za_kurtke", "R_13_fame_tylko_po_milion", ["Klient: ile chcesz", "za tę *kurtkę North Face?* 🤔", "Ja:"], A, 576),
 ("VR80_fame_jedna_sztuka", "R_11_fame_no_to_sie_poplacz", ["Klient: czemu jest *tylko jedna sztuka*", "i akurat nie w moim rozmiarze 😤", "Ja:"], A, 494),
 ("VR81_sejm_oddam_kase", "R_06b_holownia_spor_3_tygodnie", ["Ona: kiedy oddasz mi kasę,", "którą pożyczyłeś *na kurtkę?* 🙄", "Ja:"], A, 504),
]
sel = sys.argv[1] if len(sys.argv) > 1 else ""
for job in JOBS:
    name, src, caps = job[:3]
    if sel not in name: continue
    sp = os.path.join(ROOT, job[3], src + ".mp4") if len(job) > 3 else os.path.join(SRC, src + ".mp4")
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", sp], capture_output=True, text=True).stdout)
    x, y, w, h = (0, job[4] + 4, 1080, 800) if len(job) > 3 else clip_box(sp, d); cp = tempfile.mktemp(suffix=".png"); ch = cap_png(caps, cp); top = CAP_Y + ch + 28
    wm = tempfile.mktemp(suffix=".png"); im = Image.new("RGBA", (1080, 60), (0, 0, 0, 0)); F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 34)
    dr = ImageDraw.Draw(im); t = "vintageroom.pl"; dr.text(((1080 - dr.textlength(t, font=F)) / 2, 8), t, font=F, fill=(255, 255, 255, 170)); im.save(wm)
    tot = d + 1.0
    fc = (f"color=black:s=1080x1920:r=30:d={tot}[bg];[0:v]crop={w}:{h}:{x}:{y},tpad=stop_mode=clone:stop_duration=1,setsar=1[v];"
          f"[bg][v]overlay={(1080 - w) // 2}:{top}[b];[b][1:v]overlay=0:{CAP_Y}[c];[c][2:v]overlay=0:{top + h + 24}[o];[0:a]apad=pad_dur=1[a]")
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sp, "-loop", "1", "-i", cp, "-loop", "1", "-i", wm, "-filter_complex", fc, "-map", "[o]", "-map", "[a]",
                    "-t", f"{tot:.2f}", "-r", "30", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    print(out, round(tot, 1), (x, y, w, h), top + h)
