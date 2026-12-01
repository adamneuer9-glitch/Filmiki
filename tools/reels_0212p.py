#!/usr/bin/env python3
"""2.12 VintedTips, poprawki sprzedażowe: CTA w filmie (nie w opisie), bez planszy 'link w bio' (konto < 1000 obserw.),
co druga rolka kończy się 'Obserwuj, przy 1 000 obserwujących wrzucam pełną listę 200 słów'.
p1 = puchowa bez marki (Napisz SŁOWA), p2 = Peak Performance (cel 1 000), p3 = Ralph Lauren Finlandia (cel 1 000).
Użycie: reels_0212p.py p1 p2 p3"""
import os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, ease, text
from reels_2711 import dark_bg, VBG1, VBG2, PINK, WHITE, GREY, RED, GREEN, fix
from reels_3011v import hook as hook30, rows, stream, finish, card
from reels_0212v import lead_outro
from reels_0212n import hook as hook_n, beat

D = "/home/user/Filmiki/rolki/0212p"


def goal_outro(d, t, t0):
    kk = ease((t - t0) / 0.25)
    text(d, (W // 2, 300), "OBSERWUJ", int(150 * (0.7 + 0.3 * kk)), PINK, stroke=6)
    text(d, (W // 2, 470), "przy 1 000 obserwujących", 56, WHITE, stroke=2)
    text(d, (W // 2, 560), "wrzucam pełną listę", 56, WHITE, stroke=2)
    text(d, (W // 2, 680), "200 SŁÓW", int(120 * (0.8 + 0.2 * kk)), PINK, stroke=5)
    x0, x1, y0, y1 = W // 2 - 320, W // 2 + 320, 790, 840
    d.rounded_rectangle([x0, y0, x1, y1], radius=25, outline=(200, 200, 200), width=4)
    d.rounded_rectangle([x0 + 4, y0 + 4, x0 + 4 + int(0.58 * (x1 - x0 - 8)), y1 - 4], radius=21, fill=PINK)
    text(d, (x1, y1 + 36), "1 000", 34, GREY, anchor="rm", bold=True)


def p1():
    a = f"{D}/p1_puchowe.mp3"
    ws = fix(anim.words(a), {10: "Trik.", 14: "np."})
    dur = ws[-1][2] + 0.4
    T = lambda i: ws[i][1]
    bg = dark_bg(VBG1, VBG2)
    steps = [("Wpisz samą kategorię", "np. „kurtka puchowa”", T(11)), ("Sortuj od najnowszych", "jesteś pierwszy", T(18)),
             ("Patrz na zdjęcia", "logo i metka zdradzą markę", T(21))]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        if t < T(10):
            hook30(img, d, t, "KURTKA PUCHOWA", 42, "36 ZŁ")
            if t >= T(5):
                k2 = ease((t - T(5)) / 0.25)
                text(d, (W // 2, 870), "W TYTULE BEZ MARKI", int(58 * (0.8 + 0.2 * k2)), RED, stroke=3)
        elif t < T(37):
            text(d, (W // 2, 200), "TRIK:", 56, PINK)
            for k, (ti, su, tt) in enumerate(steps):
                if t >= tt:
                    card(d, 270 + k * 180, str(k + 1), ti, su, p=ease((t - tt) / 0.25), numcol=GREEN)
        elif t < T(43):
            stream(img, d, t, T(37), "BEZ MARKI W TYTULE", "MNIEJ KONKURENCJI", [42, 30, 41])
        else:
            lead_outro(d, t, T(43))
        return finish(img, ws, t, r)
    anim.render(dur, draw, a, f"{D}/P1_puchowa_slowa_full.mp4")


def p2():
    a = f"{D}/p2_peak.mp3"
    ws = fix(anim.words(a), {12: "fińsku.", 13: "Jachetă", 16: "Přechodová", 23: "Jakke"})
    dur = ws[-1][2] + 0.4
    T = lambda i: ws[i][1]
    bg = dark_bg(VBG1, VBG2)
    items = [("TAKKI", "po fińsku · kurtka", "99 zł", T(10)), ("JACHETĂ", "po rumuńsku · kurtka", "106 zł", T(13)),
             ("PŘECHODOVÁ BUNDA", "po czesku · przejściowa", "103 zł", T(16)), ("JAKKE", "po norwesku · kurtka", "133 zł", T(23))]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        if t < T(6):
            hook30(img, d, t, "PEAK PERFORMANCE", 37, "99 ZŁ")
        elif t < T(26):
            rows(d, t, "WPISZ ZAMIAST „KURTKA”:", items)
        elif t < T(38):
            stream(img, d, t, T(26), "CENY Z MOICH ZAMÓWIEŃ", "99–133 ZŁ", [37, 50, 52, 13])
        else:
            goal_outro(d, t, T(38))
        return finish(img, ws, t, r)
    anim.render(dur, draw, a, f"{D}/P2_peak_cel1000_full.mp4")


def p3():
    a = f"{D}/p3_neule1000.mp3"
    ws = fix(anim.words(a), {2: "Lauren", 8: "Sweter", 9: "po fińsku", 11: "Neule.", 14: "Tröja", 17: "Po litewsku", 18: "Džemperis"})
    dur = ws[-1][2] + 0.4
    T = lambda i: ws[i][1]
    bg = dark_bg(VBG1, VBG2)

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        if t < T(8):
            hook_n(img, d, t, "RALPH LAUREN", 56, "76 ZŁ", "Z FINLANDII", T(6))
        elif t < T(12):
            beat(img, d, t, T(8), 56, "NEULE", "po fińsku · sweter", "moje zamówienie: 76 zł")
        elif t < T(17):
            beat(img, d, t, T(12), 36, "TRÖJA", "po szwedzku · sweter", "moje zamówienie: 65 zł")
        elif t < T(20):
            beat(img, d, t, T(17), 7, "DŽEMPERIS", "po litewsku · sweter", "moje zamówienie: 109 zł", wsize=104)
        else:
            goal_outro(d, t, T(20))
        return finish(img, ws, t, r)
    anim.render(dur, draw, a, f"{D}/P3_rl_finlandia_cel1000_full.mp4")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
