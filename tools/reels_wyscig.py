#!/usr/bin/env python3
"""GłódSukcesu, format „WYŚCIG / OBSTAW” (4.12): mechanika hitów (zakład, numery, licznik, wynik nieznany do końca,
phonk na pełnej głośności w środku) + temat rozproszonego mózgu. Cztery tory, cztery typy ludzi, dymki z wymówkami.
Krótki lektor na start (zakład) i na koniec (wynik + pytanie do komentarzy). Bez sprzedaży w filmie.
Usage: reels_wyscig.py mozgi|wyjscie   (pliki w rolki/wyscig/)"""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, stickman, word_pop, find, font
from reels_2711 import dark_bg, RED, WHITE, GREY, DIM
from reels_licznik import face, voice_track, flash, confetti, GOLD, ICE

D = os.path.join(os.path.dirname(__file__), "..", "rolki", "wyscig")
MUSIC = os.path.join(os.path.dirname(__file__), "..", "rolki", "muzyka", "phonk_glodsukcesu.mp3")
CX = 480
X0, X1 = 150, 760
ROWS = [790, 990, 1190, 1390]
S = 0.36
GREEN = (90, 200, 120)

# czasy słów z ElevenLabs (dokładniejsze niż whisper)
WORDS = {
    "mozgi_p1": [("Cztery", 0, .32), ("mózgi.", .4, 1), ("Jedno", 1.2, 1.44), ("zadanie.", 1.52, 2.2), ("Siedem", 2.4, 2.64),
                 ("dni.", 2.8, 3.52), ("Obstaw,", 3.64, 4.24), ("kto", 4.28, 4.48), ("skończy", 4.56, 4.88), ("pierwszy!", 4.96, 5.68)],
    "mozgi_p2": [("Wygrał", 0, .4), ("numer", .52, .64), ("cztery.", .72, 1.2), ("Minutę", 1.6, 2.08), ("przed", 2.2, 2.32),
                 ("terminem.", 2.4, 3.08), ("A", 3.28, 3.36), ("ty?", 3.44, 3.68), ("Który", 4.08, 4.32), ("to", 4.4, 4.48), ("ty?", 4.6, 4.96)],
    "wyjscie_p1": [("Budzik", 0, .32), ("dzwoni", .36, .64), ("o", .68, .72), ("siódmej.", .8, 1.28), ("Wyjście", 1.6, 1.92), ("o", 2, 2.04),
                   ("ósmej.", 2.08, 2.56), ("Obstaw,", 2.96, 3.52), ("kto", 3.6, 3.76), ("pierwszy", 3.92, 4.24), ("wyjdzie", 4.32, 4.56),
                   ("z", 4.6, 4.64), ("domu!", 4.76, 5.28)],
    "wyjscie_p2": [("Wygrał", 0, .48), ("numer", .6, .72), ("dwa.", .88, 1.2), ("A", 1.68, 1.76), ("numer", 1.84, 2), ("trzy", 2.16, 2.4),
                   ("wracał", 2.64, 3.04), ("trzy", 3.12, 3.36), ("razy.", 3.44, 4.12), ("Po", 4.4, 4.48), ("co", 4.56, 4.64), ("ty", 4.72, 4.88),
                   ("wracasz", 4.92, 5.2), ("najczęściej?", 5.28, 6.24)],
}


def lerp(pts, u):
    if u <= pts[0][0]:
        return pts[0][1]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if u <= b:
            k = (u - a) / (b - a) if b > a else 1
            k = k * k * (3 - 2 * k)
            return va + (vb - va) * k
    return pts[-1][1]


def bubble(d, x, y, s, fill, k=1.0, col=(20, 20, 22)):
    f = font(int(36 * (0.7 + 0.3 * k)))
    tw = d.textlength(s, font=f)
    w, h = tw + 40, 62
    left = x + 48
    if left + w > 900:
        left = x - 48 - w
    d.rounded_rectangle([left, y - h / 2, left + w, y + h / 2], radius=22, fill=fill)
    d.text((left + w / 2, y), s, font=f, fill=col, anchor="mm")


