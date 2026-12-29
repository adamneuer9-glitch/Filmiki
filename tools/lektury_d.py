#!/usr/bin/env python3
"""Lektury: sceny opisane danymi (od 5.12.2026). Każda rolka = lista (słowo-klucz, n-te wystąpienie, scena).
Scena: h=hak (linie), n=notatka, num=(nr, tytuł), big=duży napis, p=ludziki [(x, NAZWA, kolor, poza, skala)],
o=rekwizyty [(nazwa, x, y, skala, tekst)], card=(nagłówek, [linie]), mat=(nagłówek, [słowa]).
Użycie: lektury_d.py <nazwa> v2 [still t1 t2 ...]   (montaż v2 z lektury.py)"""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import lektury as L
from lektury import CX, YEL, WHITE, FLOOR_Y, person, label, note, heart, grad, caption, num_title, matura_card, big_hook, bars, cta_end
from anim import font, ease, words, stickman

RED = (255, 100, 100)
COL = dict(w=(236, 236, 244), p=(255, 170, 205), g=(200, 220, 160), o=(255, 190, 120), b=(150, 190, 255), r=(255, 110, 110),
           y=(255, 214, 70), gr=(170, 170, 190), br=(205, 175, 135), v=(200, 160, 255), k=(110, 110, 130))
POSE = {"": None, "up": dict(la=2.6, ra=-2.6), "point": dict(ra=-1.45), "pointl": dict(la=1.45), "sad": dict(torso=0.3, la=0.15, ra=-0.05),
        "fight": dict(ra=-1.9, la=1.1, rl=-0.45, ll=0.35), "hold": dict(la=1.2, ra=-1.2, lae=0.6, rae=-0.6), "kneel": dict(torso=0.5, ll=1.2, rl=-0.2, lle=-1.4),
        "think": dict(ra=-2.4, rae=-2.0), "shrug": dict(la=1.9, ra=-1.9, lae=-1.2, rae=1.2), "aim": dict(ra=-1.55, la=1.5, lae=-0.1)}


def lying(d, x, col, name, s=1.0):
    y = FLOOR_Y - 18
    d.line([(x - 120 * s, y), (x + 60 * s, y)], fill=col, width=int(22 * s))
    d.line([(x - 120 * s, y), (x - 210 * s, y - 6)], fill=col, width=int(22 * s))
    d.ellipse([x + 70 * s, y - 46 * s, x + 162 * s, y + 46 * s - 10], fill=col)
    d.line([(x - 10 * s, y), (x + 20 * s, y - 60 * s)], fill=col, width=int(20 * s))
    if name:
        label(d, x, y - 110 * s, name, YEL, 30)


def draw_people(d, t, ppl):
    for sp in ppl:
        x, name, c, pose = sp[0], sp[1], COL.get(sp[2], sp[2]) if isinstance(sp[2], str) else sp[2], sp[3] if len(sp) > 3 else ""
        s = sp[4] if len(sp) > 4 else 1.0
        if pose == "lie":
            lying(d, x, c, name, s)
            continue
        if pose == "dance":
            k = math.sin(t * 6)
            pz = dict(la=1.8 + 0.6 * k, ra=-1.8 + 0.6 * k, ll=0.3 * k, rl=-0.3 * k, torso=0.15 * k)
        elif pose == "walk":
            pz = None
        else:
            pz = POSE.get(pose, None)
        y = FLOOR_Y - 200 * s
        person(d, x, t, name, c, pose=pz, s=s, y=y, walk=(pose == "walk"), ncol=YEL)


