#!/usr/bin/env python3
"""Seria „Rozproszony mózg” w stylu ilustrowanego explainera (odręczne rysunki, pastelowe tła, napisy u góry, lektor Darek).
Usage: reels_ilustr.py zaraz|termin|pokoj   (pliki w rolki/ilustr/: <nazwa>.mp3 -> <nazwa>_final.mp4)
Treści relatable, bez diagnozowania."""
import math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import anim
from illustr import *

D = os.path.join(os.path.dirname(__file__), "..", "rolki", "ilustr")
MUSIC = os.path.join(os.path.dirname(__file__), "..", "rolki", "muzyka", "lofi_vs_1.mp3")
HOOD2, HAIR2 = (110, 180, 160), (70, 56, 56)


# ---------- rekwizyty lokalne ----------
def trophy(g, cx, cy, s):
    g.poly([(cx - 44 * s, cy - 60 * s), (cx + 44 * s, cy - 60 * s), (cx + 32 * s, cy + 10 * s), (cx - 32 * s, cy + 10 * s)], (250, 210, 80), 6 * s)
    g.arc(cx - 48 * s, cy - 36 * s, 24 * s, 22 * s, 100, 270, 6 * s)
    g.arc(cx + 48 * s, cy - 36 * s, 24 * s, 22 * s, -90, 80, 6 * s)
    g.rect(cx - 10 * s, cy + 10 * s, cx + 10 * s, cy + 40 * s, (250, 210, 80), 5 * s, r=4)
    g.rect(cx - 36 * s, cy + 40 * s, cx + 36 * s, cy + 62 * s, (230, 170, 60), 6 * s, r=6)
    star(g, cx, cy - 30 * s, 16 * s, WHITE, 0, 4)


def key(g, cx, cy, s, rot=0.0):
    c, sn = math.cos(rot), math.sin(rot)

    def R(x, y):
        return (cx + (x * c - y * sn) * s, cy + (x * sn + y * c) * s)
    g.ellipse(*R(-34, 0), 24 * s, 24 * s, (250, 210, 80), 7 * s)
    g.ellipse(*R(-34, 0), 9 * s, 9 * s, None, 5 * s)
    g.line([R(-10, 0), R(70, 0)], 11 * s, INK, 0.5)
    g.line([R(70, 0), R(70, 24)], 9 * s, INK, 0.5)
    g.line([R(48, 0), R(48, 20)], 9 * s, INK, 0.5)


def bulb(g, cx, cy, s, on=True, t=0.0):
    if on:
        spark(g, cx, cy, 90 * s, t, (250, 210, 80))
    g.ellipse(cx, cy, 38 * s, 40 * s, (255, 238, 140) if on else (214, 214, 220), 7 * s)
    g.rect(cx - 18 * s, cy + 38 * s, cx + 18 * s, cy + 66 * s, GRAY, 6 * s, r=6)


def calendar(g, cx, cy, w, h, mark=None, t=0.0):
    g.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, WHITE, 7, r=16)
    g.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + 70, RED, 7, r=16)
    for k in (-1, 1):
        g.line([(cx + k * w * 0.28, cy - h / 2 - 16), (cx + k * w * 0.28, cy - h / 2 + 24)], 9)
    cols, rows = 7, 4
    cw, ch = (w - 40) / cols, (h - 110) / rows
    for r_ in range(rows):
        for c_ in range(cols):
            x = cx - w / 2 + 20 + cw * (c_ + 0.5)
            y = cy - h / 2 + 90 + ch * (r_ + 0.5)
            g.ellipse(x, y, 7, 7, (190, 186, 196), 0)
    if mark is not None:
        c_, r_ = mark
        x = cx - w / 2 + 20 + cw * (c_ + 0.5)
        y = cy - h / 2 + 90 + ch * (r_ + 0.5)
        g.ellipse(x, y, 30 + 4 * math.sin(t * 6), 30 + 4 * math.sin(t * 6), None, 8, RED)


def laptop(g, cx, cy, s):
    g.rect(cx - 150 * s, cy - 120 * s, cx + 150 * s, cy + 40 * s, (92, 92, 104), 7 * s, r=14 * s)
    g.rect(cx - 134 * s, cy - 104 * s, cx + 134 * s, cy + 26 * s, (214, 232, 248), 4 * s, r=8 * s, amp=0.5)
    g.poly([(cx - 190 * s, cy + 40 * s), (cx + 190 * s, cy + 40 * s), (cx + 170 * s, cy + 66 * s), (cx - 170 * s, cy + 66 * s)], (150, 150, 160), 7 * s)


def moon(g, cx, cy, r, bgc):
    g.ellipse(cx, cy, r, r, (252, 232, 150), 6)
    g.ellipse(cx + r * 0.5, cy - r * 0.2, r * 0.8, r * 0.8, bgc, 0)


