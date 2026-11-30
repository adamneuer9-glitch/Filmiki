#!/usr/bin/env python3
"""2.12 VintedTips: V15 North Face cz.3 (nowy lejek: 'Napisz SŁOWA, a wyślę Ci całą listę'). Użycie: reels_0212v.py v15"""
import os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, ease, text
from reels_2711 import dark_bg, VBG1, VBG2, PINK, WHITE, fix
from reels_3011v import hook, rows, stream, finish
D = "/home/user/Filmiki/rolki/0212v"


def lead_outro(d, t, t0):
    kk = ease((t - t0) / 0.25)
    text(d, (W // 2, 330), "NAPISZ", int(150 * (0.7 + 0.3 * kk)), WHITE, stroke=6)
    text(d, (W // 2, 500), "SŁOWA", int(190 * (0.7 + 0.3 * kk)), PINK, stroke=7)
    text(d, (W // 2, 660), "a wyślę Ci całą listę", 60, WHITE)
    text(d, (W // 2, 740), "40 słów z różnych krajów", 40, (170, 170, 170), bold=True)


def v15():
    a = f"{D}/v15_nf3.mp3"
    ws = fix(anim.words(a), {11: "Tuulitakki.", 12: "Tuulitakki.", 17: "Dunvest.", 25: "Toppatakki.", 26: "Toppatakki.", 44: "wyślę"})
    dur = ws[-1][2] + 0.4
    T = lambda i: ws[i][1]
    bg = dark_bg(VBG1, VBG2)
    items = [("TUULITAKKI", "po fińsku · wiatrówka", "62 zł", T(11)), ("DUNVEST", "po norwesku · kamizelka puchowa", "87 zł", T(17)),
             ("JACKA", "po szwedzku · kurtka", "128 zł", T(21)), ("TOPPATAKKI", "po fińsku · kurtka ocieplana", "76 zł", T(25))]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        if t < T(9):
            hook(img, d, t, "THE NORTH FACE", 47, "62 ZŁ")
            if t >= T(7):
                d.rounded_rectangle([W // 2 - 110, 830, W // 2 + 110, 890], radius=30, fill=(60, 60, 66))
                text(d, (W // 2, 860), "CZĘŚĆ 3", 34, WHITE)
        elif t < T(29):
            rows(d, t, "WPISZ ZAMIAST „KURTKA”:", items)
        elif t < T(41):
            stream(img, d, t, T(29), "CENY Z MOICH ZAMÓWIEŃ", "62–128 ZŁ", [47, 20, 31, 14])
        else:
            lead_outro(d, t, T(41))
        return finish(img, ws, t, r)
    anim.render(dur, draw, a, f"{D}/V15_north_face_cz3_full.mp4")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
