#!/usr/bin/env python3
"""Vintage Room: karuzele z prawdziwymi zdjeciami rzeczy ze sklepu (cena, rozmiar, kod) i watki ze zmyslonymi nickami, bez prawdziwych osob.
Zdjecia pobrane z vintageroom.pl. Uzycie: python tools/vr_oferta.py <katalog ze zdjeciami <id>_<nazwa>.webp>"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = R + "/rolki/vintageroom/oferta/"; S = sys.argv[1] + "/"
os.makedirs(O, exist_ok=True)
BG, INK, SUB, RED = "#efe8dc", "#1d1916", "#6b6157", "#a3281f"
def font(size, w):
    f = ImageFont.truetype(R + "/tools/fonts/TikTokSans.ttf", size)
    f.set_variation_by_axes([{b"Optical Size": min(36, size), b"Weight": w, b"Width": 100, b"Slant": 0}.get(a["name"], a["default"]) for a in f.get_variation_axes()]); return f
# id: (nazwa, rozmiar, cena, zdjecia: przod, reszta)
T = {
 143: ("Polo Ralph Lauren half zip", "S · 64 × 51 cm", 159, ["polo-01", "polo-02"]),
 144: ("Polo Ralph Lauren kremowy", "XL · 70 × 63 cm", 199, ["rlk-01", "rlk-02-logo"]),
 145: ("Carhartt WIP Milner, 50% wełna", "S · 75 × 54 cm", 189, ["car-01", "car-08", "car-02"]),
 142: ("Lacoste Sport", "XXL · 70 × 59 cm", 149, ["lac-01", "lac-02"]),
 147: ("Peak Performance puchowa, damska", "S · 61 × 47 cm", 249, ["pp-01", "pp-02", "pp-03"]),
 148: ("Polo Ralph Lauren czarny", "M · 65 × 54 cm", 189, ["rlb-01", "rlb-02"]),
 149: ("Peak Performance Argon Light, damska", "XL · 69 × 56 cm", 229, ["ppr-01", "ppr-02", "ppr-03"]),
 150: ("Polo Ralph Lauren szara", "XL · 67 × 63 cm", 169, ["rlh-01", "rlh-02"]),
 151: ("Polo Ralph Lauren granatowa", "M · 62 × 58 cm", 159, ["rln-01", "rln-02"]),
 153: ("Polo Ralph Lauren miętowy", "XL · 61 × 60 cm", 179, ["rlm-01", "rlm-02"]),
 157: ("Peak Performance Frost Down, damska", "S · 64 × 47 cm", 399, ["ppl-00", "ppl-01", "ppl-02"]),
 158: ("Polo Ralph Lauren niebieski", "M · 62 × 53 cm", 199, ["rlb-00", "rlb-01"]),
 159: ("Haglöfs Särna Mimic Hood, męska", "L", 249, ["hag-01", "hag-02", "hag-03"]),
 160: ("Polo Ralph Lauren jasnoszary", "L (14–16 lat), jak XS/S", 129, ["rlg-01", "rlg-02"]),
 161: ("Peak Performance parka, damska", "S", 349, ["ppp-01", "ppp-02", "ppp-03"]),
 162: ("Peak Performance Ice Down, puchowa", "S", 279, ["ppi-01", "ppi-02", "ppi-03"]),
}
def zl(x): return f"{x:.2f}".replace(".", ",").replace(",00", "") + "\u00a0zł"
def zdj(i, n, w, h):
    im = ImageOps.fit(ImageOps.exif_transpose(Image.open(f"{S}{i}_{n}.webp")).convert("RGB"), (w, h), Image.LANCZOS)
    m = Image.new("L", (w*2, h*2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w*2-1, h*2-1), 56, fill=255); im.putalpha(m.resize((w, h))); return im
def lam(d, t, f, w):
    out = [""]
    for x in t.split(" "):
        if out[-1] and d.textlength(out[-1] + " " + x, font=f) > w: out.append(x)
        else: out[-1] = (out[-1] + " " + x).strip()
    return out
def baza(tyt):
    tyt = tyt.replace(" zł", "\u00a0zł")
    im = Image.new("RGBA", (1080, 1920), BG); d = ImageDraw.Draw(im)
    s = 76
    while len(lam(d, tyt, font(s, 760), 860)) > 2: s -= 4
    L = lam(d, tyt, font(s, 760), 860); y = 245 + (2 - len(L)) * 40
    for l in L: d.text((110, y), l, font=font(s, 760), fill=INK); y += int(s * 1.14)
    return im, d
def cena(im, x, y, t, s=58):
    d = ImageDraw.Draw(im); f = font(s, 800); w = d.textlength(t, font=f); d.rounded_rectangle((x, y, x + w + 52, y + s + 34), 24, fill=RED); d.text((x + 26, y + 10), t, font=f, fill="white")
def zapisz(im, n): im.convert("RGB").save(O + n + ".jpg", quality=92); print(n)
def pozycja(n, i, foto, tyt=None):
    nm, r, c, _ = T[i]; im, d = baza(tyt or nm)
    im.alpha_composite(zdj(i, foto, 780, 1000), (110, 440)); d = ImageDraw.Draw(im)
    cena(im, 134, 1320, zl(c)); d.text((110, 1462), f"Rozmiar {r}", font=font(42, 620), fill=INK); zapisz(im, n)
def koniec(n, i=None):
    im, d = baza("Jedna sztuka. Kto pierwszy, ten ma."); y = 520
    if i: d.text((110, y), f"{zl(T[i][2])} − 10% = {zl(T[i][2]*.9)}", font=font(56, 800), fill=RED); y += 130
    for a, b in [("Gdzie", "vintageroom.pl, link w bio"), ("Kod", "TIKTOK10, −10%"), ("Gdzie wpisać", "przy wyborze dostawy"), ("Dostawa", "Paczkomat, 14,99 zł"), ("Nie pasuje?", "14 dni na zwrot")]:
        d.text((110, y), a, font=font(38, 520), fill=SUB); d.text((110, y + 48), b, font=font(54, 700), fill=INK); y += 160
    zapisz(im, n)
def jedna(n, i, tyt):
    f = T[i][3]; pozycja(n + "_1", i, f[0], tyt)
    for k, x in enumerate(f[1:], 2): pozycja(f"{n}_{k}", i, x)
    koniec(f"{n}_{len(f)+1}", i)
def kilka(n, ids, tyt):
    im, d = baza(tyt); w, h = (385, 480)
    for k, i in enumerate(ids[:4]):
        x, y = 110 + (k % 2) * (w + 10), 440 + (k // 2) * (h + 10); im.alpha_composite(zdj(i, T[i][3][0], 780 if len(ids) == 3 and k == 2 else w, h), (x, y)); cena(im, x + 16, y + h - 84, zl(T[i][2]), 38)
    zapisz(im, n + "_1")
    for k, i in enumerate(ids, 2): pozycja(f"{n}_{k}", i, T[i][3][0])
    koniec(f"{n}_{len(ids)+2}")
# watki: zmyslone nicki, awatar = litera
VR = "Vintage Room"; WHITE, GREY, CYAN = (245, 243, 248), (172, 160, 180), (110, 214, 236)
W = {
 "W1_nowa": [("ola.kw", "#b0567f", "on: ta kurtka jest nowa?", "8 godz. temu", 61), (VR, "", "i co mówisz?", "7 godz. temu", 88), ("ola.kw", "#b0567f", "że stara", "6 godz. temu", 140), (VR, "", "technicznie prawda", "10 min temu", 212)],
 "W2_polar": [("bartek_rn", "#3f6ea8", "postanowienie na 2027: nie kupuję ubrań", "8 godz. temu", 54), (VR, "", "jest 5 stycznia", "7 godz. temu", 97), ("bartek_rn", "#3f6ea8", "to był polar", "6 godz. temu", 131), (VR, "", "a, to co innego", "10 min temu", 176)],
 "W3_wyplata": [("kasia.zet", "#8a5bb5", "przyszła wypłata", "8 godz. temu", 72), (VR, "", "gratulacje!", "7 godz. temu", 90), ("kasia.zet", "#8a5bb5", "już poszła", "7 godz. temu", 233)],
 "W4_paczka": [("pawel.mk", "#4b8060", "narzeczona znalazła paczkę. powiedziałem, że to sąsiada", "8 godz. temu", 66), (VR, "", "uwierzyła?", "7 godz. temu", 91), ("pawel.mk", "#4b8060", "zaniosła mu", "10 min temu", 318)],
 "W5_premia": [("ania_wro", "#b8743a", "szef: w tym roku zamiast premii pizza", "8 godz. temu", 83), (VR, "", "chociaż dobra?", "7 godz. temu", 79), ("ania_wro", "#b8743a", "zrzutka po 20 zł", "10 min temu", 264)],
 "W6_ogrzewanie": [("zuzka.p", "#4a8f95", "od ilu stopni nosi się puchówkę?", "8 godz. temu", 58), (VR, "", "na dworze?", "7 godz. temu", 84), ("zuzka.p", "#4a8f95", "w salonie", "6 godz. temu", 197), (VR, "", "przyszedł rachunek za ogrzewanie?", "10 min temu", 241)],
 "W7_dieta": [("tomek_gd", "#a34d45", "macie to w L?", "8 godz. temu", 49), (VR, "", "jest M", "7 godz. temu", 70), ("tomek_gd", "#a34d45", "dobra, od jutra dieta", "6 godz. temu", 152), (VR, "", "od którego jutra?", "10 min temu", 228)],
}
def awatar(kto, bg, s):
    k = s * 4; a = Image.new("RGB", (k, k), bg or "#efe8dc"); f = font(int(k * .46), 700); ImageDraw.Draw(a).text((k/2, k/2), "VR" if kto == VR else kto[0].upper(), font=f, fill="white" if bg else INK, anchor="mm")
    m = Image.new("L", (k, k), 0); ImageDraw.Draw(m).ellipse((0, 0, k-1, k-1), fill=255); a.putalpha(m); return a.resize((s, s), Image.LANCZOS)
def watek(n, wt):
    a, b = (36, 24, 66), (72, 20, 34); g = Image.new("RGB", (1, 1920)); [g.putpixel((0, y), tuple(int(a[k] + (b[k]-a[k])*y/1920) for k in range(3))) for y in range(1920)]
    im = g.resize((1080, 1920)).convert("RGBA"); d = ImageDraw.Draw(im); FT = font(54, 460); H = 0
    U = []
    for i, x in enumerate(wt):
        tx = 110 + (104 if i == 0 else 180) + 26; L = lam(d, x[2], FT, 860 - tx); U.append((tx, L)); H += 56 + 66 * len(L) + 100
    y = max(300, 830 - H // 2)
    for i, ((kto, bg, _, czas, lub), (tx, L)) in enumerate(zip(wt, U)):
        s = 104 if i == 0 else 92; im.alpha_composite(awatar(kto, bg, s), (tx - 26 - s, y)); d.text((tx, y), kto, font=font(38, 640), fill=(206, 198, 212))
        if kto == VR: d.text((tx + d.textlength(kto, font=font(38, 640)) + 12, y), "· Twórca", font=font(38, 640), fill=CYAN)
        y += 56
        for l in L: d.text((tx, y), l, font=FT, fill=WHITE); y += 66
        y += 8; d.text((tx, y), czas, font=font(33, 420), fill=GREY); y += 92
    assert y < 1470, (n, y); zapisz(im, n)
if __name__ == "__main__":
    kilka("P01_swetry", [148, 158, 153, 144, 143], "5 swetrów Polo Ralph Lauren do 199 zł")
    jedna("P02_czarna", 147, "Puchówka Peak Performance za 249 zł")
    jedna("P03_haglofs", 159, "Haglöfs, męska L, za 249 zł")
    kilka("P04_kurtki", [162, 147, 149, 157, 161], "Która kurtka na mróz?")
    kilka("P05_bluzy", [150, 151, 142], "Bluzy z kapturem od 149 zł")
    jedna("P06_carhartt", 145, "Carhartt WIP z wełną za 189 zł")
    jedna("P07_parka", 161, "Parka na zimę za 349 zł")
    kilka("P08_do160", [143, 151, 142, 160], "Ralph Lauren i Lacoste do 159 zł")
    jedna("P09_liliowa", 157, "Liliowa puchówka. Jedyna taka u nas")
    jedna("P10_srebrna", 162, "Srebrna puchówka za 279 zł: tak czy nie?")
    jedna("P11_bordo", 149, "Bordowa kurtka, damska XL, 229 zł")
    kilka("P12_warkocz", [148, 153, 158, 144], "Czarny, miętowy, niebieski czy kremowy?")
    for n, wt in W.items(): watek(n, wt)