def door(g, x, y, w, h, opened=0.0, knob=True):
    g.rect(x - 10, y - 10, x + w + 10, y + h, (200, 160, 130), 8, r=6)
    if opened > 0:
        g.rect(x, y, x + w, y + h, (70, 66, 90), 0, r=2)
        pw = w * (1 - 0.85 * opened)
        g.poly([(x, y), (x + pw, y + 14 * opened), (x + pw, y + h - 6), (x, y + h)], (234, 190, 150), 6)
    else:
        g.rect(x, y, x + w, y + h, (234, 190, 150), 6, r=2)
        if knob:
            g.ellipse(x + w - 30, y + h * 0.55, 11, 11, (250, 210, 80), 5)


def shoes(g, cx, cy, s):
    for k in (-1, 1):
        g.poly([(cx + k * 60 * s - 44 * s, cy), (cx + k * 60 * s + 44 * s, cy), (cx + k * 60 * s + 56 * s, cy - 24 * s), (cx + k * 60 * s - 10 * s, cy - 36 * s), (cx + k * 60 * s - 44 * s, cy - 36 * s)], (110, 140, 200), 6 * s)


def zzz(g, x, y, t):
    for i in range(3):
        a = ((t * 0.8 + i * 0.33) % 1.0)
        g.text(x + 20 * i + 30 * a, y - 70 * a - 40 * i, "z", int(54 + 14 * i), (130, 130, 160))


def sweat_lines(g, x, y):
    for k in (-1, 1):
        g.line([(x + k * 125, y - 20), (x + k * 150, y - 40)], 6, INK)
        g.line([(x + k * 130, y + 6), (x + k * 160, y + 6)], 6, INK)


def motion(g, x, y, t, n=3):
    for i in range(n):
        yy = y + i * 40
        off = (t * 300 + i * 70) % 160
        g.line([(x - 40 - off, yy), (x - 140 - off, yy)], 8, (150, 140, 160), 0.4)


# ========================= REEL 1: „ZARAZ” =========================
def z1(g, tl, c):
    p = pop(tl, 0.1)
    character(g, 400, 1380, 1.25 * p, "worry", look=(0.8, -0.8), arm_l=0.4, arm_r=2.6, t=tl, brows=1, sweat=True)
    clock(g, 760, 1120, 125 * pop(tl, 0.5), minute_ang=tl * 7, hour_ang=tl * 0.6, red=True)
    q = pop(tl, 0.9)
    bubble(g, 640, 800, 380 * q, 130 * q, tail=(-1, 1), think=True)
    g.text(640, 800, "zaraz…", int(66 * q), INK)


def z2(g, tl, c):
    p = pop(tl, 0.0)
    wall(g, 540, 880, 170, 450, shake=2 * math.sin(tl * 25) * (1 if tl > 0.9 else 0))
    character(g, 270, 1340, 1.15 * p, "worry", look=(1, 0), arm_l=1.4, arm_r=1.55, t=tl, sweat=tl > 1.0)
    tag(g, 280, 640, "WIEM", (212, 236, 200))
    g.line([(870, 940), (870, 1340)], 9)
    g.poly([(870, 940), (870, 1020), (790, 980)], RED, 6)
    tag(g, 830, 1400, "START", (255, 224, 140)) if tl > 0.5 else None


def z3(g, tl, c):
    character(g, 540, 1390, 1.2, "o", look=(math.sin(tl * 3), -0.3), arm_l=0.5, arm_r=-0.5, t=tl)
    phone(g, 240, 900, 1.1 * pop(tl, 0.2), glow=int(tl * 4) % 2 == 0, badge=3)
    cup(g, 850, 940, 1.1 * pop(tl, 1.0), steam_t=tl)
    q = pop(tl, 1.7)
    for k, col in enumerate(((222, 130, 110), (110, 160, 214), (120, 190, 140))):
        g.rect(430, 760 - 46 * k * q, 650, 800 - 46 * k * q, col, 6, r=8)
    tag(g, 540, 600, "COKOLWIEK INNEGO", (255, 224, 140), 38)