# ------------------------------------------------------------------ rekwizyty
def P(d, t, name, x, y, s=1.0, txt=""):
    k = s
    if name == "crown":
        d.polygon([(x - 50 * k, y), (x + 50 * k, y), (x + 60 * k, y - 60 * k), (x + 25 * k, y - 25 * k), (x, y - 70 * k), (x - 25 * k, y - 25 * k), (x - 60 * k, y - 60 * k)], fill=YEL)
    elif name == "dagger":
        d.polygon([(x, y - 120 * k), (x + 14 * k, y - 20 * k), (x - 14 * k, y - 20 * k)], fill=(220, 220, 235))
        d.rectangle([x - 40 * k, y - 22 * k, x + 40 * k, y - 10 * k], fill=(150, 120, 60))
        d.rectangle([x - 8 * k, y - 10 * k, x + 8 * k, y + 40 * k], fill=(120, 80, 40))
    elif name == "sword":
        d.rectangle([x - 8 * k, y - 220 * k, x + 8 * k, y - 30 * k], fill=(210, 210, 225))
        d.rectangle([x - 45 * k, y - 34 * k, x + 45 * k, y - 20 * k], fill=(160, 130, 60))
        d.rectangle([x - 9 * k, y - 20 * k, x + 9 * k, y + 25 * k], fill=(110, 70, 40))
    elif name == "ghost":
        yy = y + 14 * math.sin(t * 3 + x)
        d.ellipse([x - 70 * k, yy - 160 * k, x + 70 * k, yy - 20 * k], fill=(205, 225, 255))
        d.rectangle([x - 70 * k, yy - 90 * k, x + 70 * k, yy + 40 * k], fill=(205, 225, 255))
        for i in range(4):
            d.ellipse([x - 70 * k + i * 35 * k, yy + 20 * k, x - 35 * k + i * 35 * k, yy + 55 * k], fill=(205, 225, 255))
        d.ellipse([x - 35 * k, yy - 110 * k, x - 15 * k, yy - 80 * k], fill=(20, 20, 30))
        d.ellipse([x + 15 * k, yy - 110 * k, x + 35 * k, yy - 80 * k], fill=(20, 20, 30))
    elif name == "chain":
        for i in range(6):
            d.ellipse([x - 120 * k + i * 40 * k, y - 18 * k, x - 76 * k + i * 40 * k, y + 18 * k], outline=(150, 150, 165), width=int(7 * k))
    elif name == "moon":
        d.ellipse([x - 60 * k, y - 60 * k, x + 60 * k, y + 60 * k], fill=(250, 240, 190))
        d.ellipse([x - 30 * k, y - 75 * k, x + 80 * k, y + 45 * k], fill=(26, 24, 38))
    elif name == "snow":
        rnd = random.Random(3)
        for i in range(40):
            px = rnd.randint(40, 1040)
            py = (rnd.randint(0, 1400) + t * 120 * (0.5 + rnd.random())) % 900 + 380
            d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(230, 235, 255))
    elif name == "stars":
        rnd = random.Random(5)
        for i in range(30):
            px, py = rnd.randint(40, 1040), rnd.randint(640, 1150)
            r = 4 + 3 * (0.5 + 0.5 * math.sin(t * 3 + i))
            d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 245, 200))
    elif name == "heart":
        heart(d, x, y, 60 * k)
    elif name == "broken":
        heart(d, x, y, 60 * k)
        d.line([(x, y - 60 * k), (x - 14 * k, y - 20 * k), (x + 10 * k, y + 10 * k), (x - 6 * k, y + 50 * k)], fill=(26, 24, 38), width=int(9 * k))
    elif name == "grave":
        d.rounded_rectangle([x - 70 * k, y - 170 * k, x + 70 * k, y], radius=int(60 * k), fill=(120, 120, 140))
        d.line([(x, y - 140 * k), (x, y - 60 * k)], fill=(70, 70, 86), width=int(10 * k))
        d.line([(x - 30 * k, y - 115 * k), (x + 30 * k, y - 115 * k)], fill=(70, 70, 86), width=int(10 * k))
    elif name == "money":
        d.ellipse([x - 70 * k, y - 120 * k, x + 70 * k, y], fill=(200, 170, 90))
        d.polygon([(x - 25 * k, y - 120 * k), (x + 25 * k, y - 120 * k), (x + 40 * k, y - 155 * k), (x - 40 * k, y - 155 * k)], fill=(200, 170, 90))
        d.text((x, y - 58 * k), "$", font=font(int(70 * k)), fill=(110, 80, 20), anchor="mm")
    elif name == "coins":
        for i in range(5):
            d.ellipse([x - 40 * k, y - 22 * k - i * 18 * k, x + 40 * k, y - i * 18 * k], fill=YEL, outline=(170, 130, 30), width=3)
    elif name == "desk":
        d.rectangle([x - 130 * k, y - 120 * k, x + 130 * k, y - 100 * k], fill=(150, 110, 70))
        d.rectangle([x - 120 * k, y - 100 * k, x - 100 * k, y], fill=(150, 110, 70))
        d.rectangle([x + 100 * k, y - 100 * k, x + 120 * k, y], fill=(150, 110, 70))
        d.rectangle([x - 40 * k, y - 140 * k, x + 40 * k, y - 120 * k], fill=(235, 230, 210))
    elif name == "table":
        d.rectangle([x - 220 * k, y - 130 * k, x + 220 * k, y - 105 * k], fill=(160, 115, 70))
        for dx in (-200, 180):
            d.rectangle([x + dx * k, y - 105 * k, x + (dx + 20) * k, y], fill=(160, 115, 70))
    elif name == "turkey":
        d.ellipse([x - 80 * k, y - 110 * k, x + 80 * k, y], fill=(200, 130, 60))
        d.ellipse([x + 50 * k, y - 140 * k, x + 90 * k, y - 100 * k], fill=(200, 130, 60))
        d.line([(x - 80 * k, y - 40 * k), (x - 120 * k, y - 70 * k)], fill=(240, 230, 210), width=int(14 * k))
    elif name == "bed":
        d.rectangle([x - 200 * k, y - 90 * k, x + 200 * k, y - 50 * k], fill=(150, 160, 210))
        d.rectangle([x - 210 * k, y - 160 * k, x - 185 * k, y], fill=(130, 100, 70))
        d.rectangle([x + 185 * k, y - 120 * k, x + 210 * k, y], fill=(130, 100, 70))
    elif name == "castle":
        d.rectangle([x - 160 * k, y - 260 * k, x + 160 * k, y], fill=(120, 116, 140))
        for i in range(5):
            d.rectangle([x - 160 * k + i * 70 * k, y - 300 * k, x - 120 * k + i * 70 * k, y - 260 * k], fill=(120, 116, 140))
        d.rounded_rectangle([x - 40 * k, y - 120 * k, x + 40 * k, y], radius=int(40 * k), fill=(40, 36, 52))
    elif name == "house":
        d.rectangle([x - 120 * k, y - 170 * k, x + 120 * k, y], fill=(210, 200, 170))
        d.polygon([(x - 150 * k, y - 170 * k), (x + 150 * k, y - 170 * k), (x, y - 270 * k)], fill=(140, 100, 60))
        d.rectangle([x - 25 * k, y - 90 * k, x + 25 * k, y], fill=(100, 70, 50))
    elif name == "city":
        rnd = random.Random(int(x))
        for i in range(6):
            w, h = rnd.randint(70, 120) * k, rnd.randint(160, 330) * k
            xx = x - 300 * k + i * 110 * k
            d.rectangle([xx, y - h, xx + w, y], fill=(52, 48, 74))
            for wy in range(int(y - h + 20), int(y - 20), 40):
                d.rectangle([xx + 15, wy, xx + 30, wy + 15], fill=(255, 220, 120) if (wy + i) % 3 else (70, 66, 96))
    elif name == "gate":
        d.rectangle([x - 200 * k, y - 300 * k, x + 200 * k, y], fill=(110, 100, 90))
        d.rounded_rectangle([x - 100 * k, y - 220 * k, x + 100 * k, y], radius=int(90 * k), fill=(60, 50, 44))
        for i in range(5):
            d.line([(x - 80 * k + i * 40 * k, y - 210 * k), (x - 80 * k + i * 40 * k, y)], fill=(150, 150, 160), width=8)
        d.line([(x - 220 * k, y - 120 * k), (x + 220 * k, y - 120 * k)], fill=RED, width=14)
    elif name == "rat":
        xx = x + 40 * math.sin(t * 2 + x)
        d.ellipse([xx - 50 * k, y - 50 * k, xx + 50 * k, y], fill=(120, 110, 110))
        d.ellipse([xx + 30 * k, y - 50 * k, xx + 70 * k, y - 15 * k], fill=(120, 110, 110))
        d.line([(xx - 50 * k, y - 20 * k), (xx - 110 * k, y - 5 * k)], fill=(170, 140, 140), width=6)
    elif name == "cross":
        d.rectangle([x - 12 * k, y - 220 * k, x + 12 * k, y], fill=(200, 170, 110))
        d.rectangle([x - 70 * k, y - 170 * k, x + 70 * k, y - 146 * k], fill=(200, 170, 110))
    elif name == "redcross":
        d.rectangle([x - 70 * k, y - 70 * k, x + 70 * k, y + 70 * k], fill=(245, 245, 250))
        d.rectangle([x - 15 * k, y - 50 * k, x + 15 * k, y + 50 * k], fill=(230, 60, 60))
        d.rectangle([x - 50 * k, y - 15 * k, x + 50 * k, y + 15 * k], fill=(230, 60, 60))
    elif name == "bars":
        bars(d, int(x - 220 * k), int(x + 220 * k), int(y - 560 * k))
    elif name == "mountain":
        d.polygon([(x - 380 * k, y), (x, y - 520 * k), (x + 380 * k, y)], fill=(110, 120, 150))
        d.polygon([(x - 110 * k, y - 370 * k), (x, y - 520 * k), (x + 110 * k, y - 370 * k), (x + 40 * k, y - 400 * k), (x - 40 * k, y - 380 * k)], fill=(240, 245, 255))
    elif name == "door":
        d.rectangle([x - 90 * k, y - 330 * k, x + 90 * k, y], fill=(120, 80, 50), outline=(80, 50, 30), width=8)
        d.ellipse([x + 45 * k, y - 170 * k, x + 65 * k, y - 150 * k], fill=YEL)
    elif name == "bayonets":
        for r in range(4):
            for i in range(4 - r):
                bx = x - (3 - r) * 60 * k + i * 120 * k
                by = y - r * 90 * k
                d.line([(bx, by), (bx, by - 90 * k)], fill=(200, 205, 220), width=8)
                d.polygon([(bx - 8, by - 90 * k), (bx + 8, by - 90 * k), (bx, by - 130 * k)], fill=(230, 235, 245))
    elif name == "rifles":
        for i in range(3):
            xx = x + i * 110 * k
            stickman(d, xx, y - 200 * k, s=0.75 * k, color=(150, 150, 170), pose=POSE["aim"])
            d.line([(xx - 10 * k, y - 330 * k), (xx - 150 * k, y - 330 * k)], fill=(90, 80, 70), width=10)
    elif name == "letter":
        d.rectangle([x - 90 * k, y - 60 * k, x + 90 * k, y + 60 * k], fill=(245, 240, 225))
        d.line([(x - 90 * k, y - 60 * k), (x, y + 10 * k), (x + 90 * k, y - 60 * k)], fill=(170, 160, 140), width=6)
    elif name == "field":
        for i in range(6):
            d.line([(x - 400 * k, y - i * 22 * k), (x + 400 * k, y - i * 22 * k)], fill=(120, 95, 60), width=10)
    elif name == "seed":
        for i in range(8):
            px = x + 30 * math.sin(i * 2.1) + (t * 60 + i * 30) % 120
            py = y + ((t * 200 + i * 40) % 220)
            d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(240, 220, 150))
    elif name == "seasons":
        icons = [("JESIEŃ", (220, 120, 50)), ("ZIMA", (200, 220, 255)), ("WIOSNA", (140, 220, 120)), ("LATO", (255, 214, 70))]
        for i, (nm, c) in enumerate(icons):
            xx = 160 + i * 200
            on = (t * 1.2) % 4 >= i
            d.ellipse([xx - 70, y - 70, xx + 70, y + 70], fill=c if on else (52, 48, 74))
            d.text((xx, y + 110), nm, font=font(34, True), fill=WHITE, anchor="mm")
    elif name == "cart":
        d.rectangle([x - 150 * k, y - 140 * k, x + 150 * k, y - 60 * k], fill=(130, 95, 60))
        for dx in (-90, 90):
            d.ellipse([x + dx * k - 50 * k, y - 100 * k, x + dx * k + 50 * k, y], outline=(90, 60, 40), width=10)
    elif name == "tree":
        d.rectangle([x - 15 * k, y - 160 * k, x + 15 * k, y], fill=(110, 80, 50))
        d.ellipse([x - 90 * k, y - 330 * k, x + 90 * k, y - 140 * k], fill=(70, 140, 80))
    elif name == "forest":
        for i in range(5):
            xx = x - 260 * k + i * 130 * k + 20 * math.sin(t * 1.5)
            d.rectangle([xx - 10 * k, y - 120 * k, xx + 10 * k, y], fill=(110, 80, 50))
            d.polygon([(xx - 70 * k, y - 100 * k), (xx + 70 * k, y - 100 * k), (xx, y - 300 * k)], fill=(60, 130, 80))
    elif name == "witches":
        for i in range(3):
            xx = x - 170 * k + i * 170 * k
            yy = y - 6 * math.sin(t * 3 + i)
            stickman(d, xx, yy - 190 * k, s=0.8 * k, color=(160, 200, 140), pose=dict(la=1.2 + 0.3 * math.sin(t * 4 + i), ra=-1.2))
            d.polygon([(xx - 55 * k, yy - 380 * k), (xx + 55 * k, yy - 380 * k), (xx, yy - 500 * k)], fill=(40, 30, 60))
            d.rectangle([xx - 75 * k, yy - 386 * k, xx + 75 * k, yy - 372 * k], fill=(40, 30, 60))
        d.ellipse([x - 90 * k, y - 80 * k, x + 90 * k, y], fill=(60, 60, 70))
    elif name == "blood":
        for i in range(3):
            yy = y + (t * 90 + i * 40) % 120
            d.ellipse([x - 12 + i * 22, yy - 16, x + 12 + i * 22, yy + 16], fill=(210, 40, 50))
    elif name == "fire":
        for i in range(7):
            xx = x - 300 * k + i * 100 * k
            hh = (150 + 60 * math.sin(t * 7 + i * 1.7)) * k
            d.polygon([(xx - 55 * k, y), (xx + 55 * k, y), (xx, y - hh)], fill=(255, 120, 40))
            d.polygon([(xx - 28 * k, y), (xx + 28 * k, y), (xx, y - hh * 0.6)], fill=(255, 220, 90))
    elif name == "arena":
        d.ellipse([x - 420 * k, y - 120 * k, x + 420 * k, y + 60 * k], fill=(200, 170, 120))
        for i in range(9):
            xx = x - 400 * k + i * 100 * k
            d.rectangle([xx, y - 330 * k, xx + 60 * k, y - 140 * k], fill=(150, 140, 125))
            d.rounded_rectangle([xx - 10 * k, y - 360 * k, xx + 70 * k, y - 300 * k], radius=30, fill=(26, 24, 38))
    elif name == "bull":
        d.ellipse([x - 140 * k, y - 170 * k, x + 120 * k, y - 50 * k], fill=(90, 70, 60))
        d.ellipse([x + 80 * k, y - 200 * k, x + 190 * k, y - 100 * k], fill=(90, 70, 60))
        d.line([(x + 100 * k, y - 190 * k), (x + 70 * k, y - 250 * k)], fill=(240, 230, 210), width=10)
        d.line([(x + 170 * k, y - 190 * k), (x + 200 * k, y - 250 * k)], fill=(240, 230, 210), width=10)
        for dx in (-100, -40, 30, 90):
            d.rectangle([x + dx * k, y - 70 * k, x + (dx + 22) * k, y], fill=(90, 70, 60))
    elif name == "basket":
        d.rounded_rectangle([x - 80 * k, y - 110 * k, x + 80 * k, y], radius=20, fill=(170, 120, 70))
        for i in range(6):
            d.ellipse([x - 70 * k + i * 26 * k, y - 140 * k + (i % 2) * 14, x - 40 * k + i * 26 * k, y - 108 * k + (i % 2) * 14], fill=(220, 40, 80))
    elif name == "lightning":
        if int(t * 4) % 3 != 2:
            d.polygon([(x, y - 500 * k), (x - 60 * k, y - 230 * k), (x, y - 240 * k), (x - 50 * k, y), (x + 80 * k, y - 300 * k), (x + 10 * k, y - 290 * k), (x + 60 * k, y - 500 * k)], fill=(255, 240, 120))
    elif name == "cards":
        for i in range(3):
            xx = x - 80 * k + i * 60 * k
            d.rounded_rectangle([xx - 35 * k, y - 100 * k, xx + 35 * k, y], radius=8, fill=(245, 245, 250), outline=(60, 60, 80), width=3)
            d.text((xx, y - 50 * k), "♥♠♦"[i] if False else "AKQ"[i], font=font(int(40 * k)), fill=(200, 40, 50) if i != 1 else (20, 20, 30), anchor="mm")
    elif name == "bottle":
        d.rounded_rectangle([x - 40 * k, y - 140 * k, x + 40 * k, y], radius=16, fill=(120, 200, 140))
        d.rectangle([x - 15 * k, y - 190 * k, x + 15 * k, y - 140 * k], fill=(120, 200, 140))
    elif name == "balcony":
        d.rectangle([x - 160 * k, y - 600 * k, x + 160 * k, y], fill=(170, 150, 130))
        d.rectangle([x - 200 * k, y - 330 * k, x + 200 * k, y - 300 * k], fill=(200, 190, 170))
        for i in range(9):
            d.rectangle([x - 190 * k + i * 45 * k, y - 300 * k, x - 178 * k + i * 45 * k, y - 230 * k], fill=(200, 190, 170))
        d.rectangle([x - 200 * k, y - 236 * k, x + 200 * k, y - 220 * k], fill=(200, 190, 170))
    elif name == "rings":
        d.ellipse([x - 70 * k, y - 50 * k, x + 10 * k, y + 30 * k], outline=YEL, width=12)
        d.ellipse([x - 10 * k, y - 50 * k, x + 70 * k, y + 30 * k], outline=YEL, width=12)
    elif name == "school":
        d.rectangle([x - 200 * k, y - 250 * k, x + 200 * k, y], fill=(190, 170, 140))
        d.rectangle([x - 200 * k, y - 290 * k, x + 200 * k, y - 250 * k], fill=(150, 80, 60))
        d.text((x, y - 270 * k), "SZKOŁA", font=font(int(34 * k), True), fill=WHITE, anchor="mm")
        for i in range(4):
            d.rectangle([x - 170 * k + i * 95 * k, y - 210 * k, x - 120 * k + i * 95 * k, y - 150 * k], fill=(120, 160, 200))
    elif name == "board":
        d.rectangle([x - 300 * k, y - 300 * k, x + 300 * k, y], fill=(40, 80, 60), outline=(150, 110, 70), width=12)
        lines = txt.split("|")
        for i, l in enumerate(lines):
            d.text((x, y - 300 * k + 60 * k + i * 60 * k), l, font=font(int(40 * k)), fill=(235, 240, 230), anchor="mm")
    elif name == "bubble":
        f = font(int(40 * k), True)
        lines = txt.split("|")
        w = max(d.textlength(l, font=f) for l in lines) + 60
        h = 56 * k * len(lines) + 40
        d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=30, fill=(245, 245, 250))
        d.polygon([(x - 30, y + h / 2 - 2), (x + 10, y + h / 2 - 2), (x - 40, y + h / 2 + 40)], fill=(245, 245, 250))
        for i, l in enumerate(lines):
            d.text((x, y - h / 2 + 20 + 28 * k + i * 56 * k), l, font=f, fill=(20, 20, 30), anchor="mm")
    elif name == "planet":
        d.ellipse([x - 160 * k, y - 160 * k, x + 160 * k, y + 160 * k], fill=(200, 170, 120))
        d.ellipse([x - 60 * k, y - 100 * k, x - 10 * k, y - 50 * k], fill=(170, 140, 100))
        d.ellipse([x + 40 * k, y + 20 * k, x + 100 * k, y + 80 * k], fill=(170, 140, 100))
    elif name == "rose":
        d.line([(x, y), (x, y - 120 * k)], fill=(80, 160, 90), width=8)
        d.ellipse([x - 40 * k, y - 190 * k, x + 40 * k, y - 110 * k], fill=(230, 60, 80))
        d.ellipse([x - 18 * k, y - 170 * k, x + 18 * k, y - 134 * k], fill=(180, 30, 60))
    elif name == "roses":
        for i in range(7):
            P(d, t, "rose", x - 300 * k + i * 100 * k, y, 0.8 * k)
    elif name == "baobab":
        d.rectangle([x - 30 * k, y - 140 * k, x + 30 * k, y], fill=(130, 100, 70))
        d.ellipse([x - 90 * k, y - 230 * k, x + 90 * k, y - 120 * k], fill=(80, 150, 90))
    elif name == "fox":
        xx = x + 10 * math.sin(t * 2)
        d.ellipse([xx - 90 * k, y - 110 * k, xx + 70 * k, y - 30 * k], fill=(235, 130, 50))
        d.ellipse([xx + 40 * k, y - 170 * k, xx + 130 * k, y - 90 * k], fill=(235, 130, 50))
        d.polygon([(xx + 50 * k, y - 150 * k), (xx + 65 * k, y - 210 * k), (xx + 85 * k, y - 160 * k)], fill=(235, 130, 50))
        d.polygon([(xx + 95 * k, y - 160 * k), (xx + 115 * k, y - 215 * k), (xx + 128 * k, y - 150 * k)], fill=(235, 130, 50))
        d.polygon([(xx - 90 * k, y - 70 * k), (xx - 190 * k, y - 120 * k), (xx - 150 * k, y - 40 * k)], fill=(245, 245, 240))
        for dx in (-60, 30):
            d.rectangle([xx + dx * k, y - 40 * k, xx + (dx + 16) * k, y], fill=(200, 100, 40))
    elif name == "snake":
        pts = [(x - 200 * k + i * 20 * k, y - 20 * k - 18 * k * math.sin(i * 0.7 + t * 4)) for i in range(20)]
        d.line(pts, fill=(230, 200, 80), width=int(22 * k), joint="curve")
        d.ellipse([pts[-1][0] - 20 * k, pts[-1][1] - 20 * k, pts[-1][0] + 25 * k, pts[-1][1] + 20 * k], fill=(230, 200, 80))
    elif name == "dunes":
        d.pieslice([x - 500, y - 160, x + 100, y + 160], 180, 360, fill=(210, 180, 120))
        d.pieslice([x - 100, y - 120, x + 600, y + 120], 180, 360, fill=(225, 195, 135))
    elif name == "plane":
        d.polygon([(x - 160 * k, y - 40 * k), (x + 160 * k, y - 60 * k), (x + 180 * k, y - 20 * k), (x - 150 * k, y)], fill=(200, 200, 215))
        d.polygon([(x - 40 * k, y - 50 * k), (x + 60 * k, y - 140 * k), (x + 90 * k, y - 130 * k), (x + 40 * k, y - 40 * k)], fill=(170, 170, 190))
        d.line([(x + 170 * k, y - 50 * k), (x + 200 * k, y - 100 * k)], fill=(170, 170, 190), width=10)
    elif name == "sheep":
        d.ellipse([x - 80 * k, y - 120 * k, x + 80 * k, y - 30 * k], fill=(245, 245, 245))
        d.ellipse([x + 50 * k, y - 140 * k, x + 110 * k, y - 80 * k], fill=(80, 80, 90))
        for dx in (-50, 30):
            d.rectangle([x + dx * k, y - 40 * k, x + (dx + 14) * k, y], fill=(80, 80, 90))
    elif name == "anchor":
        c = (250, 250, 250)
        d.line([(x, y - 140 * k), (x, y + 40 * k)], fill=c, width=int(16 * k))
        d.polygon([(x - 80 * k, y - 60 * k), (x + 80 * k, y - 60 * k), (x, y - 160 * k)], outline=c, width=int(14 * k))
        d.arc([x - 90 * k, y - 50 * k, x + 90 * k, y + 70 * k], 0, 180, fill=c, width=int(16 * k))
    elif name == "wall":
        d.rectangle([x - 420 * k, y - 360 * k, x + 420 * k, y], fill=(150, 110, 90))
        for r in range(9):
            for c in range(11):
                xx = x - 420 * k + c * 80 * k + (40 * k if r % 2 else 0)
                d.rectangle([xx, y - 360 * k + r * 40 * k, xx + 76 * k, y - 324 * k + r * 40 * k], outline=(120, 85, 70), width=3)
    elif name == "monument":
        d.rectangle([x - 110 * k, y - 220 * k, x + 110 * k, y], fill=(150, 150, 160))
        stickman(d, x, y - 220 * k - 200 * 0.8 * k, s=0.8 * k, color=(110, 160, 150), pose=dict(ra=-1.2))
        d.rectangle([x - 70 * k, y - 160 * k, x + 70 * k, y - 100 * k], fill=(230, 60, 60) if txt != "off" else (150, 150, 160))
    elif name == "truck":
        d.rectangle([x - 200 * k, y - 220 * k, x + 80 * k, y - 50 * k], fill=(80, 90, 80))
        d.rectangle([x + 80 * k, y - 160 * k, x + 190 * k, y - 50 * k], fill=(80, 90, 80))
        d.rectangle([x + 110 * k, y - 145 * k, x + 175 * k, y - 100 * k], fill=(140, 180, 210))
        for dx in (-130, 120):
            d.ellipse([x + dx * k - 45 * k, y - 90 * k, x + dx * k + 45 * k, y], fill=(30, 30, 36))
    elif name == "boat":
        xx = x + 20 * math.sin(t)
        d.polygon([(xx - 220 * k, y - 80 * k), (xx + 220 * k, y - 80 * k), (xx + 170 * k, y), (xx - 170 * k, y)], fill=(150, 100, 70))
        d.rectangle([xx - 100 * k, y - 170 * k, xx + 60 * k, y - 80 * k], fill=(220, 210, 190))
        d.rectangle([xx + 70 * k, y - 270 * k, xx + 110 * k, y - 80 * k], fill=(60, 60, 70))
        for i in range(3):
            py = y - 300 * k - ((t * 60 + i * 40) % 120)
            d.ellipse([xx + 80 * k - 20, py - 20, xx + 100 * k + 20, py + 20], fill=(150, 150, 160))
    elif name == "river":
        d.rectangle([0, y - 40, 1080, y + 10], fill=(60, 90, 130))
        for i in range(8):
            xx = (i * 150 + t * 60) % 1100
            d.line([(xx, y - 20), (xx + 60, y - 20)], fill=(120, 160, 200), width=5)
    elif name == "jungle":
        for i in range(7):
            xx = x - 420 * k + i * 140 * k
            d.rectangle([xx - 10, y - 330 * k, xx + 10, y], fill=(90, 70, 50))
            for a in range(5):
                ang = -2.6 + a * 0.55 + 0.05 * math.sin(t * 2 + i)
                d.line([(xx, y - 330 * k), (xx + 120 * k * math.cos(ang), y - 330 * k + 80 * k * math.sin(ang))], fill=(50, 120, 70), width=18)
    elif name == "tusk":
        d.arc([x - 140 * k, y - 160 * k, x + 140 * k, y + 120 * k], 200, 330, fill=(245, 240, 220), width=int(36 * k))
    elif name == "stakes":
        for i in range(5):
            xx = x - 240 * k + i * 120 * k
            d.rectangle([xx - 8, y - 260 * k, xx + 8, y], fill=(110, 80, 50))
            d.ellipse([xx - 28 * k, y - 310 * k, xx + 28 * k, y - 254 * k], fill=(90, 80, 80))
    elif name == "crowd":
        for i in range(7):
            xx = x - 330 * k + i * 110 * k
            yy = y - 12 * abs(math.sin(t * 5 + i))
            stickman(d, xx, yy - 160 * k, s=0.62 * k, color=(150 + i * 10, 150, 190), pose=dict(la=2.4, ra=-2.4) if txt == "cheer" else None)
    elif name == "flag":
        d.rectangle([x - 6, y - 300 * k, x + 6, y], fill=(180, 180, 190))
        w = 6 * math.sin(t * 4)
        d.polygon([(x + 6, y - 300 * k), (x + 170 * k, y - 290 * k + w), (x + 170 * k, y - 230 * k + w), (x + 6, y - 240 * k)], fill=(250, 250, 250))
        d.polygon([(x + 6, y - 240 * k), (x + 170 * k, y - 230 * k + w), (x + 170 * k, y - 170 * k + w), (x + 6, y - 180 * k)], fill=(220, 40, 60))
    elif name == "mask":
        d.ellipse([x - 90 * k, y - 120 * k, x + 90 * k, y + 120 * k], fill=(240, 230, 210))
        d.ellipse([x - 50 * k, y - 50 * k, x - 15 * k, y - 15 * k], fill=(20, 20, 30))
        d.ellipse([x + 15 * k, y - 50 * k, x + 50 * k, y - 15 * k], fill=(20, 20, 30))
        d.arc([x - 50 * k, y + 10 * k, x + 50 * k, y + 80 * k], 200 if txt == "sad" else 20, 340 if txt == "sad" else 160, fill=(20, 20, 30), width=10)
    elif name == "pupa":
        d.ellipse([x - 110 * k, y - 90 * k, x + 10 * k, y + 70 * k], fill=(255, 190, 180))
        d.ellipse([x - 10 * k, y - 90 * k, x + 110 * k, y + 70 * k], fill=(255, 190, 180))
    elif name == "question":
        d.text((x, y + 8 * math.sin(t * 6)), "?", font=font(int(180 * k)), fill=RED, anchor="mm", stroke_width=6, stroke_fill=(10, 10, 16))
    elif name == "excl":
        d.text((x, y), "!", font=font(int(180 * k)), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=(10, 10, 16))
    elif name == "big":
        d.text((x, y), txt, font=font(int(110 * k)), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=(10, 10, 16))
    elif name == "text":
        d.text((x, y), txt, font=font(int(44 * k), True), fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=(10, 10, 16))
    elif name == "redtext":
        d.text((x, y), txt, font=font(int(56 * k), True), fill=RED, anchor="mm", stroke_width=4, stroke_fill=(10, 10, 16))
    elif name == "sun":
        r = 80 * k
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 210, 80))
        for i in range(10):
            a = i * math.pi / 5 + t * 0.6
            d.line([(x + 1.2 * r * math.cos(a), y + 1.2 * r * math.sin(a)), (x + 1.6 * r * math.cos(a), y + 1.6 * r * math.sin(a))], fill=(255, 210, 80), width=8)
    elif name == "clock":
        d.ellipse([x - 90 * k, y - 90 * k, x + 90 * k, y + 90 * k], fill=(240, 240, 248), outline=(60, 60, 80), width=8)
        a = t * 3
        d.line([(x, y), (x + 70 * k * math.sin(a), y - 70 * k * math.cos(a))], fill=(20, 20, 30), width=8)
        d.line([(x, y), (x, y - 45 * k)], fill=(20, 20, 30), width=10)
    elif name == "pope":
        stickman(d, x, y - 200 * k, s=k, color=(245, 245, 245), pose=dict(la=0.6, ra=-0.6))
        d.polygon([(x - 34 * k, y - 400 * k), (x + 34 * k, y - 400 * k), (x, y - 470 * k)], fill=(245, 245, 245))
        label(d, x, y - 500 * k, "PAPIEŻ", YEL, 30)
    elif name == "ring":
        d.ellipse([x - 90 * k, y - 90 * k, x + 90 * k, y + 90 * k], outline=YEL, width=int(26 * k))
        a = t * 2
        d.ellipse([x + 78 * k * math.cos(a) - 12, y + 78 * k * math.sin(a) - 12, x + 78 * k * math.cos(a) + 12, y + 78 * k * math.sin(a) + 12], fill=(255, 250, 220))
    elif name == "kite":
        yy = y + 18 * math.sin(t * 2.5 + x)
        d.polygon([(x, yy - 90 * k), (x + 65 * k, yy), (x, yy + 110 * k), (x - 65 * k, yy)], fill=(230, 80, 80))
        d.line([(x, yy - 90 * k), (x, yy + 110 * k)], fill=(120, 30, 30), width=5)
        d.line([(x, yy + 110 * k), (x + 30 * k, yy + 180 * k), (x - 10 * k, yy + 240 * k)], fill=(230, 230, 240), width=5)
    elif name == "elephant":
        g = (140, 145, 160)
        for dx in (-120, -50, 50, 110):
            d.rectangle([x + dx * k, y - 130 * k, x + (dx + 42) * k, y], fill=g)
        d.ellipse([x - 170 * k, y - 330 * k, x + 170 * k, y - 80 * k], fill=g)
        d.ellipse([x - 290 * k, y - 370 * k, x - 110 * k, y - 190 * k], fill=g)
        q = 14 * math.sin(t * 3)
        d.line([(x - 265 * k, y - 260 * k), (x - 300 * k, y - 150 * k), (x - 290 * k + q, y - 40 * k)], fill=g, width=int(44 * k), joint="curve")
        d.ellipse([x - 190 * k, y - 360 * k, x - 80 * k, y - 190 * k], fill=(115, 120, 136))
        d.ellipse([x - 250 * k, y - 310 * k, x - 232 * k, y - 292 * k], fill=(20, 20, 30))
        d.line([(x - 250 * k, y - 215 * k), (x - 340 * k, y - 190 * k)], fill=(245, 240, 220), width=int(14 * k))
    elif name == "lion":
        g = (225, 170, 80)
        for dx in (-110, -60, 70, 115):
            d.rectangle([x + dx * k, y - 110 * k, x + (dx + 32) * k, y], fill=g)
        d.ellipse([x - 140 * k, y - 220 * k, x + 160 * k, y - 80 * k], fill=g)
        d.ellipse([x - 270 * k, y - 360 * k, x - 60 * k, y - 150 * k], fill=(160, 90, 35))
        d.ellipse([x - 225 * k, y - 315 * k, x - 105 * k, y - 190 * k], fill=g)
        for dx in (-195, -145):
            d.ellipse([x + dx * k, y - 275 * k, x + (dx + 14) * k, y - 261 * k], fill=(20, 20, 30))
        d.polygon([(x - 178 * k, y - 240 * k), (x - 152 * k, y - 240 * k), (x - 165 * k, y - 224 * k)], fill=(70, 40, 25))
        w = 20 * math.sin(t * 3)
        d.line([(x + 150 * k, y - 170 * k), (x + 230 * k, y - 230 * k + w)], fill=g, width=int(14 * k))
        d.ellipse([x + 215 * k, y - 255 * k + w, x + 255 * k, y - 215 * k + w], fill=(160, 90, 35))
    elif name == "barrel":
        yy = y + 8 * math.sin(t * 3 + x)
        d.rounded_rectangle([x - 90 * k, yy - 130 * k, x + 90 * k, yy], radius=int(40 * k), fill=(150, 100, 60))
        for dy in (-105, -40):
            d.rectangle([x - 90 * k, yy + dy * k, x + 90 * k, yy + (dy + 14) * k], fill=(90, 90, 100))
    elif name == "sailboat":
        xx = x + 15 * math.sin(t)
        d.polygon([(xx - 190 * k, y - 60 * k), (xx + 190 * k, y - 60 * k), (xx + 130 * k, y), (xx - 130 * k, y)], fill=(150, 100, 70))
        d.rectangle([xx - 6 * k, y - 340 * k, xx + 6 * k, y - 60 * k], fill=(120, 80, 50))
        d.polygon([(xx + 14 * k, y - 330 * k), (xx + 14 * k, y - 90 * k), (xx + 150 * k, y - 90 * k)], fill=(235, 230, 215))
    elif name == "fish":
        yy = y + 14 * math.sin(t * 2.5)
        d.ellipse([x - 170 * k, yy - 60 * k, x + 150 * k, yy + 60 * k], fill=(80, 130, 200))
        d.polygon([(x + 130 * k, yy), (x + 230 * k, yy - 80 * k), (x + 230 * k, yy + 80 * k)], fill=(80, 130, 200))
        d.polygon([(x - 160 * k, yy - 14 * k), (x - 160 * k, yy + 14 * k), (x - 290 * k, yy)], fill=(60, 100, 160))
        d.polygon([(x - 60 * k, yy - 50 * k), (x + 50 * k, yy - 50 * k), (x + 10 * k, yy - 125 * k)], fill=(60, 100, 160))
        d.ellipse([x - 120 * k, yy - 24 * k, x - 100 * k, yy - 4 * k], fill=(10, 10, 20))
    elif name == "fishbone":
        c = (240, 240, 230)
        d.line([(x - 200 * k, y), (x + 190 * k, y)], fill=c, width=int(14 * k))
        for i in range(7):
            xx = x - 120 * k + i * 42 * k
            h = (78 - i * 8) * k
            d.line([(xx + 14 * k, y - h), (xx, y), (xx + 14 * k, y + h)], fill=c, width=int(10 * k))
        d.polygon([(x - 150 * k, y - 50 * k), (x - 150 * k, y + 50 * k), (x - 250 * k, y)], fill=c)
        d.ellipse([x - 190 * k, y - 16 * k, x - 170 * k, y + 4 * k], fill=(20, 20, 30))
        d.line([(x + 250 * k, y - 65 * k), (x + 190 * k, y), (x + 250 * k, y + 65 * k)], fill=c, width=int(12 * k))
    elif name == "fin":
        xx = x + 40 * math.sin(t * 1.6 + x)
        d.polygon([(xx - 60 * k, y), (xx + 60 * k, y), (xx + 40 * k, y - 120 * k)], fill=(130, 140, 155))
    else:
        raise KeyError(name)