def race(name, gap, title, badge, names, tracks, bubbles, counter, winner, finish_label, end_text, sleepers=()):
    for p in ("p1", "p2"):
        json.dump(WORDS[f"{name}_{p}"], open(f"{D}/{name}_{p}_words.json", "w"), ensure_ascii=False)
    voice, G0, G1, w1, w2 = voice_track(name, f"{D}/{name}_p1.mp3", f"{D}/{name}_p2.mp3", gap)
    ws = w1 + w2
    total = ws[-1][2] + 0.9
    bg = dark_bg()
    t_end = find(w2, end_text[1])

    def prog(i, t):
        u = min(1, max(0, (t - G0) / gap))
        return lerp(tracks[i], u)

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        k = ease(t / 0.25)
        text(d, (CX, 300), title[0], int(84 * (0.85 + 0.15 * k)), WHITE)
        text(d, (CX, 392), title[1], int(84 * (0.85 + 0.15 * k)), RED)
        d.rounded_rectangle([CX - 230, 446, CX + 230, 498], radius=24, fill=(60, 60, 64))
        text(d, (CX, 472), badge, 30, WHITE)
        u = min(1, max(0, (t - G0) / gap))
        racing = G0 <= t < G1
        # meta
        for y in range(ROWS[0] - 160, ROWS[-1] + 10, 28):
            d.line([(X1 + 40, y), (X1 + 40, y + 14)], fill=GOLD, width=5)
        text(d, (X1 + 40, ROWS[-1] + 40), finish_label, 30, GOLD)
        for i, y in enumerate(ROWS):
            p = prog(i, t)
            dp = prog(i, t + 0.08) - prog(i, t - 0.08)
            x = X0 + (X1 - X0) * p
            won = t >= G1 and i == winner
            lost = t >= G1 and i != winner
            d.line([(X0 - 30, y + 8), (X1 + 40, y + 8)], fill=(60, 60, 64), width=4)
            d.line([(X0 - 30, y + 8), (x, y + 8)], fill=GOLD if won else (RED if not lost else (110, 40, 45)), width=8)
            d.ellipse([50, y - 86, 114, y - 22], fill=GOLD if won else (60, 60, 64))
            text(d, (82, y - 54), str(i + 1), 40, (20, 20, 22) if won else WHITE)
            text(d, (52, y + 36), names[i], 32, GOLD if won else (DIM if lost else WHITE), anchor="lm")
            text(d, (900, y - 40), f"{int(round(p * 100))}%", 36, GOLD if won else (DIM if lost else GREY), anchor="rm")
            moving = racing and abs(dp) > 0.002
            sp = min(1.0, abs(dp) / 0.03)
            hip = y - 196 * S + 4
            col = WHITE if not lost else (150, 150, 155)
            if i in sleepers and racing and p < 0.02:
                # śpi: leży na torze
                pose = dict(torso=-math.pi / 2 + 0.05, la=0.1, ra=0.2, ll=-math.pi / 2 + 0.1, rl=-math.pi / 2 + 0.2)
                hx, hy, hr = stickman(d, x + 40, y - 12, S, col, pose)
                face(d, hx, hy, hr, "ok")
            elif moving:
                a = math.sin(t * (9 + 9 * sp) + i)
                sgn = 1 if dp > 0 else -1
                # pochylenie, łokcie i kolana zgodnie z kierunkiem ruchu (sgn), twarz patrzy w stronę biegu
                pose = dict(torso=-0.14 * sgn * (1 + sp), la=0.8 * a, ra=-0.8 * a, lae=0.7 * sgn, rae=0.7 * sgn,
                            ll=0.6 * a, rl=-0.6 * a, lle=-0.8 * sgn * max(0, -a * sgn), rle=-0.8 * sgn * max(0, a * sgn))
                hx, hy, hr = stickman(d, x, hip - 3 * abs(a), S, col, pose)
                face(d, hx + sgn * hr * 0.3, hy, hr, "ok" if sgn > 0 else "sad")
            elif won:
                j = 10 * abs(math.sin(t * 9))
                hx, hy, hr = stickman(d, x, hip - j, S, GOLD, dict(la=math.pi - 0.5, ra=math.pi + 0.5))
                face(d, hx, hy, hr, "happy")
            else:
                hx, hy, hr = stickman(d, x, hip, S, col, dict(la=0.2, ra=-0.2))
                face(d, hx, hy, hr, "sad" if (lost or (racing and u > 0.15)) else "ok")
            for (bi, u0, u1, s, fill) in bubbles:
                if bi == i and racing and u0 <= u < u1:
                    bubble(d, x, y - 100, s, fill, ease((u - u0) * gap / 0.12))
        if t < G0:
            pul = 1 + 0.06 * math.sin(t * 9)
            text(d, (CX, 580), "OBSTAW: 1, 2, 3 CZY 4?", int(58 * pul), GOLD, stroke=5)
        elif t < G1:
            s, hot = counter(u)
            text(d, (CX, 580), s, int(92 * (1 + (0.05 * math.sin(t * 14) if hot else 0))), RED if hot else GOLD, stroke=6)
        else:
            text(d, (CX, 580), f"WYGRAŁ NR {winner + 1}", int(86 * (0.7 + 0.3 * ease((t - G1) / 0.25))), GOLD, stroke=6)
            confetti(d, t, G1)
        img = flash(img, t, G0)
        for (bi, u0, u1, s, fill) in bubbles:
            if fill == RED:
                img = flash(img, t, G0 + u0 * gap, 0.15, 0.4)
        img = flash(img, t, G1, 0.3, 0.8)
        d = ImageDraw.Draw(img)
        if t_end and t >= t_end:
            text(d, (CX, 1530), end_text[0], int(80 * (0.7 + 0.3 * ease((t - t_end) / 0.25))), RED, stroke=6)
        elif not racing:
            word_pop(img, ws, t, 1530, WHITE, size=80)
        return img

    out = f"{D}/{name}_voice.mp4"
    anim.render(total, draw, voice, out)
    subprocess.check_call(["bash", os.path.join(os.path.dirname(__file__), "mix_twist.sh"), out, MUSIC,
                           f"{D}/{name}_final.mp4", f"{G0:.2f}", f"{G1:.2f}"])
    print(name, "G0", round(G0, 2), "G1", round(G1, 2))


