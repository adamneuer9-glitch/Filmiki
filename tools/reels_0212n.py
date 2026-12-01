#!/usr/bin/env python3
"""2.12 VintedTips: 3 nowe rolki po analizie 30.11–1.12 (hit 'Kupiłem… Z zagranicy' vs słabsze kolejne).
Zmiany montażu: hook 'Kupiłem X za Y' bez 'Część N', ≤ 20 s, jedna karta-dowód na słowo (wjazd w momencie słowa),
CTA 'Napisz SŁOWA' od ~16 s. N1 dziecięce/junior, N2 skrót TNF, N3 Ralph Lauren z Finlandii. Użycie: reels_0212n.py n1 n2 n3"""
import os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, ease, text
from reels_2711 import dark_bg, VBG1, VBG2, PINK, WHITE, GREY, TEAL, RED, GREEN, fix
from reels_3011v import finish
from reels_0212v import lead_outro
from reels_vt_zagranica_oryginal import paste_card

D = "/home/user/Filmiki/rolki/0212n"


def chip(d, y, s, col=TEAL, size=46):
    tw = d.textlength(s, font=anim.font(size))
    d.rounded_rectangle([W // 2 - tw / 2 - 36, y - 40, W // 2 + tw / 2 + 36, y + 40], radius=40, fill=col)
    text(d, (W // 2, y), s, size, WHITE)


def beat(img, d, t, t0, card, word, sub, price=None, wsize=118):
    k = ease((t - t0) / 0.2)
    paste_card(img, card, 300, p=(t - t0) / 0.25, width=940)
    text(d, (W // 2, 700), word, int(wsize * (0.75 + 0.25 * k)), PINK, stroke=6)
    if sub:
        text(d, (W // 2, 800), sub, 46, WHITE, stroke=2)
    if price:
        chip(d, 890, price)


def hook(img, d, t, title, card, price, tag=None, t_tag=0):
    k = ease(t / 0.2)
    text(d, (W // 2, 200), title, int(78 * (0.75 + 0.25 * k)), WHITE, stroke=4)
    paste_card(img, card, 290, p=(t - 0.1) / 0.25, width=940)
    text(d, (W // 2, 690), price, int(170 * (0.7 + 0.3 * k)), PINK, stroke=7)
    if tag and t >= t_tag:
        chip(d, 850, tag, col=(60, 60, 66), size=48)


def run(name, audio, repl, scenes, t_cta, out):
    a = f"{D}/{audio}.mp3"
    ws = fix(anim.words(a), repl)
    dur = ws[-1][2] + 0.4
    T = lambda i: ws[i][1]
    bg = dark_bg(VBG1, VBG2)

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        if t >= T(t_cta):
            lead_outro(d, t, T(t_cta))
        else:
            for (i0, i1, fn) in scenes:
                if T(i0) <= t < T(i1) or (i0 == 0 and t < T(i1)):
                    fn(img, d, t, T(i0))
                    break
        return finish(img, ws, t, r)
    anim.render(dur, draw, a, f"{D}/{out}_full.mp4")


def n1():
    run("n1", "n1_dzieciece", {7: "Dziecięca.", 9: "Dziecięca", 11: "Junior.", 30: "wyślę"}, [
        (0, 8, lambda img, d, t, t0: hook(img, d, t, "THE NORTH FACE", 8, "68 ZŁ", "DZIECIĘCA", 3.3)),
        (8, 12, lambda img, d, t, t0: beat(img, d, t, t0, 8, "DZIECIĘCA", "albo JUNIOR", "moje zamówienie: 68 zł")),
        (12, 17, lambda img, d, t, t0: beat(img, d, t, t0, 57, "JUNIOR", "Peak Performance", "moje zamówienie: 96 zł")),
        (17, 23, lambda img, d, t, t0: (text(d, (W // 2, 330), "ROZMIAR 164", int(100 * (0.75 + 0.25 * ease((t - t0) / 0.2))), WHITE, stroke=5),
                                          text(d, (W // 2, 480), "≈ XS", int(190 * (0.7 + 0.3 * ease((t - t0 - 0.3) / 0.2))), PINK, stroke=8),
                                          text(d, (W // 2, 680), "często, nie zawsze", 50, GREY, stroke=2))),
        (23, 27, lambda img, d, t, t0: (text(d, (W // 2, 360), "SPRAWDŹ", 120, WHITE, stroke=5), text(d, (W // 2, 520), "WYMIARY", 150, PINK, stroke=6),
                                          text(d, (W // 2, 680), "w opisie ogłoszenia", 54, WHITE, stroke=2))),
    ], 27, "V16_dzieciece_junior")


def n2():
    run("n2", "n2_tnf", {11: "TNF.", 16: "TNF,", 20: "bez the.", 31: "wyślę"}, [
        (0, 7, lambda img, d, t, t0: hook(img, d, t, "THE NORTH FACE", 53, "115 ZŁ", "W TYTULE: TNF", 2.9)),
        (7, 15, lambda img, d, t, t0: (hook(img, d, t, "SPRZEDAWCY SKRACAJĄ", 53, "TNF", None) if True else None)),
        (15, 17, lambda img, d, t, t0: beat(img, d, t, t0, 53, "TNF", "wpisz skrót", "moje zamówienie: 115 zł")),
        (17, 21, lambda img, d, t, t0: beat(img, d, t, t0, 26, "NORTH FACE", "bez „the”", "moje zamówienie: 87 zł")),
        (21, 28, lambda img, d, t, t0: beat(img, d, t, t0, 27, "NIKT NIE SZUKA", "a Ty znajdziesz", "moje zamówienie: 87 zł", wsize=92)),
    ], 28, "V17_tnf_skrot")


def n3():
    run("n3", "n3_neule", {8: "Sweter", 10: "fińsku", 12: "Neule.", 15: "Tröja", 18: "Po litewsku", 19: "Džemperis", 24: "wyślę"}, [
        (0, 8, lambda img, d, t, t0: hook(img, d, t, "RALPH LAUREN", 56, "76 ZŁ", "Z FINLANDII", 3.2)),
        (8, 13, lambda img, d, t, t0: beat(img, d, t, t0, 56, "NEULE", "po fińsku · sweter", "moje zamówienie: 76 zł")),
        (13, 18, lambda img, d, t, t0: beat(img, d, t, t0, 36, "TRÖJA", "po szwedzku · sweter", "moje zamówienie: 65 zł")),
        (18, 21, lambda img, d, t, t0: beat(img, d, t, t0, 7, "DŽEMPERIS", "po litewsku · sweter", "moje zamówienie: 109 zł", wsize=104)),
    ], 21, "V18_ralph_lauren_finlandia")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
