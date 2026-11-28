#!/usr/bin/env python3
"""28.11 wieczór, VintedTips: V6 (okazje z zagranicy: obce słowa-klucze), V7 (4 sposoby na sprawdzenie oryginału).
Użycie: reels_vt_zagranica_oryginal.py v6 v7  -> *_full.mp4 (pełny kadr z lektorem). Potem: finish.sh (safe zone + muzyka)."""
import os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, word_pop, find
from reels_2711 import dark_bg, RED, WHITE, GREY, PINK, TEAL, GREEN, VBG1, VBG2, check, fix
from reels_2811 import narrator, card

D = "/home/user/Filmiki/rolki/2811"
Z = "/home/user/Filmiki/rolki/zakupy"
_cache = {}


def zam(n, width=960):
    k = (n, width)
    if k not in _cache:
        im = Image.open(f"{Z}/zam_{n:02d}.png").convert("RGB")
        _cache[k] = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
    return _cache[k]


def paste_card(img, n, y, p=1.0, width=960, x=None):
    """Karta zamówienia wjeżdża z prawej (p 0..1)."""
    c = zam(n, width)
    x0 = (W - width) // 2 if x is None else x
    off = int((1 - ease(p)) * (W - x0))
    if p <= 0:
        return
    shadow = Image.new("RGB", (c.width + 8, c.height + 8), (8, 8, 10))
    img.paste(shadow, (x0 + off - 4, y - 4))
    img.paste(c, (x0 + off, y))


