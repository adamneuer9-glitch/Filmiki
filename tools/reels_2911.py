#!/usr/bin/env python3
"""29.11: @vint3dziaarzz, głos Kacper (klon). Usage: reels_2911.py m1"""
import os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, word_pop, find, flat_boy
from reels_2711 import dark_bg, RED, WHITE, PINK, fix, VBG1, VBG2

D = "/home/user/Filmiki/rolki/2911"
CX = 460  # środek bezpiecznej strefy (x 60-860)


def card(d, y, num, title, sub, p):
    d.rounded_rectangle([60, y, 60 + int(800 * p), y + 150], radius=34, fill=(34, 38, 44))
    if p > 0.9:
        d.ellipse([85, y + 35, 165, y + 115], fill=RED)
        text(d, (125, y + 75), num, 50, (20, 20, 20))
        text(d, (190, y + 52), title, 38, WHITE, anchor="lm")
        text(d, (190, y + 105), sub, 30, (170, 170, 170), anchor="lm", bold=True)


def m1():
    a = f"{D}/m1_ban.mp3"
    ws = [(w, float(s), float(e)) for w, s, e in anim.words(a)]
    ws = fix(ws, {"banana": "bana", "wintet": "Vinted?", "obserwacje": "obserwację."})
    dur = ws[-1][2] + 0.4
    t1, t2, t3 = find(ws, "raz."), find(ws, "dwa"), find(ws, "trzy", 2)
    t_obs = find(ws, "zostaw")
    bg = dark_bg(VBG1, VBG2)
    items = [(t1, "1", "Nie zakładaj nowego konta", "to tylko pogarsza sprawę"),
             (t2, "2", "Napisz spokojnie i konkretnie", "dołącz dowody"),
             (t3, "3", "Odmowa? Napisz jeszcze raz", "często odpisuje ktoś inny")]

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        if t < t1 - 0.3:
            k = ease(t / 0.3)
            d.ellipse([CX - 130, 330, CX + 130, 590], outline=RED, width=24)
            d.line([(CX - 92, 548), (CX + 92, 372)], fill=RED, width=24)
            text(d, (CX, 690), "DOSTAŁEŚ BANA?", int(80 * (0.75 + 0.25 * k)), WHITE, stroke=4)
        elif t < t_obs:
            text(d, (CX, 330), "BAN NA VINTED? ZRÓB:", 50, RED)
            for k, (tt, n, ti, su) in enumerate(items):
                if tt and t >= tt - 0.1:
                    card(d, 390 + k * 180, n, ti, su, ease((t - tt + 0.1) / 0.25))
        else:
            k = ease((t - t_obs) / 0.25)
            text(d, (CX, 430), "OBSERWUJ", int(130 * (0.7 + 0.3 * k)), PINK, stroke=6)
            text(d, (CX, 570), "cz. 2: gotowy wzór odwołania", 42, WHITE)
        word_pop(img, ws, t, 955, PINK, size=96)
        flat_boy(img, CX, 1145, 0.7, mouth=min(1, r * 1.8), blink=(t % 3.3) < 0.12)
        return img
    anim.render(dur, draw, a, f"{D}/M1_ban_voice.mp4")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
