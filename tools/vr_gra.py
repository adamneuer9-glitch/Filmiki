#!/usr/bin/env python3
"""Posty-gry Vintage Room: karuzela PRAWDZIWYCH zdjec rzeczy ze sklepu (bez zdjec pogladowych *-00, *-model, *-kostka).
Uzycie: VR_IMG=<folder z ID_nazwa.webp> python3 tools/vr_gra.py
Ceny ze strony vintageroom.pl (24.12.2026). Przed ponownym uzyciem sprawdz, czy rzecz jest i ile kosztuje."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.environ["VR_IMG"]; OUT = os.path.join(ROOT, "rolki/vintageroom/gra"); os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1440
F = lambda s: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", s)
ph = lambda n: ImageOps.exif_transpose(Image.open(os.path.join(IMG, n + ".webp"))).convert("RGB")
def cover(im, w, h, cy=0.5): return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(0.5, cy))
def label(im, lines, y, size=62, cx=485):
    """bialy dymek z czarnym tekstem, jak w edytorze TikToka; srodek w strefie bezpiecznej x 110-860"""
    d = ImageDraw.Draw(im); f = F(size); lh = int(size * 1.42)
    for i, t in enumerate(lines):
        w = d.textlength(t, font=f); assert w <= 750 - 44, (t, w)
        d.rounded_rectangle((cx - w/2 - 26, y + i*lh, cx + w/2 + 26, y + (i+1)*lh + 6), 18, fill="white")
    for i, t in enumerate(lines): d.text((cx, y + i*lh + lh/2 + 3), t, font=f, fill="black", anchor="mm")
def num(im, n, x, y, r=46):
    d = ImageDraw.Draw(im); d.ellipse((x-r, y-r, x+r, y+r), fill="white"); d.text((x, y), str(n), font=F(int(r*1.2)), fill="black", anchor="mm")
def grid(names, cols, rows, caps=None):
    im = Image.new("RGB", (W, H), "white"); g = 8; cw, ch = (W - g*(cols-1))//cols, (H - g*(rows-1))//rows
    for i, n in enumerate(names):
        x, y = (i % cols)*(cw+g), (i//cols)*(ch+g); im.paste(cover(ph(n), cw, ch), (x, y)); num(im, i+1, x+122, y+66)
        if caps:
            d = ImageDraw.Draw(im); f = F(44); w = d.textlength(caps[i], font=f)
            d.rounded_rectangle((x+182, y+32, x+182+w+36, y+100), 16, fill="white"); d.text((x+200, y+66), caps[i], font=f, fill="black", anchor="lm")
    return im
def one(n, lines, y=1000, k=None, size=62):
    im = cover(ph(n), W, H); label(im, lines, y, size)
    if k: num(im, k, 170, 130, 56)
    return im
def save(name, ims):
    for i, im in enumerate(ims, 1): im.save(os.path.join(OUT, f"{name}_{i}.jpg"), quality=93)
    print(name, len(ims))
# 1. wybierz jedno
A = [("153_rlm-01", "sweter, 179 zł", "XL"), ("145_car-01", "kurtka, 189 zł", "S"), ("151_rln-01", "bluza, 159 zł", "M"), ("144_rlk-01", "sweter, 199 zł", "XL")]
g = grid([a[0] for a in A], 2, 2); label(g, ["Masz 200 zł.", "Bierzesz tylko jedno."], 545, 60)
B = ["Polo Ralph Lauren", "Carhartt WIP", "Polo Ralph Lauren", "Polo Ralph Lauren"]
save("G1_masz_200", [g] + [one(a[0], [B[i], a[1], "rozmiar " + a[2]], 1060, i+1, 54) for i, a in enumerate(A)])
# 2. wyrzuc jeden
C = ["153_rlm-01", "158_rlb-00", "134_cable-5", "144_rlk-01", "148_rlb-01", "160_rlg-01"]
g = grid(C, 2, 3); label(g, ["6 swetrów.", "Jeden musisz wyrzucić."], 640, 58)
save("G2_wyrzuc_sweter", [g] + [one("158_rlb-01", ["Trudny wybór.", "Który numer leci?"], 1040)])
# 3. zgadnij cene
save("G3_zgadnij_cene", [one("162_ppi-01", ["Zgadnij, ile kosztuje", "ta kurtka"], 90), one("162_ppi-03", ["Peak Performance", "puchowa, rozmiar S"], 1040),
     one("162_ppi-05", ["Używana,", "stan bardzo dobry"], 1040), one("162_ppi-04", ["Masz już swoją", "liczbę?"], 1040), one("162_ppi-01", ["279 zł", "Było blisko?"], 90)])
# 4. ktora za 399
D = ["159_hag-01", "157_ppl-00", "161_ppp-01", "149_ppr-01"]; P = ["249 zł", "399 zł", "349 zł", "229 zł"]
g = grid(D, 2, 2); label(g, ["Jedna kosztuje 399 zł.", "Która?"], 545, 60)
save("G4_ktora_399", [g] + [one(n, [t], 1090, i+1) for i, (n, t) in enumerate(zip(D, ["Haglöfs", "Peak Performance", "Peak Performance", "Peak Performance"]))] + [grid(D, 2, 2, P)])
