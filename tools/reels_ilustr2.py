#!/usr/bin/env python3
"""Rolki ilustrowane 3-4.12: telefon, kroki, nagroda, swiadek (jeden trik + CTA START). Usage: reels_ilustr2.py telefon kroki ..."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import reels_ilustr as R
from reels_ilustr import *


# ---------- TELEFON ----------
def c1(g, tl, c):
    tag(g, 700, 760, "ZADANIE", (212, 236, 200), 46) if tl > 0.2 else None
    q = pop(tl, 0.5)
    phone(g, 700, 1100, 1.7 * q, glow=True)
    character(g, 290, 1400, 1.2 * pop(tl, 0.0), "worry", look=(1, 0.3), arm_l=0.4, arm_r=1.0, t=tl, brows=1, sweat=tl > 1.0)


def c2(g, tl, c):
    q = pop(tl, 0.2)
    phone(g, 300, 1050, 1.3 * q)
    tag(g, 300, 660, "TELEFON", (250, 200, 190), 50)
    star(g, 300, 800, 52 * pop(tl, 0.5))
    g.text(300, 1290, "nagroda od razu", 38, INK) if tl > 0.7 else None
    q2 = pop(tl, 1.8)
    laptop(g, 790, 1050, 0.6 * q2)
    tag(g, 790, 660, "ZADANIE", (212, 236, 200), 50) if q2 > 0 else None
    g.text(790, 1290, "...później", 38, (150, 140, 150)) if tl > 2.2 else None


def c3(g, tl, c):
    door(g, 640, 820, 300, 560, opened=ease((tl - 0.6) / 0.6))
    tag(g, 790, 740, "DRUGI POKÓJ", (255, 224, 140), 44) if tl > 1.0 else None
    f = ease((tl - 1.0) / 1.6)
    phone(g, 330 + 440 * f, 1180 - 60 * f, (1.3 - 0.7 * f) * pop(tl, 0.1))
    character(g, 230, 1400, 1.1 * pop(tl, 0.0), "happy", arm_l=0.4, arm_r=1.6 if tl < 2.6 else -0.4, t=tl, look=(1, 0))


def c4(g, tl, c):
    q = pop(tl, 0.2)
    stopwatch(g, 540, 960, 170 * q, "25:00", (tl * 0.9) % (2 * math.pi))
    if tl > 1.6:
        cup(g, 800, 1250, 0.9 * pop(tl, 1.6), steam_t=tl)
        tag(g, 800, 1100, "5 min przerwy", (212, 236, 200), 40)
    character(g, 270, 1410, 1.15 * pop(tl, 0.0), "happy", arm_l=0.4, arm_r=-0.4, t=tl)


# ---------- KROKI ----------
def d1(g, tl, c):
    q = pop(tl, 0.2)
    g.poly([(120, 1290), (540, 700 + 590 * (1 - q)), (960, 1290)], (214, 222, 236), 8)
    g.text(540, 1010, "ZADANIE", int(64 * q), INK)
    if tl > 1.5:
        g.text(540, 850, "?", int(110 * pop(tl, 1.5)), RED)
    character(g, 540, 1440, 0.8 * pop(tl, 0.0), "worry", look=(0, -0.6), brows=1, sweat=tl > 1.2, t=tl)


def d2(g, tl, c):
    cols = [(255, 224, 140), (212, 236, 200), (250, 200, 190)]
    for i in range(3):
        qq = pop(tl, 0.3 + 0.55 * i)
        if qq > 0:
            x = 250 + 290 * i
            g.rect(x - 115 * qq, 800, x + 115 * qq, 1050, cols[i], 7, r=26)
            g.text(x, 890, str(i + 1), int(100 * qq), INK)
            g.text(x, 990, "10 min", int(44 * qq), INK)
    character(g, 540, 1440, 0.85 * pop(tl, 0.0), "ok" if tl < 1.4 else "happy", t=tl, look=(0, -0.5))


def d3(g, tl, c):
    for i in range(3):
        x = 250 + 290 * i
        g.rect(x - 115, 800, x + 115, 1050, [(255, 224, 140), (212, 236, 200), (250, 200, 190)][i], 7, r=26)
        g.text(x, 890, str(i + 1), 100, INK)
        st = [0.4, 1.4, 99][i]
        if tl > st:
            check(g, x, 1130, 1.3 * pop(tl, st))
    g.text(540, 700, "postęp", int(50), (120, 112, 122)) if tl > 0.6 else None
    character(g, 540, 1440, 0.85 * pop(tl, 0.0), "happy", t=tl)


# ---------- NAGRODA ----------
def e1(g, tl, c):
    phone(g, 320, 1050, 1.6 * pop(tl, 0.2), glow=True)
    laptop(g, 770, 1080, 0.62 * pop(tl, 0.6))
    character(g, 540, 1450, 0.75 * pop(tl, 0.0), "o", look=(-0.6, 0), t=tl)


def e2(g, tl, c):
    tag(g, 290, 680, "TELEFON", (250, 200, 190), 50)
    star(g, 290, 900, 70 * pop(tl, 0.3))
    g.text(290, 1060, "od razu", int(54 * pop(tl, 0.5)), INK)
    if tl > 1.3:
        tag(g, 790, 680, "ZADANIE", (212, 236, 200), 50)
        star(g, 790, 900, 40 * pop(tl, 1.8), fill=(214, 214, 220))
        g.text(790, 1060, "na końcu", int(54 * pop(tl, 1.8)), (150, 140, 150))
    character(g, 540, 1450, 0.7 * pop(tl, 0.0), "ok", t=tl)


def e3(g, tl, c):
    stopwatch(g, 300, 980, 150 * pop(tl, 0.3), "20:00", (tl * 0.8) % (2 * math.pi))
    tag(g, 300, 740, "PRACA", (255, 224, 140), 46)
    if tl > 1.6:
        cup(g, 780, 1050, 1.1 * pop(tl, 1.6), steam_t=tl)
        tag(g, 780, 740, "KAWA", (212, 236, 200), 46)
        g.line([(450, 980), (640, 1020)], 10)
    character(g, 540, 1450, 0.7 * pop(tl, 0.0), "happy", t=tl)


def e4(g, tl, c):
    star(g, 540, 900, 120 * pop(tl, 0.2) * (1 + 0.05 * math.sin(tl * 6)))
    heart(g, 760, 1130, 60 * pop(tl, 1.0))
    check(g, 330, 1130, 1.3 * pop(tl, 0.7))
    character(g, 540, 1450, 0.75 * pop(tl, 0.0), "happy", arm_l=0.4, arm_r=-2.4, t=tl)


# ---------- SWIADEK ----------
def f1(g, tl, c):
    q = pop(tl, 0.4)
    bubble(g, 540, 800, 420 * q, 170 * q, tail=(0, 1), think=True)
    g.text(540, 800, "potem...", int(64 * q), INK)
    zzz(g, 760, 1180, tl) if tl > 1.5 else None
    character(g, 540, 1420, 1.2 * pop(tl, 0.0), "worry", look=(0, -0.4), brows=1, t=tl)


def f2(g, tl, c):
    phone(g, 540, 1050, 1.9 * pop(tl, 0.2))
    q = pop(tl, 1.4)
    bubble(g, 540, 940, 560 * q, 230 * q, tail=(0, 1), fill=(214, 236, 255))
    g.text(540, 905, "dziś 18:00", int(60 * q), BLUE)
    g.text(540, 985, "wyślę Ci to", int(52 * q), INK)
    character(g, 220, 1440, 0.8 * pop(tl, 0.0), "happy", arm_l=0.4, arm_r=1.4, t=tl, look=(1, 0))


def f3(g, tl, c):
    character(g, 300, 1400, 1.1 * pop(tl, 0.0), "ok", t=tl, look=(1, 0))
    character(g, 780, 1400, 1.1 * pop(tl, 0.4), "happy", hood=HOOD2, hair=HAIR2, t=tl, look=(-1, 0), arm_l=0.4, arm_r=1.0)
    clock(g, 780, 850, 90 * pop(tl, 0.9), minute_ang=tl * 2, hour_ang=1.4)
    bolt(g, 300, 880, 1.2 * pop(tl, 1.5)) if tl > 1.5 else None


def f4(g, tl, c):
    q1 = pop(tl, 0.2)
    heart(g, 270, 1000, 90 * q1, (240, 200, 205))
    g.text(270, 1160, "dobre chęci", int(48 * q1), (150, 140, 150))
    q2 = pop(tl, 1.0)
    clock(g, 780, 1000, 100 * q2, minute_ang=tl * 0.5, hour_ang=0.4, red=True)
    g.text(780, 1160, "termin", int(54 * q2), INK)
    check(g, 780, 810, 1.6 * pop(tl, 1.6)) if tl > 1.6 else None
    character(g, 540, 1470, 0.8 * pop(tl, 0.0), "happy", t=tl)


CTA_BEATS = ["Chcesz plan na cały tydzień?", "*Napisz START,*", "a wyślę ci plan na siedem dni", "*bez odkładania.*"]
NEW = {
    "telefon": dict(
        beats=["Chcesz zacząć zadanie,", "a ręka sama sięga *po telefon?*", "To nie brak charakteru.", "Telefon daje *nagrodę od razu.*", "Zadanie jej nie daje.",
               "Spróbuj tego:", "*telefon do drugiego pokoju*", "na dwadzieścia pięć minut.", "Jedna rzecz naraz.", "Potem pięć minut przerwy."] + CTA_BEATS,
        scenes=[(c1, [0, 1, 2]), (c2, [3, 4]), (c3, [5, 6, 7]), (c4, [8, 9]), (cta, [10, 11, 12, 13])],
        bg=[PEACH, SKY, MINT, BUTTER, ROSE]),
    "kroki": dict(
        beats=["Zadanie jest za duże?", "Dlatego *go nie ruszasz.*", "Mózg widzi górę,", "nie pierwszy krok.", "Pokrój je na *trzy części.*", "Każda do *dziesięciu minut.*",
               "Odhaczasz po kolei,", "a to daje *poczucie postępu.*", "Nie musisz skończyć wszystkiego.", "Wystarczy *pierwszy krok.*"] + CTA_BEATS,
        scenes=[(d1, [0, 1, 2, 3]), (d2, [4, 5]), (d3, [6, 7, 8, 9]), (cta, [10, 11, 12, 13])],
        bg=[SKY, BUTTER, MINT, ROSE]),
    "nagroda": dict(
        beats=["Dlaczego łatwiej wejść w telefon", "niż w zadanie?", "Bo telefon płaci *od razu,*", "a zadanie płaci *na końcu.*", "Mózg lubi *nagrody teraz.*",
               "Więc zrób odwrotnie:", "najpierw *dwadzieścia minut pracy,*", "potem *kawa albo spacer.*", "Mała nagroda zaraz po bloku", "uczy mózg, że *start się opłaca.*"] + CTA_BEATS,
        scenes=[(e1, [0, 1]), (e2, [2, 3, 4]), (e3, [5, 6, 7]), (e4, [8, 9]), (cta, [10, 11, 12, 13])],
        bg=[LILAC, PEACH, MINT, BUTTER, ROSE]),
    "swiadek": dict(
        beats=["Obiecujesz sobie,", "że zrobisz to później,", "i nic się nie dzieje?", "Spróbuj *sztucznego terminu.*", "Napisz do kogoś:", "*dziś o osiemnastej wyślę ci to.*",
               "Teraz ktoś czeka,", "więc mózg dostaje *bodziec.*", "Zewnętrzny termin często działa", "lepiej niż *dobre chęci.*"] + CTA_BEATS,
        scenes=[(f1, [0, 1, 2]), (f2, [3, 4, 5]), (f3, [6, 7]), (f4, [8, 9]), (cta, [10, 11, 12, 13])],
        bg=[PEACH, SKY, LILAC, MINT, ROSE]),
}

if __name__ == "__main__":
    R.REELS.update(NEW)
    os.makedirs(R.D, exist_ok=True)
    for n in sys.argv[1:]:
        R.build(n)
