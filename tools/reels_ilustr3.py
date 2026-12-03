#!/usr/bin/env python3
"""Seria „Rozproszony mózg ma jedno zadanie” (relatable ADHD + licznik, puenta na końcu, bez sprzedaży w głosie).
Usage: reels_ilustr3.py pranie karty minuty"""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import reels_ilustr as R
from reels_ilustr import *

YEL, GRN, RSE = (255, 224, 140), (212, 236, 200), (250, 200, 190)


def hud(g, la, a, lb, b, hot=False):
    tag(g, 300, 640, f"{la}: {a}", YEL, 46)
    tag(g, 770, 640, f"{lb}: {b}", (255, 170, 160) if hot else RSE, 46)


def basket(g, cx, cy, s):
    g.poly([(cx - 110 * s, cy - 60 * s), (cx + 110 * s, cy - 60 * s), (cx + 84 * s, cy + 70 * s), (cx - 84 * s, cy + 70 * s)], (236, 214, 180), 7 * s)
    g.ellipse(cx - 40 * s, cy - 78 * s, 46 * s, 34 * s, (150, 190, 230), 6 * s)
    g.ellipse(cx + 36 * s, cy - 84 * s, 42 * s, 34 * s, (240, 160, 160), 6 * s)


def footer(g):
    g.text(540, 1480, "to nie diagnoza", 30, (130, 122, 132))


def endcard(g, tl, q_delay=0.2):
    q = pop(tl, q_delay)
    g.text(760, 900, "?", int(200 * q + 10 * math.sin(tl * 6)), RED)
    character(g, 330, 1400, 1.2 * pop(tl, 0.0), "happy", arm_l=0.4, arm_r=1.5, t=tl, look=(1, -0.3))
    if tl > 0.8:
        tag(g, 540, 660, "Napisz START, wyślę plan na 7 dni", (214, 236, 255), 40)
    footer(g)


# ---------- PRANIE ----------
def w1(g, tl, c):
    hud(g, "ZACZĘTE", 1, "SKOŃCZONE", 0)
    basket(g, 740, 1180, 1.3)
    x = 240 + 60 * ease(tl / 1.5)
    ph = math.sin(tl * 9)
    character(g, x, 1400, 1.2, "happy", arm_l=0.5 + 0.5 * ph, arm_r=-0.5 - 0.5 * ph, t=tl, legs=ph, look=(1, 0))
    tag(g, 740, 960, "PRANIE", GRN, 50)


def w2(g, tl, c):
    hud(g, "ZACZĘTE", 2 if tl > 0.9 else 1, "SKOŃCZONE", 0)
    basket(g, 200, 1250, 0.7)
    cup(g, 790, 1150, 1.5 * pop(tl, 0.7), steam_t=tl)
    x = 330 + 230 * ease((tl - 1.2) / 1.2)
    ph = math.sin(tl * 9)
    character(g, x, 1400, 1.15, "o" if 0.7 < tl < 1.4 else "happy", arm_l=0.5 + 0.5 * ph, arm_r=-0.5 - 0.5 * ph if tl < 1.2 else 1.3, t=tl, legs=ph, look=(1, 0))


def w3(g, tl, c):
    hud(g, "ZACZĘTE", 3 if tl > 0.6 else 2, "SKOŃCZONE", 0)
    q = pop(tl, 0.2)
    g.rect(560, 880, 560 + 360 * q, 880 + 440 * q, (214, 222, 236), 8, r=18)
    for i in range(3):
        g.ellipse(650 + 90 * i, 1010, 34 * q, 34 * q, WHITE, 6)
    g.line([(600, 1130), (880, 1130)], 8)
    tag(g, 740, 800, "ZMYWARKA", GRN, 44) if tl > 0.4 else None
    character(g, 290, 1400, 1.15 * pop(tl, 0.0), "o", arm_l=0.4, arm_r=1.4, t=tl, look=(1, 0))


