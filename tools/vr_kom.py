#!/usr/bin/env python3
"""Zmyslone watki komentarzy (uklad jak u @vintageszafa.pl): ktos pisze, sklep oznacza postac, postac gasi jednym zdaniem.
Postacie sa wymyslone (Tata, Zima, Portfel), nigdy prawdziwe osoby. Wynik: jedno zdjecie 1080x1920, muzyke dobiera TikTok.
Zdjecia: rzeczy ze sklepu oraz kot (scikit-image "chelsea", CC0). Czcionka TikTok Sans (OFL).
Uzycie: python3 tools/vr_kom.py [K1]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = R + "/rolki/vintageroom/kom/"; I = O + "img/"
EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
WHITE, GREY, CYAN = (245, 243, 248), (172, 160, 180), (110, 214, 236)
def font(size, w):
    f = ImageFont.truetype(R + "/tools/fonts/TikTokSans.ttf", size)
    f.set_variation_by_axes([{b"Optical Size": min(36, size), b"Weight": w, b"Width": 100, b"Slant": 0}.get(a["name"], a["default"]) for a in f.get_variation_axes()]); return f
FN, FT, FM, FMB = font(38, 640), font(46, 440), font(33, 420), font(33, 640)
VR = "Vintage Room"
# (kto, tlo awatara, emoji, tekst, zdjecia, czas, polubienia)
J = {
 "K1_tata_kaloryfer": [("Kuba", "#3f7ad6", "🥶", "zimno mi w pokoju", [], "8 godz. temu", 38), (VR, "", "", "@Tata podkręć mu kaloryfer", [], "7 godz. temu", 112), ("Tata", "#5b6b3a", "👨", "to niech się ubierze", ["096"], "10 min temu", 87)],
 "K2_maz_jedna_kurtka": [("Ola", "#d65a8c", "💅", "mąż nie zauważył mojej nowej kurtki", [], "8 godz. temu", 61), (VR, "", "", "@Mąż ile ona ma kurtek?", [], "7 godz. temu", 140), ("Mąż", "#46546b", "👨", "jedną. czarną", ["116", "179", "196", "225"], "10 min temu", 95)],
 "K3_zima_sylwester": [("Bartek", "#c8792c", "🕺", "idę na sylwestra w samej bluzie, nie będzie zimno", [], "8 godz. temu", 44), (VR, "", "", "@Zima słyszysz go?", ["kot_cc0"], "7 godz. temu", 126), ("Zima", "#7fb9e6", "❄", "dla niego zrobię -15", [], "10 min temu", 103)],
 "K4_mama_sweter": [("Michał", "#6a55c2", "🧐", "gdzie jest mój ulubiony sweter", [], "8 godz. temu", 52), (VR, "", "", "@Mama mów prawdę", [], "7 godz. temu", 98), ("Mama", "#c2556a", "👩", "już nim umyłam podłogę", ["158"], "10 min temu", 79)],
 "K5_dziewczyna_bluza": [("Kacper", "#2f9c83", "😤", "ktoś mi zabrał nową bluzę", [], "8 godz. temu", 35), (VR, "", "", "@Twoja dziewczyna oddaj mu", [], "7 godz. temu", 117), ("Twoja dziewczyna", "#e08bb0", "👩", "to jest nasza bluza", ["134"], "10 min temu", 92)],
 "K6_portfel": [("Natalia", "#b5533c", "🙅", "w tym miesiącu już nic nie kupuję", [], "8 godz. temu", 47), (VR, "", "", "@Portfel wierzysz jej?", [], "7 godz. temu", 131), ("Portfel", "#6b4a35", "👛", "w poniedziałek też tak mówiła", ["116"], "10 min temu", 88)],
}
def emoji(e, s):
    g = Image.new("RGBA", (150, 140), (0, 0, 0, 0)); ImageDraw.Draw(g).text((0, 0), e, font=EMO, embedded_color=True); g = g.crop(g.getbbox()); g.thumbnail((s, s), Image.LANCZOS); return g
def avatar(kto, bg, e, s):
    k = s * 4
    if kto == VR: a = Image.open(R + "/rolki/vintageroom/profilowe/profil_A_monogram.jpg").convert("RGB").resize((k, k), Image.LANCZOS)
    else:
        a = Image.new("RGB", (k, k), bg); g = emoji(e, 136).resize((int(k*.66),)*2, Image.LANCZOS); a.paste(g, ((k-g.width)//2, (k-g.height)//2), g)
    m = Image.new("L", (k, k), 0); ImageDraw.Draw(m).ellipse((0, 0, k-1, k-1), fill=255); a.putalpha(m); return a.resize((s, s), Image.LANCZOS)
def zdjecie(ids, w):
    im = Image.new("RGB", (w, w), "#d9d4cc")
    if ids == ["kot_cc0"]:
        c = Image.open(I + "kot_cc0.png").convert("RGB"); h = c.height; im = c.crop((40, 0, 40 + h, h)).resize((w, w), Image.LANCZOS)
    else:
        n = 1 if len(ids) == 1 else 2; c = w // n
        for i, x in enumerate(ids):
            t = Image.open(I + x + ".png").convert("RGBA"); t.thumbnail((int(c*.88),)*2, Image.LANCZOS); im.paste(t, ((i % n)*c + (c-t.width)//2, (i//n)*c + (c-t.height)//2), t)
    m = Image.new("L", (w*4, w*4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w*4-1, w*4-1), 64, fill=255); im.putalpha(m.resize((w, w), Image.LANCZOS)); return im
def grad(w, h):
    a, b = (36, 24, 66), (72, 20, 34); g = Image.new("RGB", (1, h)); [g.putpixel((0, y), tuple(int(a[k] + (b[k]-a[k])*y/h) for k in range(3))) for y in range(h)]; return g.resize((w, h))
def serce(d, x, y):
    f = [(x+16, y+30), (x+3, y+17), (x+1, y+9), (x+5, y+3), (x+11, y+3), (x+16, y+8), (x+21, y+3), (x+27, y+3), (x+31, y+9), (x+29, y+17), (x+16, y+30)]
    d.line(f, fill=WHITE, width=3, joint="curve")
def linie(d, toks, wmax):
    out, x, sp = [[]], 0, d.textlength(" ", font=FT)
    for t in toks:
        w = d.textlength(t[0], font=FT)
        if x and x + w > wmax: out.append([]); x = 0
        out[-1].append((x, t)); x += w + sp
    return out
def panel(watek):
    IW = 270 if sum(bool(x[4]) for x in watek) > 1 else 380; im = grad(1080, 1700).convert("RGBA"); d = ImageDraw.Draw(im); y = 44
    for i, (kto, bg, e, txt, img, czas, lub) in enumerate(watek):
        s = 100 if i == 0 else 84; ax = 62 if i == 0 else 150; tx = ax + s + 26
        im.alpha_composite(avatar(kto, bg, e, s), (ax, y)); d.text((tx, y), kto, font=FN, fill=(206, 198, 212)); w = d.textlength(kto, font=FN)
        if kto == VR: d.text((tx + w + 12, y), "· Twórca", font=FN, fill=CYAN)
        elif i:
            cx, cy = tx + w + 30, y + 24; d.ellipse((cx-16, cy-16, cx+16, cy+16), fill=(32, 200, 226)); d.line([(cx-7, cy+1), (cx-2, cy+6), (cx+7, cy-5)], fill="white", width=4, joint="curve")
        y += 52; toks = [(t, WHITE) for t in txt.split()]
        if txt[0] == "@":
            n = len(watek[2][0].split()); toks = [(t, CYAN if k < n else WHITE) for k, (t, _) in enumerate(toks)]
        for ln in linie(d, toks, 860 - tx):
            for x, (t, c) in ln: d.text((tx + x, y), t, font=FT, fill=c)
            y += 58
        if img:
            z = zdjecie(img, IW); im.alpha_composite(z, (tx, y + 12)); y += IW + 22
        y += 12; d.text((tx, y), czas, font=FM, fill=GREY); d.text((tx + d.textlength(czas, font=FM) + 34, y), "Odpowiedz", font=FMB, fill=(214, 206, 220))
        serce(d, 764, y + 4); d.text((806, y), str(lub), font=FM, fill=GREY); y += 40 + 38
    return im.crop((0, 0, 1080, y + 4)).convert("RGB")
if __name__ == "__main__":
    for n, wt in J.items():
        if len(sys.argv) > 1 and sys.argv[1] not in n: continue
        p = panel(wt); y0 = max(230, (1920 - p.height)//2 - 110); assert y0 + p.height <= 1480, (n, y0 + p.height)
        bg = p.resize((1080, 1920)).filter(ImageFilter.GaussianBlur(95)); bg.paste(p, (0, y0)); bg.save(O + n + ".jpg", quality=94); print(n, p.height, y0)
