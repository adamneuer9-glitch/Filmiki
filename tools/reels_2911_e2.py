#!/usr/bin/env python3
"""29.11: @vint3dziaarzz, wariant E (kinetyczny tekst), tekst v2: po odrzuconym odwołaniu zapowiedź instytucji (cz. 2). Usage: reels_2911_e2.py e2"""
import math, os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, find
from reels_2711 import dark_bg, RED, WHITE, PINK, fix

D = "/home/user/Filmiki/rolki/2911"
CX = 460
AUDIO = f"{D}/m2_ban.mp3"


def prog(t, tt, dur=0.3):
    return ease((t - tt) / dur)


def e2():
    ws = [(w, float(s), float(e)) for w, s, e in anim.words(AUDIO)]
    ws = fix(ws, {"banana": "bana", "wintet": "Vinted?"})
    T = dict(t1=find(ws, "raz"), t2=find(ws, "dwa"), t3=find(ws, "trzy", 2), t4=find(ws, "instytucja"), obs=find(ws, "zostaw"))
    dur = ws[-1][2] + 0.4
    bg = dark_bg((26, 12, 14), (10, 8, 9))
    fall = [((i * 197) % 800 + 60, (i * 331) % 1200, 0.5 + (i % 4) * 0.25, 70 + (i % 3) * 40) for i in range(9)]
    stages = [(T["t1"], "1", ["NIE ZAKŁADAJ", "NOWEGO", "KONTA"]),
              (T["t2"], "2", ["NAPISZ", "SPOKOJNIE", "I Z DOWODAMI"]),
              (T["t3"], "3", ["ODWOŁANIE", "ODRZUCONE?", "NIE PODDAWAJ SIĘ"]),
              (T["t4"], "?", ["JEST", "INSTYTUCJA,", "DO KTÓREJ ZGŁOSISZ"])]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        for x, y0, sp, sz in fall:
            y = (y0 + t * 220 * sp) % 1500 + 200
            d.ellipse([x - sz // 2, y - sz // 2, x + sz // 2, y + sz // 2], outline=(62, 26, 30), width=8)
            d.line([(x - sz * .35, y + sz * .35), (x + sz * .35, y - sz * .35)], fill=(62, 26, 30), width=8)
        sh = lambda a: (int(math.sin(t * 60) * a), int(math.cos(t * 47) * a))
        if t < T["t1"]:
            ox, oy = sh(8)
            k = ease(t / 0.2)
            if int(t * 6) % 2 == 0 and t < 1.5:
                d.rectangle([0, 0, W, H], fill=(60, 12, 16))
            text(d, (CX + ox, 600 + oy), "BAN", int(300 * (0.6 + 0.4 * k)), RED, stroke=8)
            text(d, (CX, 820), "NA VINTED?", int(100 * (0.6 + 0.4 * k)), WHITE, stroke=4)
        elif t < T["obs"]:
            tt, num, lines = [s for s in stages if t >= s[0]][-1]
            p = prog(t, tt, 0.18)
            ox, oy = sh(6 * (1 - p))
            text(d, (CX, 430), num, int(380 * (0.7 + 0.3 * p)), RED, stroke=6)
            for i, ln in enumerate(lines):
                lp = prog(t, tt + 0.15 * i, 0.18)
                sz = 96 if len(ln) < 10 else (76 if len(ln) < 15 else 64)
                text(d, (CX + ox, 780 + i * 130 + int((1 - lp) * 40) + oy), ln, int(sz * (0.8 + 0.2 * lp)), WHITE if i < 2 else PINK, stroke=4)
        else:
            k = prog(t, T["obs"], 0.25)
            text(d, (CX, 520), "ZOSTAW", 80, WHITE, stroke=4)
            text(d, (CX, 700), "OBSERWUJ", int(110 * (0.7 + 0.3 * k)), PINK, stroke=5)
            text(d, (CX, 785), "cz. 2: do jakiej instytucji", 36, WHITE)
            text(d, (CX, 830), "zgłosić sprawę po odmowie", 36, WHITE)
        for k in range(15):
            hgt = 20 + 220 * min(1, r * 1.6) * (0.4 + 0.6 * abs(math.sin(t * 9 + k * 1.3)))
            d.rounded_rectangle([140 + k * 46, 1450 - hgt, 140 + k * 46 + 28, 1450], radius=10, fill=PINK if k % 2 else RED)
        return img
    anim.render(dur, draw, AUDIO, f"{D}/_tmp_e2.mp4")
    os.system(f'bash {os.path.dirname(__file__)}/mix_music.sh {D}/_tmp_e2.mp4 {D}/../muzyka/bounce_vinted.mp3 {D}/M2_ban_instytucja.mp4 -14 >/dev/null && rm {D}/_tmp_e2.mp4')


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