def w4(g, tl, c):
    hud(g, "ZACZĘTE", 4 if tl > 0.6 else 3, "SKOŃCZONE", 0)
    phone(g, 740, 1080, 1.9 * pop(tl, 0.2), glow=True)
    heart(g, 870, 880, 44 * pop(tl, 0.9) * (1 + 0.1 * math.sin(tl * 8)))
    character(g, 300, 1400, 1.2 * pop(tl, 0.0), "happy", arm_l=0.4, arm_r=1.5, t=tl, look=(1, -0.1))


def w5(g, tl, c):
    hud(g, "ZACZĘTE", 4, "SKOŃCZONE", 0, hot=tl > 1.6 and int(tl * 4) % 2 == 0)
    clock(g, 540, 850, 90 * pop(tl, 0.0), minute_ang=tl * 6, hour_ang=tl * 0.5 + 1)
    basket(g, 760, 1220, 1.2)
    zzz(g, 860, 1100, tl)
    character(g, 290, 1400, 1.15, "ok" if tl < 1.4 else "o", arm_l=0.6, arm_r=-0.6, t=tl, look=(1, 0.2), sweat=tl > 1.6)


def w6(g, tl, c):
    endcard(g, tl)


# ---------- KARTY ----------
def tabs(g, n, hi=None):
    g.rect(120, 760, 960, 1260, WHITE, 8, r=22)
    g.rect(120, 760, 960, 840, (226, 228, 238), 8, r=22)
    show = min(n, 9)
    w = 800 / max(show, 1)
    for i in range(show):
        x = 136 + w * i
        g.rect(x, 772, x + w - 8, 836, YEL if i == show - 1 else (200, 204, 220), 4, r=10)


def k1(g, tl, c):
    hud(g, "KARTY", 1, "POGODA", "?")
    tabs(g, 1)
    q = pop(tl, 0.6)
    g.ellipse(540, 1040, 80 * q, 80 * q, (250, 210, 80), 7)
    g.text(540, 1200, "pogoda", int(44 * q), INK)
    character(g, 540, 1500, 0.6, "happy", t=tl)


def kx(n, label, draw):
    def f(g, tl, c):
        hud(g, "KARTY", n if tl > 0.5 else max(1, n - 1 if n < 5 else n - 3), "POGODA", "?")
        tabs(g, n)
        q = pop(tl, 0.7)
        draw(g, q, tl)
        g.text(540, 1200, label, int(44 * q), INK)
        character(g, 540, 1500, 0.6, "happy" if n < 12 else "o", t=tl)
    return f


def _obiad(g, q, tl):
    g.ellipse(540, 1040, 110 * q, 70 * q, (240, 236, 230), 7)
    g.ellipse(540, 1030, 60 * q, 34 * q, (230, 150, 90), 5)


def _buty(g, q, tl):
    shoes(g, 540, 1080, 1.4 * q)


def _osm(g, q, tl):
    g.ellipse(540, 1010, 80 * q, 66 * q, (200, 150, 220), 7)
    for i in range(5):
        x = 470 + 35 * i
        g.line([(x, 1060), (x + 10 * math.sin(tl * 4 + i), 1130)], 9 * q, (160, 110, 190))
    zzz(g, 640, 980, tl)


def k5(g, tl, c):
    hud(g, "KARTY", 12, "POGODA", "?", hot=tl > 1.2 and int(tl * 4) % 2 == 0)
    tabs(g, 12)
    g.text(540, 1050, "?", int(220 * pop(tl, 0.3)), RED)
    character(g, 540, 1500, 0.6, "o", t=tl, sweat=True)


# ---------- MINUTY ----------
def mclock(g, label, hot=False):
    clock(g, 540, 800, 0, 0, 0) if False else None
    tag(g, 300, 640, "PLAN: 5 min", YEL, 46)
    tag(g, 770, 640, f"MINĘŁO: {label}", (255, 170, 160) if hot else RSE, 46)


def m1(g, tl, c):
    mclock(g, "0")
    door(g, 700, 860, 240, 520)
    q = pop(tl, 0.5)
    bubble(g, 380, 800, 400 * q, 150 * q, tail=(-0.4, 1))
    g.text(380, 800, "5 minut!", int(60 * q), INK)
    character(g, 300, 1400, 1.15 * pop(tl, 0.0), "happy", arm_l=0.4, arm_r=-2.4, t=tl, look=(1, 0))