# ======================= V6: okazje z zagranicy =======================
def v6():
    a = f"{D}/v6_zagranica.mp3"
    ws = fix(anim.words(a), {14: "Wpisz:", 15: "Jakke.", 26: "Striukę."})
    dur = ws[-1][2] + 0.4
    t_za, t_nie = ws[8][1], ws[10][1]
    tk = [ws[15][1], ws[20][1], ws[23][1], ws[26][1]]
    t_mn, t_pam, t_por, t_obs = ws[29][1], ws[42][1], ws[48][1], ws[54][1]
    bg = dark_bg(VBG1, VBG2)
    rows = [("JAKKE", "po norwesku", "87 zł", 27), ("TAKKI", "po fińsku", "76 zł", 14),
            ("BUNDA", "po czesku", "103 zł", 52), ("STRIUKĖ", "po litewsku", "86 zł", 6)]
    stream = [14, 27, 52, 6, 31, 33, 29, 40, 36, 44, 18, 15]

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        if t < t_nie:
            k = ease(t / 0.3)
            text(d, (W // 2, 230), "THE NORTH FACE", int(92 * (0.75 + 0.25 * k)), WHITE, stroke=4)
            paste_card(img, 14, 330, p=(t - 0.2) / 0.35)
            if t >= ws[6][1]:
                kk = ease((t - ws[6][1]) / 0.25)
                text(d, (W // 2, 700), "76 ZŁ", int(150 * (0.7 + 0.3 * kk)), PINK, stroke=6)
            if t >= t_za:
                kk = ease((t - t_za) / 0.25)
                text(d, (W // 2, 860), "Z ZAGRANICY", int(78 * (0.75 + 0.25 * kk)), WHITE, stroke=4)
        elif t < tk[0]:
            kk = ease((t - t_nie) / 0.25)
            d.rounded_rectangle([90, 320, W - 90, 440], radius=60, fill=(245, 245, 245))
            text(d, (W // 2, 380), "kurtka north face", 54, (25, 25, 25))
            d.line([(150, 380), (W - 150, 380)], fill=RED, width=10)
            text(d, (W // 2, 600), "NIE SZUKAJ", int(100 * (0.75 + 0.25 * kk)), RED, stroke=5)
            text(d, (W // 2, 730), "PO POLSKU", int(100 * (0.75 + 0.25 * kk)), WHITE, stroke=5)
        elif t < t_mn:
            text(d, (W // 2, 200), "WPISZ ZAMIAST TEGO:", 56, PINK)
            for i, (wd, lang, price, n) in enumerate(rows):
                if t >= tk[i]:
                    p = ease((t - tk[i]) / 0.25)
                    y = 265 + i * 175
                    d.rounded_rectangle([90, y, 90 + int((W - 180) * p), y + 155], radius=34, fill=(34, 38, 44))
                    if p > 0.9:
                        text(d, (130, y + 58), wd, 62, WHITE, anchor="lm")
                        text(d, (130, y + 120), lang, 32, (170, 170, 170), anchor="lm", bold=True)
                        d.rounded_rectangle([700, y + 33, 990, y + 123], radius=45, fill=TEAL)
                        text(d, (845, y + 78), price, 44, WHITE)
            if t >= tk[3] + 1.2:
                text(d, (W // 2, 1000), "moje prawdziwe zakupy", 36, (170, 170, 170), bold=True)
        elif t < t_pam:
            kk = ease((t - t_mn) / 0.25)
            text(d, (W // 2, 215), "MNIEJ KONKURENCJI", int(72 * (0.8 + 0.2 * kk)), WHITE, stroke=3)
            text(d, (W // 2, 300), "NIŻSZE CENY", int(72 * (0.8 + 0.2 * kk)), PINK, stroke=3)
            base = int((t - t_mn) / 0.9)
            for j in range(3):
                paste_card(img, stream[(base + j) % len(stream)], 370 + j * 190, p=1.0, width=740)
        elif t < t_por:
            kk = ease((t - t_pam) / 0.25)
            text(d, (W // 2, 260), "PAMIĘTAJ", int(100 * (0.75 + 0.25 * kk)), WHITE, stroke=4)
            for i, (lab, tt) in enumerate([("KOSZT WYSYŁKI", ws[44][1]), ("SPRAWDŹ ORYGINALNOŚĆ", ws[46][1])]):
                if t >= tt:
                    p = ease((t - tt) / 0.25)
                    y = 380 + i * 190
                    d.rounded_rectangle([90, y, 90 + int((W - 180) * p), y + 150], radius=34, fill=(34, 38, 44))
                    if p > 0.9:
                        d.ellipse([120, y + 35, 200, y + 115], fill=GREEN)
                        check(d, 160, y + 76, 1.1, (20, 20, 20))
                        text(d, (230, y + 75), lab, 44, WHITE, anchor="lm")
        elif t < t_obs:
            kk = ease((t - t_por) / 0.25)
            text(d, (W // 2, 280), "KUPOWANIE OKAZJI", int(92 * (0.75 + 0.25 * kk)), WHITE, stroke=4)
            text(d, (W // 2, 440), "PORADNIK W BIO", int(110 * (0.75 + 0.25 * kk)), PINK, stroke=5)
            d.rounded_rectangle([170, 570, 910, 680], radius=55, fill=(245, 245, 245))
            text(d, (W // 2, 625), "linktr.ee/vintedTips", 54, (25, 25, 25))
        else:
            kk = ease((t - t_obs) / 0.25)
            text(d, (W // 2, 380), "OBSERWUJ", int(150 * (0.7 + 0.3 * kk)), PINK, stroke=6)
            text(d, (W // 2, 540), "więcej okazji codziennie", 54, WHITE)
        word_pop(img, ws, t, 1030, PINK, size=116)
        narrator(img, t, r)
        return img
    anim.render(dur, draw, a, f"{D}/V6_okazje_zagranica_full.mp4")


# ======================= V7: oryginał czy podróbka =======================
def v7():
    a = f"{D}/v7_oryginal.mp3"
    ws = fix(anim.words(a), {0: "Luksusowa", 5: "Oryginał", 26: "Oryginał", 43: "dobra"})
    dur = ws[-1][2] + 0.4
    tm = [ws[11][1], ws[20][1], ws[32][1], ws[41][1]]
    t_zap, t_obs = ws[47][1], ws[51][1]
    t_or = ws[5][1]
    bg = dark_bg(VBG1, VBG2)
    items = [("Metka w środku", "równe szwy, kod produktu"), ("Kod w Google", "oryginał ma zdjęcia i opis"),
             ("Zdjęcie metki z bliska", "odmawia? uciekaj"), ("Zbyt dobra cena", "najczęściej podróbka")]

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        if t < tm[0]:
            kk = ease(t / 0.3)
            text(d, (W // 2, 215), "LUKSUSOWE MARKI", int(78 * (0.75 + 0.25 * kk)), WHITE, stroke=4)
            text(d, (W // 2, 305), "ZA 200 ZŁ", int(96 * (0.75 + 0.25 * kk)), PINK, stroke=5)
            for j, n in enumerate([21, 11]):
                paste_card(img, n, 420 + j * 190, p=(t - 0.3 - j * 0.25) / 0.3, width=860)
            if t >= t_or:
                k2 = ease((t - t_or) / 0.25)
                text(d, (W // 2, 880), "ORYGINAŁ CZY PODRÓBKA?", int(58 * (0.8 + 0.2 * k2)), RED, stroke=3)
        elif t < t_zap:
            text(d, (W // 2, 200), "SPRAWDŹ ZANIM KUPISZ:", 56, PINK)
            for k, (ti, su) in enumerate(items):
                if t >= tm[k]:
                    card(d, 270 + k * 180, str(k + 1), ti, su, p=ease((t - tm[k]) / 0.25), numcol=PINK if k < 3 else RED)
        elif t < t_obs:
            kk = ease((t - t_zap) / 0.25)
            text(d, (W // 2, 380), "ZAPISZ", int(170 * (0.7 + 0.3 * kk)), PINK, stroke=6)
            text(d, (W // 2, 560), "żeby nie wpaść", 60, WHITE)
        else:
            kk = ease((t - t_obs) / 0.25)
            text(d, (W // 2, 380), "OBSERWUJ", int(150 * (0.7 + 0.3 * kk)), PINK, stroke=6)
            text(d, (W // 2, 540), "po więcej o Vinted", 54, WHITE)
        word_pop(img, ws, t, 1030, PINK, size=116)
        narrator(img, t, r)
        return img
    anim.render(dur, draw, a, f"{D}/V7_oryginal_czy_podrobka_full.mp4")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