WH = (240, 240, 240)


def mozgi():
    def counter(u):
        if u > 0.86:
            m = 20 + int((u - 0.86) / 0.14 * 39.99)
            return f"DZIEŃ 7 · 23:{min(59, m):02d}", True
        return f"DZIEŃ {1 + int(u / 0.86 * 6.99)}", False
    race("mozgi", 10.5, ("4 MÓZGI", "1 ZADANIE"), "TERMIN: 7 DNI",
         ["PLANISTA", "PERFEKCJONISTA", "OD JUTRA", "ROZPROSZONY"],
         [[(0, 0), (0.12, 0.02), (0.5, 0.45), (0.8, 0.8), (0.86, 0.84), (1, 0.84)],
          [(0, 0), (0.3, 0.5), (0.42, 0.62), (0.5, 0.62), (0.6, 0.1), (0.95, 0.7), (1, 0.72)],
          [(0, 0), (0.72, 0), (1, 0.3)],
          [(0, 0), (0.07, 0.14), (0.2, 0.14), (0.32, 0.05), (0.84, 0.05), (0.88, 0.08), (1, 1)]],
         [(0, 0.02, 0.13, "NAJPIERW PLAN", WH), (0, 0.86, 1, "RESZTA JUTRO", WH),
          (1, 0.44, 0.62, "ŹLE. OD NOWA!", RED),
          (2, 0.05, 0.3, "OD JUTRA", WH), (2, 0.38, 0.66, "JUTRO NA BANK", WH),
          (3, 0.1, 0.3, "O, SERIAL!", WH), (3, 0.36, 0.58, "SPRZĄTAM BIURKO", WH), (3, 0.62, 0.8, "CO JA MIAŁEM?", WH),
          (3, 0.84, 1, "PANIKA!!!", RED)],
         counter, 3, "META", ("KTÓRY TO TY?", "ktory"))


def wyjscie():
    def counter(u):
        m = int(u * 59.99)
        return f"7:{m:02d}", u > 0.8
    race("wyjscie", 11.0, ("KTO PIERWSZY", "WYJDZIE Z DOMU?"), "BUDZIK 7:00 · WYJŚCIE 8:00",
         ["RANNY PTASZEK", "DRZEMKA", "ROZPROSZONY", "W CO SIĘ UBRAĆ"],
         [[(0, 0), (0.45, 0.7), (0.55, 0.78), (0.9, 0.78), (1, 0.9)],
          [(0, 0), (0.76, 0), (1, 1)],
          [(0, 0), (0.27, 0.95), (0.31, 0.95), (0.42, 0.3), (0.56, 0.95), (0.6, 0.95), (0.7, 0.45), (0.83, 0.95), (0.87, 0.95), (1, 0.55)],
          [(0, 0), (0.3, 0.45), (0.5, 0.45), (0.62, 0.2), (1, 0.75)]],
         [(0, 0.55, 0.9, "JESZCZE KAWKA", WH),
          (1, 0.04, 0.34, "JESZCZE 5 MINUT", WH), (1, 0.4, 0.72, "I JESZCZE 5...", WH), (1, 0.76, 1, "O NIE!!!", RED),
          (2, 0.27, 0.42, "KLUCZE!", RED), (2, 0.56, 0.7, "TELEFON!", RED), (2, 0.83, 1, "ŻELAZKO?!", RED),
          (3, 0.32, 0.5, "NIE TA BLUZA", WH), (3, 0.52, 0.72, "JEDNAK TAMTA", WH)],
         counter, 1, "DRZWI", ("PO CO WRACASZ?", "po"), sleepers=(1,))


if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    for n in sys.argv[1:]:
        globals()[n]()