# ------------------------------------------------------------------ silnik scen
def scene_fn(sc):
    def fn(d, t, t0):
        if "h" in sc:
            lines = sc["h"]
            cols = [YEL] + [WHITE] * (len(lines) - 2) + [RED] if len(lines) > 1 else [YEL]
            k = ease(t / 0.2)
            for i, (l, c) in enumerate(zip(lines, cols)):
                f = int((92 if i != len(lines) - 1 else 100) * (0.85 + 0.15 * k))
                while d.textlength(l, font=font(f)) > 800:
                    f -= 4
                d.text((CX, 440 + i * 115), l, font=font(f), fill=c, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        if "num" in sc:
            num_title(d, t, t0, sc["num"][0], sc["num"][1])
        if "n" in sc:
            note(d, sc["n"], 500, 50, sc.get("nc", WHITE))
        for o in sc.get("o", []):
            P(d, t, o[0], o[1], o[2], o[3] if len(o) > 3 else 1.0, o[4] if len(o) > 4 else "")
        draw_people(d, t, sc.get("p", []))
        for o in sc.get("o2", []):  # rekwizyty na wierzchu (np. korona na głowie)
            P(d, t, o[0], o[1], o[2], o[3] if len(o) > 3 else 1.0, o[4] if len(o) > 4 else "")
        if "mat" in sc:
            matura_card(d, t, t0, sc["mat"][0], sc["mat"][1], sc.get("ms", 76))
        if "q" in sc:
            quiz_card(d, t, t0, sc["q"][0], sc["q"][1], sc.get("a"))
        if "v" in sc:
            verdict_card(d, t, t0, **sc["v"])
        if "tab" in sc:
            table_card(d, t, t0, *sc["tab"])
        if "card" in sc:
            d.rounded_rectangle([70, 520, 850, 1200], radius=40, fill=(34, 30, 52), outline=YEL, width=6)
            d.text((CX, 600), sc["card"][0], font=font(44), fill=YEL, anchor="mm")
            for i, l in enumerate(sc["card"][1]):
                if t - t0 > 0.35 * i:
                    f = 70
                    while d.textlength(l.upper(), font=font(f)) > 700 and f > 36:
                        f -= 4
                    d.text((CX, 760 + i * 120), l.upper(), font=font(f), fill=WHITE, anchor="mm")
    return fn


def wrap(d, s, f, wmax):
    lines, cur = [], ""
    for wd in s.split(" "):
        test = (cur + " " + wd).strip()
        if d.textlength(test, font=f) <= wmax or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = wd
    return lines + [cur]


GREEN = (120, 235, 140)


def quiz_card(d, t, t0, nr, q, a):
    """Kartkówka: pytanie na górze karty, odpowiedź w zielonej ramce pod spodem."""
    d.rounded_rectangle([60, 420, 860, 1235], radius=40, fill=(34, 30, 52), outline=YEL, width=6)
    d.text((CX, 490), f"PYTANIE {nr}/5", font=font(46), fill=YEL, anchor="mm")
    sz = 66
    while True:
        ql = wrap(d, q, font(sz), 700)
        if len(ql) <= 3 or sz <= 46:
            break
        sz -= 4
    for i, l in enumerate(ql):
        d.text((CX, 590 + i * sz * 1.15), l, font=font(sz), fill=WHITE, anchor="mm")
    if a:
        k = ease(min(1, (t - t0) / 0.25))
        top = 860
        d.rounded_rectangle([95, top, 825, 1200], radius=30, fill=(22, 52, 34), outline=GREEN, width=5)
        d.text((CX, top + 50), "ODPOWIEDŹ", font=font(38), fill=GREEN, anchor="mm")
        az = 56
        while True:
            al = wrap(d, a, font(az), 660)
            if len(al) <= 4 or az <= 38:
                break
            az -= 4
        for i, l in enumerate(al):
            d.text((CX, top + 125 + i * az * 1.18), l, font=font(int(az * (0.8 + 0.2 * k))), fill=WHITE, anchor="mm")
    else:
        d.text((CX, 1040), "?", font=font(200), fill=(255, 100, 100), anchor="mm", stroke_width=6, stroke_fill=(10, 10, 16))
        d.text((CX, 1180), "znasz odpowiedź?", font=font(40, True), fill=(200, 200, 220), anchor="mm")


def fit(d, s, sz, wmax, rows, low=36):
    while True:
        ls = wrap(d, s, font(sz), wmax)
        if (len(ls) <= rows and all(d.textlength(l, font=font(sz)) <= wmax for l in ls)) or sz <= low:
            return ls, sz
        sz -= 4


def verdict_card(d, t, t0, top, q, lab, why, ok):
    """Karta prawda/fałsz: zdanie, potem werdykt z wyjaśnieniem."""
    col = GREEN if ok else RED
    d.rounded_rectangle([60, 420, 860, 1235], radius=40, fill=(34, 30, 52), outline=col if lab else YEL, width=8 if lab else 6)
    d.text((CX, 490), top, font=font(46), fill=YEL, anchor="mm")
    ls, sz = fit(d, "„" + q + "”", 76, 720, 3)
    for i, l in enumerate(ls):
        d.text((CX, 610 + i * sz * 1.15), l, font=font(sz), fill=WHITE, anchor="mm")
    if lab:
        k = ease(min(1, (t - t0) / 0.18))
        d.rounded_rectangle([110, 880, 810, 1050], radius=30, fill=col)
        d.text((CX, 965), lab, font=font(int(120 * (1.35 - 0.35 * k))), fill=(16, 14, 24), anchor="mm")
        ls, sz = fit(d, why, 56, 700, 2)
        for i, l in enumerate(ls):
            d.text((CX, (1140 if len(ls) == 1 else 1110) + i * sz * 1.15), l, font=font(sz), fill=WHITE, anchor="mm")
    else:
        d.text((CX, 1040), "?", font=font(int(200 + 16 * math.sin(t * 8))), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=(10, 10, 16))


def table_card(d, t, t0, head, rows, shown):
    """Tabelka do zrzutu ekranu; shown = ile wierszy widać, ostatni jest podświetlony (9 = wszystkie)."""
    d.rounded_rectangle([60, 420, 860, 1235], radius=40, fill=(34, 30, 52), outline=YEL, width=6)
    _, hs = fit(d, head, 46, 740, 1, 30)
    d.text((CX, 480), head, font=font(hs), fill=YEL, anchor="mm")
    for i, (a, b) in enumerate(rows[:shown]):
        y = 535 + i * 230
        on = shown > len(rows) or i == shown - 1
        d.rounded_rectangle([90, y, 830, y + 212], radius=26, fill=(58, 50, 88) if on else (44, 39, 66), outline=YEL if on and shown <= len(rows) else None, width=5)
        d.text((CX, y + 48), a, font=font(50), fill=YEL, anchor="mm")
        ls, sz = fit(d, b, 48, 690, 2, 34)
        for j, l in enumerate(ls):
            d.text((CX, y + (135 if len(ls) == 1 else 108) + j * sz * 1.2), l, font=font(sz), fill=WHITE, anchor="mm")


def build(name, ws):
    hdr, keys = REELS[name]
    bg = grad()
    pick = L.scenes(ws, [(w, n, scene_fn(sc)) for w, n, sc in keys] + ([] if name.endswith("_hit") else [("Zapisz", 1, cta_end)]))

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), hdr, font=font(32, True), fill=(170, 166, 200), anchor="mm")
        fn, t0 = pick(t)
        fn(d, t, t0)
        caption(img, ws, t)
        return img
    return draw


from lektury_dane import REELS, PRIMARY  # noqa: E402
from lektury_nowe import REELS as _NOWE  # noqa: E402  (19.12: serie „w 1 minutę” i „kartkówka”)
REELS.update(_NOWE)

if __name__ == "__main__":
    name = sys.argv[1]
    voice = f"{L.OUT}/{name}_voice.mp3"
    ws = words(voice)
    dur = ws[-1][2] + 0.3
    draw = build(name, ws)
    base = name.rstrip("23")
    if name.endswith("_kart"):
        L.PROMISE = "5 PYTAŃ Z KARTKÓWKI + ODPOWIEDZI"
    elif name.endswith("_hit"):
        import lektury_hity as H
        L.PROMISE, L.BOOKMARK = H.PROMISE[name], H.BOOK[name]
    elif name.endswith("_min"):
        L.PROMISE = "CAŁA LEKTURA: OD POCZĄTKU DO KOŃCA"
    elif base in PRIMARY:
        L.PROMISE = "NA KOŃCU: CO ZAPAMIĘTAĆ NA SPRAWDZIAN"
    L.v2_render(name, ws, dur, draw)