def m2(g, tl, c):
    mclock(g, "1")
    door(g, 760, 900, 200, 480)
    q = pop(tl, 0.5)
    bubble(g, 430, 800, 300 * q, 160 * q, tail=(-0.4, 1), think=True)
    key(g, 400, 800, 1.0 * q)
    g.text(520, 800, "?", int(90 * q), RED)
    character(g, 320, 1400, 1.15, "worry", arm_l=0.6, arm_r=-0.6, t=tl, look=(math.sin(tl * 5), 0), brows=1)


def m3(g, tl, c):
    mclock(g, "4")
    door(g, 760, 900, 200, 480)
    phone(g, 520, 1100, 1.5 * pop(tl, 0.3), glow=True)
    character(g, 270, 1400, 1.15, "happy", arm_l=0.4, arm_r=1.5, t=tl, look=(1, 0))


def m4(g, tl, c):
    mclock(g, "8")
    door(g, 760, 900, 200, 480)
    q = pop(tl, 0.9)
    key(g, 470, 1130, 1.3 * q, rot=0.3)
    spark(g, 470, 1130, 110 * q, tl) if q > 0 else None
    character(g, 290, 1400, 1.15, "o", arm_l=0.4, arm_r=1.2, t=tl, look=(0.6, 0.6))


def m5(g, tl, c):
    mclock(g, "20", hot=int(tl * 4) % 2 == 0)
    door(g, 640, 860, 280, 520, opened=ease(tl / 0.5))
    x = 300 + 360 * ease(tl / 1.6)
    ph = math.sin(tl * 12)
    character(g, x, 1400, 1.1, "worry", arm_l=0.5 + 0.7 * ph, arm_r=-0.5 - 0.7 * ph, t=tl, legs=ph, look=(1, 0), sweat=True)
    motion(g, x - 90, 1260, tl)


NEW = {
    "pranie": dict(
        beats=["Rozproszony mózg", "ma *jedno zadanie:*", "wstawić pranie.", "Idzie po pranie.", "Widzi *kubek.*", "Zanosi kubek.", "W kuchni:", "*zmywarka.*",
               "Przy zmywarce:", "*telefon.*", "Godzinę później...", "pranie?", "*Nadal czeka.*", "A ty ile rzeczy", "*zaczynasz naraz?*"],
        scenes=[(w1, [0, 1, 2]), (w2, [3, 4, 5]), (w3, [6, 7]), (w4, [8, 9]), (w5, [10, 11, 12]), (w6, [13, 14])],
        bg=[SKY, BUTTER, MINT, LILAC, PEACH, ROSE]),
    "karty": dict(
        beats=["Rozproszony mózg", "otwiera *jedną kartę.*", "Tylko sprawdzi pogodę.", "Karta druga:", "*przepis na obiad.*", "Karta piąta:", "*buty na zimę.*",
               "Karta dwunasta:", "*jak śpią ośmiornice.*", "A pogoda?", "*Nadal nie wie.*", "Ile kart masz", "*otwartych teraz?*"],
        scenes=[(k1, [0, 1, 2]), (kx(2, "przepis", _obiad), [3, 4]), (kx(5, "buty", _buty), [5, 6]), (kx(12, "ośmiornice", _osm), [7, 8]), (k5, [9, 10]), (w6, [11, 12])],
        bg=[SKY, BUTTER, MINT, LILAC, PEACH, ROSE]),
    "minuty": dict(
        beats=["Rozproszony mózg mówi:", "*wychodzę za pięć minut.*", "Minuta pierwsza:", "*gdzie są klucze?*", "Minuta czwarta:", "*jeszcze telefon.*",
               "Minuta ósma:", "klucze były *w kieszeni.*", "Wyszedł *po dwudziestu.*", "Ile trwa", "*twoje pięć minut?*"],
        scenes=[(m1, [0, 1]), (m2, [2, 3]), (m3, [4, 5]), (m4, [6, 7]), (m5, [8]), (w6, [9, 10])],
        bg=[MINT, PEACH, LILAC, BUTTER, SKY, ROSE]),
}

if __name__ == "__main__":
    R.REELS.update(NEW)
    for n in sys.argv[1:]:
        R.build(n)
