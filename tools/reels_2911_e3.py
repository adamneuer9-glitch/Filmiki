#!/usr/bin/env python3
"""29.11: @vint3dziaarzz, styl E: instytucje przy blokadzie konta / środków. Usage: reels_2911_e3.py konto srodki"""
import math, os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text
from reels_2711 import dark_bg, RED, WHITE, GREY, PINK

D = "/home/user/Filmiki/rolki/2911"
CX = 460

SPECS = {
    "konto": dict(audio="m3_konto.mp3", out="M3_odrzucone_odwolanie_instytucje.mp4",
                  hook=("ODRZUCONE?", "ODWOŁANIE NA VINTED"),
                  stages=[(4.5, "1", ["SKARGA DO", "PREZESA UKE", "KOORDYNATOR USŁUG CYFROWYCH"], "nie przywróci konta, ale zbada platformę"),
                          (13.8, "2", ["EUROPEJSKIE", "CENTRUM", "KONSUMENCKIE"], "bezpłatnie, najpierw reklamacja na piśmie"),
                          (21.5, "3", ["POZASĄDOWY", "ORGAN Z PRAWA UE", "SPRAWDŹ W REGULAMINIE"], "który organ wskazuje Vinted")],
                  obs=26.6, outro=("cz. 3: zablokowane pieniądze", "")),
    "srodki": dict(audio="m4_srodki.mp3", out="M4_zablokowane_srodki_instytucje.mp4",
                   hook=("ZABLOKOWANE", "PIENIĄDZE NA VINTED?"),
                   stages=[(3.4, "1", ["WERYFIKACJA", "TOŻSAMOŚCI"], "brak dokumentów blokował wypłaty"),
                           (10.9, "2", ["REKLAMACJA", "NA PIŚMIE"], "poproś o uzasadnienie"),
                           (14.9, "3", ["BRAK ODPOWIEDZI?", "ECK + UODO"], "ECK: spór z firmą z UE. UODO: dane osobowe"),
                           (22.8, "!", ["UOKiK, 2022:", "KARA ZA NIEJASNE", "ZASADY BLOKAD"], "informacja ogólna, nie porada prawna")],
                   obs=29.3, outro=("więcej o prawach na Vinted", "")),
}


def prog(t, tt, dur=0.3):
    return ease((t - tt) / dur)


def make(key):
    S = SPECS[key]
    audio = f"{D}/{S['audio']}"
    ws = anim.words(audio)
    dur = float(ws[-1][2]) + 0.4
    t_first = S["stages"][0][0]
    bg = dark_bg((26, 12, 14), (10, 8, 9))
    fall = [((i * 197) % 800 + 60, (i * 331) % 1200, 0.5 + (i % 4) * 0.25, 70 + (i % 3) * 40) for i in range(9)]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        for x, y0, sp, sz in fall:
            y = (y0 + t * 220 * sp) % 1500 + 200
            d.ellipse([x - sz // 2, y - sz // 2, x + sz // 2, y + sz // 2], outline=(62, 26, 30), width=8)
            d.line([(x - sz * .35, y + sz * .35), (x + sz * .35, y - sz * .35)], fill=(62, 26, 30), width=8)
        sh = lambda a: (int(math.sin(t * 60) * a), int(math.cos(t * 47) * a))
        if t < t_first:
            ox, oy = sh(8)
            k = ease(t / 0.2)
            if int(t * 6) % 2 == 0 and t < 1.5:
                d.rectangle([0, 0, W, H], fill=(60, 12, 16))
            big, small = S["hook"]
            text(d, (CX + ox, 620 + oy), big, int(92 * (0.6 + 0.4 * k)), RED, stroke=8)
            text(d, (CX, 800), small, int(62 * (0.6 + 0.4 * k)), WHITE, stroke=4)
        elif t < S["obs"]:
            tt, num, lines, sub = [s for s in S["stages"] if t >= s[0]][-1]
            p = prog(t, tt, 0.18)
            ox, oy = sh(6 * (1 - p))
            text(d, (CX, 430), num, int(380 * (0.7 + 0.3 * p)), RED, stroke=6)
            for i, ln in enumerate(lines):
                lp = prog(t, tt + 0.15 * i, 0.18)
                n = len(ln)
                sz = 96 if n < 10 else (76 if n < 15 else (60 if n < 20 else 44))
                text(d, (CX + ox, 780 + i * 125 + int((1 - lp) * 40) + oy), ln, int(sz * (0.8 + 0.2 * lp)), WHITE if i < 2 else PINK, stroke=4)
            if prog(t, tt + 0.5, 0.3) > 0.5:
                text(d, (CX, 1190), sub, 36, (200, 200, 205), bold=True)
        else:
            k = prog(t, S["obs"], 0.25)
            text(d, (CX, 620), "OBSERWUJ", int(120 * (0.7 + 0.3 * k)), PINK, stroke=5)
            text(d, (CX, 740), S["outro"][0], 38, WHITE)
        for k in range(15):
            hgt = 20 + 220 * min(1, r * 1.6) * (0.4 + 0.6 * abs(math.sin(t * 9 + k * 1.3)))
            d.rounded_rectangle([140 + k * 46, 1450 - hgt, 140 + k * 46 + 28, 1450], radius=10, fill=PINK if k % 2 else RED)
        text(d, (CX, 1485), "Informacja ogólna, nie porada prawna.", 24, GREY, bold=True)
        return img
    tmp = f"{D}/_tmp_{key}.mp4"
    anim.render(dur, draw, audio, tmp)
    os.system(f'bash {os.path.dirname(__file__)}/mix_music.sh {tmp} {D}/../muzyka/bounce_vinted.mp3 {D}/{S["out"]} -14 >/dev/null && rm {tmp}')


if __name__ == "__main__":
    for n in sys.argv[1:]:
        make(n)