def z4(g, tl, c):
    for i in range(7):
        q = pop(tl, 0.15 + 0.2 * i)
        star(g, 130 + (i % 3) * 95, 1200 - (i // 3) * 115, 36 * q, (250, 210, 80), tl * 0.5 + i)
    tag(g, 280, 1370, "OD RAZU", (255, 224, 140))
    g.poly([(680, 1440), (790, 1060), (1010, 1060), (1010, 1440)], (190, 220, 170), 7)
    trophy(g, 880, 960, 0.9 * pop(tl, 1.0))
    tag(g, 860, 1130, "NA KOŃCU", (255, 224, 140))
    character(g, 520, 1430, 0.95, "ok", look=(-1, 0), t=tl)


def z5(g, tl, c):
    p = pop(tl, 0.0)
    character(g, 540, 1370, 1.3 * p, "happy", arm_l=-0.9, arm_r=-0.9, t=tl, look=(0, 0.3))
    heart(g, 540, 1180, (80 + 6 * math.sin(tl * 5)) * pop(tl, 0.4))
    tag(g, 300, 640, "LENISTWO", (240, 220, 220), 44)
    cross(g, 300, 640, 2.1 * pop(tl, 0.8))
    tag(g, 740, 760, "TRUDNOŚĆ ZE STARTEM", (212, 236, 200), 40) if tl > 1.2 else None
    if tl > 1.5:
        check(g, 740, 840, 1.0 * pop(tl, 1.5))


def z6(g, tl, c):
    f = 1 - min(1.0, tl / max(2.0, c["dur"] - 0.3))
    secs = int(120 * f + 0.99)
    character(g, 300, 1380, 1.2 * pop(tl, 0.0), "happy", arm_l=0.4, arm_r=2.7, t=tl)
    q = pop(tl, 0.3)
    g.ellipse(700, 1120, 190 * q, 190 * q, WHITE, 9)
    g.rect(670, 880, 730, 920, GRAY, 6, r=8)
    a = (1 - f) * 2 * math.pi
    g.line([(700, 1120), (700 + 130 * math.sin(a), 1120 - 130 * math.cos(a))], 9, RED)
    g.text(700, 1230, f"{secs // 60}:{secs % 60:02d}", int(84 * q), INK)
    tag(g, 700, 1400, "TYLKO START", (255, 224, 140)) if tl > 0.8 else None


def z7(g, tl, c):
    x = 300 + 160 * ease(tl / 1.2)
    ph = math.sin(tl * 10)
    character(g, x, 1380, 1.2, "happy", arm_l=0.9 * ph + 0.5, arm_r=-0.9 * ph - 0.5, t=tl, legs=ph)
    motion(g, x - 90, 1250, tl)
    if tl > 1.3:
        q = pop(tl, 1.3)
        character(g, 850, 1380, 1.0 * q, "worry", look=(-1, 0), t=tl, hood=HOOD2, hair=HAIR2)
        bubble(g, 760, 840, 300 * q, 160 * q, tail=(1, 1))
        g.text(760, 840, "?", int(110 * q), RED)


# ========================= REEL 2: „TERMIN” =========================
def t1(g, tl, c):
    calendar(g, 540, 850, 560, 420, mark=(6, 3), t=tl)
    character(g, 540, 1430, 1.1 * pop(tl, 0.0), "flat", arm_l=0.4, arm_r=-0.4, t=tl, closed=True)
    zzz(g, 700, 1180, tl)


def t2(g, tl, c):
    n = [("30", "dni: nic", (212, 236, 200)), ("7", "dni: nic", (212, 236, 200)), ("1", "dzień: !!!", (250, 200, 190))]
    for i, (a, b, col) in enumerate(n):
        q = pop(tl, 0.2 + 0.9 * i)
        x = 215 + 325 * i
        if q > 0:
            g.rect(x - 118 * q, 640, x + 118 * q, 900, col, 7, r=26)
            g.text(x, 730, a, int(120 * q), RED if i == 2 else INK)
            g.text(x, 850, b, int(40 * q), INK)
    idx = 0 if tl < 1.1 else (1 if tl < 2.0 else 2)
    mood = ["flat", "flat", "o"][idx]
    character(g, 540, 1420, 1.15, mood, arm_l=[0.4, 0.4, 2.4][idx], arm_r=[-0.4, -0.4, -2.4][idx], t=tl, sweat=idx == 2, look=(0, -0.3))
    if idx == 2:
        bolt(g, 190, 1180, 1.2)
        bolt(g, 890, 1180, 1.2)


def t3(g, tl, c):
    character(g, 540, 1420, 1.25, "flat", arm_l=0.4, arm_r=-0.4, t=tl, look=(0, 0.6))
    bulb(g, 540, 690, 1.4, on=False)
    g.rect(150, 980, 410, 1140, WHITE, 6, r=10)
    g.text(280, 1060, "nudne zadanie", 44, INK)
    zzz(g, 760, 1150, tl)
    tag(g, 540, 560, "BRAK BODŹCA", (240, 220, 220), 44)


def t4(g, tl, c):
    clock(g, 250, 960, 120 * pop(tl, 0.1), minute_ang=tl * 9, hour_ang=0.2 + tl * 0.4, red=True)
    on = tl > 0.9
    character(g, 700, 1420, 1.2, "o" if on else "worry", arm_l=1.6 if on else 0.4, arm_r=-1.6 if on else -0.4, t=tl)
    if on:
        bulb(g, 700, 740, 1.5 * pop(tl, 0.9), on=True, t=tl)
        bolt(g, 420, 1200, 1.1 * pop(tl, 1.0))
        bolt(g, 980, 1130, 0.9 * pop(tl, 1.15))
    tag(g, 540, 600, "PRESJA CZASU", (250, 200, 190), 46)


def t5(g, tl, c):
    moon(g, 860, 700, 90, (196, 206, 232))
    star(g, 170, 700, 26, (252, 232, 150), tl)
    star(g, 330, 820, 18, (252, 232, 150), -tl)
    character(g, 400, 1420, 1.25, "worry", arm_l=1.0, arm_r=-1.0, t=tl, sweat=True, brows=1)
    laptop(g, 700, 1280, 0.95)
    for i in range(3):
        cup(g, 150 + 50 * (i % 2), 1040 - 0 + 0 * i + (i * 0), 0.55 * pop(tl, 0.4 + 0.4 * i), steam_t=None)
    sweat_lines(g, 400, 1070)
    tag(g, 540, 600, "CENA: STRES", (240, 220, 220), 46)


def t6(g, tl, c):
    character(g, 270, 1420, 1.15, "happy", arm_l=0.5, arm_r=-0.5, t=tl)
    character(g, 800, 1420, 1.0 * pop(tl, 0.6), "ok", arm_l=0.5, arm_r=-2.3, t=tl, hood=HOOD2, hair=HAIR2)
    q = pop(tl, 0.2)
    g.rect(540 - 220 * q, 700, 540 + 220 * q, 880, (255, 224, 140), 8, r=24)
    g.text(540, 770, "DZIŚ", int(62 * q), RED)
    g.text(540, 840, "18:00", int(70 * q), INK)
    if tl > 1.2:
        q2 = pop(tl, 1.2)
        bubble(g, 800, 1000, 300 * q2, 100 * q2, tail=(-0.4, 1))
        g.text(800, 1000, "pilnuję!", int(52 * q2), INK)


def t7(g, tl, c):
    character(g, 540, 1420, 1.25, "o", arm_l=0.6, arm_r=-0.6, t=tl, look=(0, -0.5))
    for i, (txt, col) in enumerate((("24 h przed?", (212, 236, 200)), ("1 h przed?", (255, 224, 140)), ("5 min przed?", (250, 200, 190)))):
        q = pop(tl, 0.3 + 0.55 * i)
        if q > 0:
            tag(g, 540, 600 + 125 * i, txt, col, int(52 * q))


# ========================= REEL 3: „PO CO WSZEDŁEM” =========================
def p1(g, tl, c):
    door(g, 730, 880, 200, 480)
    x = 220 + 340 * ease(tl / 2.6)
    ph = math.sin(tl * 9) if tl < 2.6 else 0
    character(g, x, 1380, 1.15, "happy", arm_l=0.7 * ph + 0.4, arm_r=-0.7 * ph - 0.4, t=tl, legs=ph, look=(1, 0))
    q = pop(tl, 0.4)
    bubble(g, 420, 760, 260 * q, 150 * q, tail=(-1, 1), think=True)
    key(g, 420, 762, 1.0 * q)


def p2(g, tl, c):
    door(g, 540, 800, 330, 600, opened=ease(tl / 0.4))
    character(g, 700, 1400, 1.15, "o", arm_l=0.6, arm_r=-0.6, t=tl, look=(0, -0.4), sweat=tl > 0.6)
    kx = 330 - 160 * ease((tl - 0.3) / 1.2)
    ks = max(0.0, 1.0 - 0.8 * ease((tl - 0.3) / 1.2))
    bubble(g, 330, 790, 260, 150, tail=(1, 1), think=True)
    key(g, kx, 790 - 20 * ease((tl - 0.3) / 1.2), ks, rot=tl * 2)
    if tl > 1.0:
        g.text(330, 790, "?", int(120 * pop(tl, 1.0)), RED)


def p3(g, tl, c):
    a = pop(tl, 0.0)
    sc1 = 1 - 0.25 * ease((tl - 1.2) / 0.8)
    g.rect(90, 760, 90 + 380 * sc1, 760 + 540 * sc1, (230, 214, 190), 7, r=24)
    cup(g, 270, 1050, 0.9 * sc1)
    tag(g, 280, 700, "POKÓJ 1", (255, 224, 140))
    q = pop(tl, 1.3)
    g.rect(610, 760, 610 + 380 * q, 760 + 540 * q, (214, 226, 242), 7, r=24)
    g.rect(650 + 0 * q, 1100, 650 + 300 * q, 1190 * 1, (170, 190, 220), 6, r=16) if q > 0.5 else None
    tag(g, 800, 700, "POKÓJ 2", (255, 224, 140)) if q > 0.3 else None
    g.line([(500, 1030), (580, 1030)], 10)
    g.poly([(580, 1000), (620, 1030), (580, 1060)], INK, 4)
    character(g, 540, 1430, 0.75, "o", t=tl)


def p4(g, tl, c):
    character(g, 540, 1430, 1.2, "worry", arm_l=1.0, arm_r=-1.0, t=tl, sweat=True, brows=1)
    n = min(5, 1 + int(tl / 0.55))
    cols = [(222, 130, 110), (110, 160, 214), (120, 190, 140), (240, 190, 90), (190, 140, 210)]
    for i in range(n):
        q = pop(tl, 0.55 * i - 0.5 * (i == 0), 0.25)
        wob = 6 * math.sin(tl * 5 + i) * (i / 3)
        g.rect(440 + wob, 700 - 70 * (i) * q + 50, 640 + wob, 760 - 70 * (i) * q + 50, cols[i], 6, r=8)
    tag(g, 780, 880, "PAMIĘĆ ROBOCZA", (255, 224, 140), 44)


def p5(g, tl, c):
    talk = 0.5 + 0.5 * math.sin(tl * 14)
    character(g, 400, 1400, 1.25, "o", arm_l=0.6, arm_r=-0.6, t=tl, talk=talk, look=(0.3, 0))
    q = pop(tl, 0.3)
    bubble(g, 640, 830, 560 * q, 150 * q, tail=(-1, 1))
    g.text(640, 830, "idę po klucze!", int(62 * q), INK)
    for k in range(3):
        g.arc(560 + 28 * k, 1020, 40 + 30 * k, 60 + 30 * k, -35, 35, 6, (150, 140, 160))
    if tl > 1.0:
        key(g, 860, 1160, 1.0 * pop(tl, 1.0), rot=0.4)


def p6(g, tl, c):
    door(g, 660, 800, 230, 560)
    shoes(g, 520, 1380, 1.0)
    key(g, 520, 1330, 1.0 * pop(tl, 0.5), rot=-0.2)
    character(g, 270, 1400, 1.15, "happy", arm_l=0.5, arm_r=-2.4, t=tl, look=(1, 0.3))
    tag(g, 540, 640, "PO DRODZE DO WYJŚCIA", (212, 236, 200), 40)


def p7(g, tl, c):
    x = 700 - 330 * ease(tl / 1.8)
    ph = math.sin(tl * 9) if tl < 1.8 else 0
    character(g, x, 1400, 1.15, "happy" if tl > 1.8 else "ok", arm_l=0.7 * ph + 0.4, arm_r=-0.7 * ph - 0.4, t=tl, legs=ph, look=(-1, 0))
    if tl > 1.6:
        q = pop(tl, 1.6)
        bulb(g, x, 780, 1.4 * q, on=True, t=tl)
        key(g, x + 160, 900, 0.8 * q, rot=0.3)


def p8(g, tl, c):
    character(g, 540, 1420, 1.3 * pop(tl, 0.0), "o", arm_l=0.6, arm_r=-0.6, t=tl, look=(0, -0.4))
    q = pop(tl, 0.3)
    bubble(g, 540, 780, 340 * q, 160 * q, tail=(0, 1), think=True)
    g.text(540, 780, "?", int(120 * q + 10 * math.sin(tl * 6)), RED)


# ========================= NOWE: „DWIE MINUTY” i „GODZINA” (z CTA START) =========================
def stopwatch(g, cx, cy, r, label, ang, red=False):
    g.rect(cx - 30, cy - r - 36, cx + 30, cy - r + 6, GRAY, 6, r=8)
    g.ellipse(cx, cy, r, r, WHITE, 9)
    g.line([(cx, cy), (cx + (r - 40) * math.sin(ang), cy - (r - 40) * math.cos(ang))], 9, RED)
    g.text(cx, cy + r * 0.45, label, int(r * 0.5), RED if red else INK)


def alarm(g, cx, cy, s, ring_t=None):
    sh = 0 if ring_t is None else 5 * math.sin(ring_t * 40)
    g.ellipse(cx - 70 * s + sh, cy - 100 * s, 26 * s, 26 * s, (240, 190, 90), 6 * s)
    g.ellipse(cx + 70 * s + sh, cy - 100 * s, 26 * s, 26 * s, (240, 190, 90), 6 * s)
    g.ellipse(cx + sh, cy, 90 * s, 90 * s, WHITE, 8 * s)
    g.line([(cx + sh, cy), (cx + sh, cy - 60 * s)], 7 * s, RED)
    g.line([(cx + sh, cy), (cx + sh + 40 * s, cy + 14 * s)], 8 * s)
    g.line([(cx - 60 * s, cy + 88 * s), (cx - 78 * s, cy + 112 * s)], 8 * s)
    g.line([(cx + 60 * s, cy + 88 * s), (cx + 78 * s, cy + 112 * s)], 8 * s)
    if ring_t is not None:
        for k in (-1, 1):
            g.arc(cx + k * 130 * s, cy - 40 * s, 30 * s, 40 * s, 120 if k < 0 else -60, 240 if k < 0 else 60, 6, (150, 140, 160))


def cta(g, tl, c):
    p = pop(tl, 0.0)
    character(g, 290, 1400, 1.2 * p, "happy", arm_l=0.4, arm_r=1.4, t=tl, look=(1, 0))
    q = pop(tl, 0.3)
    phone(g, 720, 1020, 1.9 * q, glow=False)
    q2 = pop(tl, 0.8)
    g.rect(720 - 160 * q2, 960, 720 + 160 * q2, 1060, (214, 236, 255), 6, r=36)
    g.text(720, 1010, "START", int(76 * q2 + 6 * math.sin(tl * 6) * q2), BLUE)
    heart(g, 830, 1170, 36 * pop(tl, 1.4) * (1 + 0.1 * math.sin(tl * 6)))
    tag(g, 540, 640, "PLAN NA 7 DNI", (255, 224, 140), 54)
    tag(g, 540, 730, "BEZ ODKŁADANIA", (212, 236, 200), 46) if tl > 0.6 else None
    g.text(540, 1430, "to nie diagnoza, to sposób", 34, (120, 112, 122))


def a1(g, tl, c):
    character(g, 300, 1400, 1.2 * pop(tl, 0.0), "worry", look=(1, 0.2), arm_l=0.4, arm_r=-0.4, t=tl, brows=1, sweat=True)
    q = pop(tl, 0.7)
    stopwatch(g, 730, 1090, 175 * q, "2:00", 0.0)


def a2(g, tl, c):
    q1 = pop(tl, 0.3)
    tag(g, 540, 700, "NAPISZ RAPORT", (240, 220, 220), int(56 * q1))
    if tl > 0.9:
        cross(g, 540, 700, 2.6 * pop(tl, 0.9))
    q2 = pop(tl, 2.3)
    if q2 > 0:
        tag(g, 540, 860, "OTWÓRZ DOKUMENT", (212, 236, 200), int(56 * q2))
    if tl > 2.8:
        check(g, 540, 980, 1.4 * pop(tl, 2.8))
    laptop(g, 700, 1300, 0.7 * pop(tl, 1.8))
    character(g, 300, 1420, 1.0 * pop(tl, 0.0), "ok" if tl < 2.3 else "happy", arm_l=0.4, arm_r=1.6 if tl > 2.3 else -0.4, t=tl, look=(1, -0.2))


def a3(g, tl, c):
    q = pop(tl, 0.3)
    stopwatch(g, 650, 1090, 180 * q, "2:00", 0.0)
    g.ellipse(650, 760, 30 * q, 30 * q, RED, 6)
    tag(g, 540, 640, "TIMER", (255, 224, 140), 54)
    character(g, 270, 1400, 1.15 * pop(tl, 0.0), "happy", arm_l=0.4, arm_r=1.5, t=tl, look=(1, -0.3))


def a4(g, tl, c):
    stopwatch(g, 360, 980, 150 * pop(tl, 0.1), "0:00", math.pi * 2 - 0.01, red=True)
    check(g, 360, 1180, 1.6 * pop(tl, 0.8))
    character(g, 760, 1400, 1.25 * pop(tl, 0.0), "happy", arm_l=0.4, arm_r=-2.5, t=tl)
    q = pop(tl, 1.2)
    bubble(g, 700, 840, 380 * q, 130 * q, tail=(0.3, 1))
    g.text(700, 840, "mogę przestać", int(48 * q), INK)


def a5(g, tl, c):
    f = ease(tl / max(2.5, c["dur"] - 0.5))
    g.rect(140, 700, 940, 790, WHITE, 8, r=40)
    if f > 0.04:
        g.rect(148, 708, 148 + 784 * f, 782, GREEN, 0, r=34)
    g.text(210, 660, "START", 40, RED)
    x = 280 + 400 * f
    ph = math.sin(tl * 10)
    character(g, x, 1400, 1.2, "happy", arm_l=0.9 * ph + 0.5, arm_r=-0.9 * ph - 0.5, t=tl, legs=ph)
    motion(g, x - 90, 1260, tl)


def b1(g, tl, c):
    q = pop(tl, 0.2)
    g.ellipse(700, 1000, 170 * q, 170 * q, WHITE, 9)
    for k in range(3):
        g.text(700 + 70 * (k - 1), 980 + 16 * math.sin(tl * 4 + k), "?", int(120 * q), RED)
    tag(g, 700, 760, "ZARAZ", (255, 224, 140), 60) if tl > 0.6 else None
    character(g, 300, 1400, 1.2 * pop(tl, 0.0), "worry", look=(1, -0.2), arm_l=0.4, arm_r=2.6, t=tl, brows=1)


def b2(g, tl, c):
    items = [("KIEDY", (255, 224, 140)), ("GDZIE", (212, 236, 200)), ("CO", (250, 200, 190))]
    for i, (txt, col) in enumerate(items):
        q = pop(tl, 0.4 + 1.0 * i)
        if q > 0:
            x = 220 + 320 * i
            g.rect(x - 130 * q, 700, x + 130 * q, 930, col, 7, r=28)
            g.text(x, 800, txt, int(60 * q), INK)
            if i == 0:
                clock(g, x, 880, 36 * q, minute_ang=tl * 2, hour_ang=1.0)
            elif i == 1:
                g.rect(x - 50 * q, 860, x + 50 * q, 880, (150, 100, 70), 5, r=4)
            else:
                g.rect(x - 28 * q, 840, x + 28 * q, 904, WHITE, 5, r=6)
    character(g, 540, 1430, 1.0 * pop(tl, 0.0), "ok" if tl < 1.4 else "happy", arm_l=0.4, arm_r=-0.4, t=tl, look=(0, -0.5))


def b3(g, tl, c):
    g.rect(240, 660, 840, 1020, (255, 238, 150), 8, r=16)
    lines = ["16:10", "biurko", "otwieram plik"]
    for i, ln in enumerate(lines):
        st = 0.5 + 1.4 * i
        if tl > st:
            n = int(len(ln) * min(1.0, (tl - st) / 0.7)) + 1
            g.text(540, 760 + 100 * i, ln[:n], 82 if i == 0 else 62, INK)
    character(g, 540, 1450, 0.9 * pop(tl, 0.0), "happy", arm_l=0.4, arm_r=-2.2, t=tl, look=(0, -0.6))


def b4(g, tl, c):
    alarm(g, 330, 1000, 1.7 * pop(tl, 0.2), ring_t=tl)
    up = tl > 1.4
    character(g, 760, 1420 if not up else 1400, 1.2, "o" if not up else "happy", arm_l=0.4 if not up else 2.4, arm_r=-0.4 if not up else -2.4, t=tl, legs=0.3 * math.sin(tl * 12) if up else 0)
    tag(g, 540, 640, "16:10", (250, 200, 190), 70)


def b5(g, tl, c):
    q1 = pop(tl, 0.2)
    heart(g, 270, 1000, 90 * q1, (240, 200, 205))
    g.text(270, 1160, "dobre chęci", int(48 * q1), (150, 140, 150))
    q2 = pop(tl, 1.0)
    clock(g, 760, 1000, 100 * q2, minute_ang=tl * 0.5, hour_ang=1.2)
    g.text(760, 1160, "plan z godziną", int(48 * q2), INK)
    if tl > 1.6:
        check(g, 760, 820, 1.6 * pop(tl, 1.6))
    character(g, 540, 1470, 0.8 * pop(tl, 0.0), "happy", t=tl)


REELS = {
    "zaraz": dict(
        beats=["Dlaczego *„zaraz”* to zrobię", "trwa trzy godziny?", "Wiesz, co masz zrobić.", "Naprawdę wiesz.", "Ale między *„wiem”* a *„zaczynam”*", "jest ściana.",
               "Mózg szuka czegoś łatwiejszego:", "telefon, kawa,", "porządkowanie biurka.", "Każda z tych rzeczy daje", "*nagrodę od razu.*", "A zadanie?", "Nagroda dopiero na końcu.",
               "To nie *lenistwo.*", "To trudność ze *startem.*", "Pomaga jeden trik:", "obiecaj sobie tylko *dwie minuty.*", "Nie całe zadanie.", "Tylko start.",
               "Zwykle po dwóch minutach", "już jedziesz.", "A ty?", "Co robisz *zamiast zacząć?*"],
        scenes=[(z1, [0, 1]), (z2, [2, 3, 4, 5]), (z3, [6, 7, 8]), (z4, [9, 10, 11, 12]), (z5, [13, 14]), (z6, [15, 16, 17, 18]), (z7, [19, 20, 21, 22])],
        bg=[PEACH, MINT, SKY, BUTTER, ROSE, LILAC, PEACH]),
    "termin": dict(
        beats=["Dlaczego rozproszony mózg", "budzi się *dopiero przed terminem?*", "Miesiąc przed: nic.", "Tydzień przed: nic.", "Dzień przed:", "nagle *supermoc.*",
               "Gdy zadanie jest nudne,", "mózg nie czuje *bodźca* do startu.", "Dopiero *presja czasu*", "pomaga mu się włączyć.",
               "Dlatego w jedną noc robisz", "to, co mogłeś w tydzień.", "Tylko że płacisz za to *stresem.*", "Jak to oszukać?", "Ustaw *sztuczny termin:*", "dziś o osiemnastej,", "i powiedz o tym komuś.",
               "A ty?", "Ile godzin przed terminem", "*zaczynasz?*"],
        scenes=[(t1, [0, 1]), (t2, [2, 3, 4, 5]), (t3, [6, 7]), (t4, [8, 9]), (t5, [10, 11, 12]), (t6, [13, 14, 15, 16]), (t7, [17, 18, 19])],
        bg=[SKY, BUTTER, LILAC, ROSE, (196, 206, 232), MINT, PEACH]),
    "pokoj": dict(
        beats=["Wchodzisz do pokoju", "i *nie wiesz po co.*", "Spokojnie.", "To zdarza się *każdemu.*", "Przejście przez drzwi", "działa jak *reset:*", "mózg zamyka jedną scenę", "i otwiera nową.",
               "Plan z poprzedniego pokoju znika.", "Przy rozproszonej uwadze", "dzieje się to *częściej.*", "Co pomaga?", "Powiedz plan *na głos:*", "„idę po klucze”.",
               "Albo zostaw rzecz", "*po drodze do wyjścia.*", "A jeśli zapomnisz,", "wróć tam, gdzie wpadłeś na pomysł.", "Często *pomysł wraca.*", "Po co ostatnio", "wszedłeś do pokoju?"],
        scenes=[(p1, [0, 1]), (p2, [2, 3]), (p3, [4, 5, 6, 7]), (p4, [8, 9, 10]), (p5, [11, 12, 13]), (p6, [14, 15]), (p7, [16, 17, 18]), (p8, [19, 20])],
        bg=[PEACH, SKY, LILAC, ROSE, MINT, BUTTER, PEACH, SKY]),
    "dwie": dict(
        beats=["Nie możesz zacząć?", "Zrób tylko *dwie minuty.*", "Krok pierwszy:", "wybierz *najmniejszy* możliwy ruch.", "Nie „napisz raport”,", "tylko *otwórz dokument.*",
               "Krok drugi:", "ustaw *timer na dwie minuty.*", "Krok trzeci:", "po dwóch minutach", "masz *prawo przestać.*", "Zwykle nie przestajesz,", "bo *najtrudniejszy jest start.*",
               "Chcesz mieć to rozpisane?", "*Napisz START,*", "a wyślę ci plan na siedem dni", "*bez odkładania.*"],
        scenes=[(a1, [0, 1]), (a2, [2, 3, 4, 5]), (a3, [6, 7]), (a4, [8, 9, 10]), (a5, [11, 12]), (cta, [13, 14, 15, 16])],
        bg=[SKY, MINT, BUTTER, PEACH, LILAC, ROSE]),
    "godzina": dict(
        beats=["„Zaraz” to nie godzina.", "Dlatego *nigdy nie przychodzi.*", "Mózg lubi *konkret.*", "Zamień „zaraz” na plan:", "*kiedy, gdzie i co.*", "Na przykład:", "*o szesnastej dziesięć,*",
               "przy biurku,", "*otwieram plik.*", "Potem ustaw alarm", "i zrób to *bez negocjacji* ze sobą.", "Plan z godziną", "często działa lepiej niż *dobre chęci.*",
               "Chcesz plan na cały tydzień?", "*Napisz START,*", "a wyślę ci plan na siedem dni", "*bez odkładania.*"],
        scenes=[(b1, [0, 1]), (b2, [2, 3, 4]), (b3, [5, 6, 7, 8]), (b4, [9, 10]), (b5, [11, 12]), (cta, [13, 14, 15, 16])],
        bg=[LILAC, BUTTER, MINT, ROSE, SKY, PEACH]),
}


def build(name):
    r = REELS[name]
    a = f"{D}/{name}.mp3"
    ws = anim.words(a)
    total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a])) - 0.2
    out = f"{D}/{name}_voice.mp4"
    render(out, a, r["scenes"], r["beats"], ws, total, r["bg"])
    fin = f"{D}/{name}_final.mp4"
    subprocess.check_call(["bash", os.path.join(os.path.dirname(__file__), "mix_music.sh"), out, MUSIC, fin, "-20"])
    print("OK", fin)


if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    for n in sys.argv[1:]:
        build(n)
