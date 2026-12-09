#!/usr/bin/env python3
"""3.12 VintedTips: format beatów (17–22 s, karta-dowód na słowo), znaczniki czasu z ElevenLabs.
a = 5 tanich zakupów (ranking z prawdziwych zamówień; koniec: cel 1 000), b = kolor i rozmiar po obcemu (koniec: Napisz SŁOWA).
Użycie: reels_0312.py a b"""
import os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, ease, text
from reels_2711 import dark_bg, VBG1, VBG2, PINK, WHITE, GREY
from reels_3011v import stream, finish
from reels_0212v import lead_outro
from reels_0212n import hook, beat
from reels_0212p import goal_outro

D = "/home/user/Filmiki/rolki/0312"


def two_lines(d, t, t0, l1, l2, l3=None):
    def fit(s, size):
        while d.textlength(s, font=anim.font(size)) > W - 140 and size > 30:
            size -= 2
        return size
    k = ease((t - t0) / 0.2)
    text(d, (W // 2, 340), l1, int(fit(l1, 96) * (0.75 + 0.25 * k)), WHITE, stroke=5)
    text(d, (W // 2, 500), l2, int(fit(l2, 130) * (0.75 + 0.25 * ease((t - t0 - 0.25) / 0.2))), PINK, stroke=6)
    if l3:
        text(d, (W // 2, 670), l3, 52, WHITE, stroke=2)


def render(audio, scenes, out):
    a = f"{D}/{audio}.mp3"
    ws = anim.words(a)
    dur = ws[-1][2] + 0.4
    T = lambda i: ws[i][1] if i < len(ws) else 1e9
    bg = dark_bg(VBG1, VBG2)

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        for (i0, i1, fn) in scenes:
            if (i0 == 0 or t >= T(i0)) and t < T(i1):
                fn(img, d, t, T(i0), T)
                break
        else:
            scenes[-1][2](img, d, t, T(scenes[-1][0]), T)
        return finish(img, ws, t, r)
    anim.render(dur, draw, a, f"{D}/{out}_full.mp4")


def a():
    render("a_piec_tanich", [
        (0, 8, lambda img, d, t, t0, T: hook(img, d, t, "MAŁA TOREBKA", 41, "18 ZŁ", "5 TANICH ZAKUPÓW", T(5))),
        (8, 10, lambda img, d, t, t0, T: beat(img, d, t, t0, 28, "BUTY", "po słowacku · topánky", "moje zamówienie: 30 zł")),
        (10, 14, lambda img, d, t, t0, T: beat(img, d, t, t0, 42, "KURTKA PUCHOWA", "z moich zamówień", "36 zł", wsize=92)),
        (14, 17, lambda img, d, t, t0, T: beat(img, d, t, t0, 30, "JACKA", "po szwedzku · kurtka", "39 zł")),
        (17, 22, lambda img, d, t, t0, T: beat(img, d, t, t0, 40, "SWETER RL", "Ralph Lauren", "46 zł")),
        (22, 28, lambda img, d, t, t0, T: two_lines(d, t, t0, "SORTUJ OD NAJNOWSZYCH", "SZUKAJ PO OBCEMU", "tak łapię tanie oferty" if False else None)),
        (28, 37, lambda img, d, t, t0, T: goal_outro(d, t, t0)),
    ], "V19_piec_tanich_zakupow")


def b():
    render("b_kolor_rozmiar", [
        (0, 10, lambda img, d, t, t0, T: hook(img, d, t, "KURTKA ZIMOWA", 15, "112 ZŁ", "W TYTULE: SORT", T(7))),
        (10, 17, lambda img, d, t, t0, T: two_lines(d, t, t0, "KOLOR I ROZMIAR", "PO OBCEMU")),
        (17, 21, lambda img, d, t, t0, T: beat(img, d, t, t0, 15, "SORT", "po duńsku · czarny", "moje zamówienie: 112 zł")),
        (21, 25, lambda img, d, t, t0, T: beat(img, d, t, t0, 10, "GRÖNA", "po szwedzku · zielone", "moje zamówienie: 310 zł")),
        (25, 29, lambda img, d, t, t0, T: beat(img, d, t, t0, 10, "STRL", "po szwedzku · rozmiar", "moje zamówienie: 310 zł")),
        (29, 37, lambda img, d, t, t0, T: stream(img, d, t, t0, "CENY Z MOICH ZAMÓWIEŃ", "112–310 ZŁ", [15, 10, 41])),
        (37, 44, lambda img, d, t, t0, T: lead_outro(d, t, t0)),
    ], "V20_kolor_rozmiar_po_obcemu")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
