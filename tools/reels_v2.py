#!/usr/bin/env python3
"""VintedTips montaż v2 (od 4.12), po analizie retencji (połowa widzów odpadała w 2–3 s):
- pełny ekran 1080x1920 BEZ pomniejszania i czarnej ramki (treść w strefie bezpiecznej x 70–960, y 200–1450),
- duże zdjęcie produktu wycięte z karty zamówienia + cena-naklejka, nagłówek marka+cena w 1. klatce,
- karta zamówienia pod zdjęciem jako dowód, bez rysunkowego narratora, pasek postępu u góry,
- nowe zdjęcie co 2–4 s, rolka ≤ 18 s. Rolki 4.12: r1 ranking North Face, r2 warianty zapisu marek, r3 'którą bierzesz 1/2/3'.
Użycie: reels_v2.py r1 r2 r3"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, word_pop
from reels_2711 import dark_bg, VBG1, VBG2, PINK, WHITE, GREY, TEAL
from reels_0212v import lead_outro
from reels_0212p import goal_outro

Z = "/home/user/Filmiki/rolki/zakupy"
D = "/home/user/Filmiki/rolki/0412"
CX = 520  # środek treści lekko w lewo (prawa strona = przyciski TikToka)
_ph, _cd = {}, {}


def photo(n, h=620):
    k = (n, h)
    if k not in _ph:
        im = Image.open(f"{Z}/zam_{n:02d}.png").convert("RGB")
        th = im.crop((48, 47, 192, 205))  # miniatura bez znaczka „zrealizowane”
        w = int(th.width * h / th.height)
        th = th.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=120, threshold=2))
        mask = Image.new("L", th.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=34, fill=255)
        _ph[k] = (th, mask)
    return _ph[k]


def card(n, width=840):
    k = (n, width)
    if k not in _cd:
        im = Image.open(f"{Z}/zam_{n:02d}.png").convert("RGB")
        _cd[k] = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
    return _cd[k]


def put_photo(img, n, t, t0, cy=740, h=580):
    th, mask = photo(n, h)
    z = 1.0 + 0.05 * min(1, max(0, t - t0) / 3.0)  # powolny najazd
    p = ease((t - t0) / 0.18)
    s = (0.85 + 0.15 * p) * z
    w2, h2 = int(th.width * s), int(th.height * s)
    im2 = th.resize((w2, h2)); m2 = mask.resize((w2, h2))
    x, y = CX - w2 // 2, cy - h2 // 2
    sh = Image.new("RGB", (w2 + 20, h2 + 20), (5, 5, 6))
    img.paste(sh, (x - 10 + 8, y - 10 + 10), m2.resize((w2 + 20, h2 + 20)))
    img.paste(im2, (x, y), m2)
    return x, y, w2, h2


def sticker(img, text_s, x, y, t, t0, size=104, col=PINK):
    k = ease((t - t0 - 0.15) / 0.18)
    if k <= 0:
        return
    f = anim.font(int(size * (0.6 + 0.4 * k)))
    tmp = Image.new("RGBA", (10, 10)); dd = ImageDraw.Draw(tmp)
    tw = dd.textlength(text_s, font=f)
    lay = Image.new("RGBA", (int(tw + 70), int(size * 1.45)), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([0, 0, lay.width - 1, lay.height - 1], radius=28, fill=col + (255,))
    dl.text((lay.width / 2, lay.height / 2), text_s, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=(30, 10, 20))
    lay = lay.rotate(-7, expand=True, resample=Image.BICUBIC)
    img.paste(lay, (int(x - lay.width / 2), int(y - lay.height / 2)), lay)


def headline(d, l1, l2, t, t0=0.0):
    k = ease((t - t0) / 0.15)
    def fit(s, size):
        while d.textlength(s, font=anim.font(size)) > 860 and size > 40:
            size -= 2
        return size
    text(d, (CX, 290), l1, int(fit(l1, 86) * (0.85 + 0.15 * k)), WHITE, stroke=5)
    if l2:
        text(d, (CX, 395), l2, int(fit(l2, 104) * (0.85 + 0.15 * k)), PINK, stroke=6)


def proof(img, n, t, t0, y=1125, width=800):
    c = card(n, width)
    p = ease((t - t0 - 0.2) / 0.25)
    if p <= 0:
        return
    off = int((1 - p) * 300)
    img.paste(c, (CX - width // 2, y + off))


def progress(d, t, dur):
    d.rounded_rectangle([90, 205, 950, 213], radius=4, fill=(60, 60, 66))
    d.rounded_rectangle([90, 205, 90 + int(860 * min(1, t / dur)), 213], radius=4, fill=PINK)


def item(img, d, t, t0, n, l1, l2, price, sub=None):
    headline(d, l1, l2, t, t0)
    x, y, w, h = put_photo(img, n, t, t0)
    sticker(img, price, x + w - 30, y + h - 60, t, t0)
    if sub:
        text(d, (CX, y + h + 38), sub, 38, (200, 200, 200), stroke=2)
    proof(img, n, t, t0)


def big_text(d, t, t0, l1, l2, l3=None):
    k = ease((t - t0) / 0.2)
    def fit(s, size):
        while d.textlength(s, font=anim.font(size)) > 880 and size > 40:
            size -= 2
        return size
    text(d, (CX, 600), l1, int(fit(l1, 100) * (0.8 + 0.2 * k)), WHITE, stroke=5)
    text(d, (CX, 760), l2, int(fit(l2, 130) * (0.8 + 0.2 * ease((t - t0 - 0.2) / 0.2))), PINK, stroke=6)
    if l3:
        text(d, (CX, 900), l3, 50, WHITE, stroke=2)


def render(audio, scenes, out, cap_y=1440):
    a = f"{D}/{audio}.mp3"
    ws = anim.words(a)
    dur = ws[-1][2] + 0.4
    T = lambda i: ws[i][1] if i < len(ws) else 1e9
    bg = dark_bg(VBG1, VBG2)

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        for (i0, i1, fn) in scenes:
            if (i0 == 0 or t >= T(i0)) and t < T(i1):
                fn(img, d, t, 0.0 if i0 == 0 else T(i0), T)
                break
        progress(d, t, dur)
        word_pop(img, ws, t, cap_y, PINK, size=92)
        return img
    anim.render(dur, draw, a, f"{D}/{out}_raw.mp4", tail=0.4)


def outro_shift(fn):
    # outro z poprzednich silników rysuje w y 300–840: przesuwamy niżej, żeby było w środku kadru
    def g(img, d, t, t0, T):
        lay = Image.new("RGB", (W, H), (0, 0, 0)); ld = ImageDraw.Draw(lay)
        fn(ld, t, t0)
        img.paste(lay.crop((0, 200, W, 1000)), (0, 400), lay.crop((0, 200, W, 1000)).convert("L").point(lambda v: 255 if v > 8 else 0))
    return g


def r1():
    render("r1t", [
        (0, 13, lambda img, d, t, t0, T: (item(img, d, t, t0, 47, "THE NORTH FACE", "ZA 62 ZŁ?", "62 ZŁ"),
                                         sticker(img, "OD NAJTAŃSZEJ", CX, 1080, t, T(8), size=44, col=TEAL) if t >= T(8) else None)),
        (13, 16, lambda img, d, t, t0, T: item(img, d, t, t0, 47, "1. WIATRÓWKA", "62 ZŁ", "62 ZŁ", "tuulitakki · po fińsku")),
        (16, 19, lambda img, d, t, t0, T: item(img, d, t, t0, 20, "2. KAMIZELKA", "87 ZŁ", "87 ZŁ", "dunvest · po norwesku")),
        (19, 22, lambda img, d, t, t0, T: item(img, d, t, t0, 49, "3. PUCHÓWKA", "211 ZŁ", "211 ZŁ", "dunjakke · po norwesku")),
        (22, 99, outro_shift(goal_outro)),
    ], "V21_nf_ranking")


def r2():
    render("r2t", [
        (0, 9, lambda img, d, t, t0, T: (item(img, d, t, t0, 50, "PEAK PERFORMANCE", "ZA 106 ZŁ", "106 ZŁ"),
                                        sticker(img, "W TYTULE: PeakPerformance", CX, 1080, t, T(7), size=40, col=TEAL) if t >= T(7) else None)),
        (9, 13, lambda img, d, t, t0, T: item(img, d, t, t0, 50, "PEAKPERFORMANCE", "RAZEM, BEZ SPACJI", "106 ZŁ")),
        (13, 19, lambda img, d, t, t0, T: item(img, d, t, t0, 56, "„POLO” RALPH LAUREN", "76 ZŁ", "76 ZŁ", "w tytule z „polo”")),
        (19, 23, lambda img, d, t, t0, T: item(img, d, t, t0, 53, "SKRÓT: TNF", "116 ZŁ", "116 ZŁ", "zamiast „The North Face”")),
        (23, 27, lambda img, d, t, t0, T: big_text(d, t, t0, "WPISZ KAŻDĄ", "WERSJĘ NAZWY", "razem · ze spacją · skrót")),
        (27, 99, outro_shift(lead_outro)),
    ], "V22_warianty_marek")


def three(img, d, t, T):
    headline(d, "KTÓRĄ BIERZESZ?", "THE NORTH FACE", t)
    for i, (n, pr) in enumerate([(47, "62 ZŁ"), (27, "87 ZŁ"), (32, "118 ZŁ")]):
        th, mask = photo(n, 330)
        x = 90 + i * 290 + (260 - th.width) // 2
        p = ease((t - 0.1 * i) / 0.2)
        y = 560 + int((1 - p) * 80)
        img.paste(th, (x, y), mask)
        dd = ImageDraw.Draw(img)
        dd.ellipse([x - 10, y - 10, x + 60, y + 60], fill=PINK)
        text(dd, (x + 25, y + 25), str(i + 1), 44, WHITE)
        text(dd, (x + th.width // 2, y + 380), pr, 56, PINK, stroke=4)


def r3():
    render("r3_ktora_kurtka", [
        (0, 6, lambda img, d, t, t0, T: three(img, d, t, T)),
        (6, 11, lambda img, d, t, t0, T: item(img, d, t, t0, 47, "NUMER 1", "62 ZŁ", "62 ZŁ", "wiatrówka")),
        (11, 15, lambda img, d, t, t0, T: item(img, d, t, t0, 27, "NUMER 2", "87 ZŁ", "87 ZŁ", "kurtka")),
        (15, 19, lambda img, d, t, t0, T: item(img, d, t, t0, 32, "NUMER 3", "118 ZŁ", "118 ZŁ", "kurtka zimowa")),
        (19, 23, lambda img, d, t, t0, T: three(img, d, t - T(19) + 0.6, T)),
        (23, 99, lambda img, d, t, t0, T: big_text(d, t, t0, "NAPISZ", "1, 2 ALBO 3", "a wyślę Ci słowa do tej kurtki")),
    ], "V23_ktora_bierzesz")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
