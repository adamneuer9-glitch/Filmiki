#!/usr/bin/env python3
"""28.11 popołudnie: GłódSukcesu, 3 rolki z drążkiem (funnel: darmowe wyzwanie -> Reset głowy).
Usage: reels_2811b.py a|b|c"""
import math, os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, stickman, word_pop, find
from reels_2711 import dark_bg, RED, WHITE, GREY, DIM, cross

D = os.path.join(os.path.dirname(__file__), "..", "rolki", "2811b")
os.makedirs(D, exist_ok=True)
CX = 460


def bar_reel(name, l1, l2, badge, names, keys, t_you_key, cta_key, cta1, cta2):
    a = f"{D}/{name}.mp3"
    ws = anim.words(a)
    dur = ws[-1][2] + 0.5
    drops = [(find(ws, k) or 0) + 1.0 for k in keys]
    t_zost, t_cta = find(ws, t_you_key), find(ws, cta_key)
    xs = [160, 320, 480, 640, 795]
    bar_y, s = 760, 0.7
    hip0 = bar_y + 150 * s + 2 * 82 * s * 0.97 + 4
    bg = dark_bg()

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        k = ease(t / 0.3)
        text(d, (CX, 345), l1, int(84 * (0.8 + 0.2 * k)), WHITE)
        text(d, (CX, 440), l2, int(84 * (0.8 + 0.2 * k)), RED)
        d.rounded_rectangle([CX - 150, 500, CX + 150, 548], radius=24, fill=(60, 60, 64))
        text(d, (CX, 524), badge, 28, WHITE)
        d.rounded_rectangle([60, bar_y - 12, 860, bar_y + 12], radius=12, fill=(200, 200, 200))
        for px in (70, 850):
            d.rectangle([px - 10, bar_y, px + 10, 1330], fill=(110, 110, 110))
        for i, (x, nm) in enumerate(zip(xs, names)):
            fallen = i < 4 and t >= drops[i]
            col = WHITE if nm == "TY" else GREY
            sway = 8 * math.sin(t * 1.7 + i * 1.3)
            hy = hip0
            pose = dict(la=math.pi - 0.2, ra=math.pi + 0.2, ll=0.12 + 0.05 * math.sin(t * 2 + i), rl=-0.12)
            if fallen:
                ft = t - drops[i]
                hy = hip0 + 0.5 * 5200 * ft * ft
                pose.update(la=math.pi - 0.9 - 2.5 * ft, ra=math.pi + 0.9 + 2.5 * ft, ll=0.5, rl=-0.5)
            if hy < H + 300:
                stickman(d, x + sway, hy, s, col, pose)
            lab = (RED if nm == "TY" else WHITE) if not fallen else DIM
            if nm == "TY" and t_zost and t >= t_zost:
                lab = RED
            text(d, (x, 1300), nm, 20 if len(nm) > 9 else (24 if len(nm) > 6 else 32), lab)
            if fallen:
                cross(d, x, 1250, 1.0, RED)
        if t_cta and t >= t_cta:
            k2 = ease((t - t_cta) / 0.3)
            text(d, (CX, 1400), cta1, int(84 * (0.7 + 0.3 * k2)), RED, stroke=5)
            text(d, (CX, 1490), cta2, 34, WHITE)
        else:
            word_pop(img, ws, t, 1450, WHITE, size=88)
        return img
    anim.render(dur, draw, a, f"{D}/{name}_voice.mp4")


def a():
    bar_reel("ga", "KTO WYTRZYMA", "7 DNI?", "DARMOWE WYZWANIE",
             ["WYMÓWKI", "STRACH", "LENISTWO", "TELEFON", "TY"],
             ["wymowki", "strach", "lenistwo", "telefon"], "zostajesz", "darmowe",
             "LINK W BIO", "darmowe wyzwanie 7 dni")


def b():
    bar_reel("gb", "KTO WYTRZYMA", "DO WIECZORA?", "RESET GŁOWY",
             ["STRES", "ZMĘCZENIE", "CHAOS", "OVERTHINKING", "TY"],
             ["stres", "zmeczenie", "chaos", "overthinking"], "zostajesz", "reset",
             "LINK W BIO", "Reset głowy – 21 dni")


def c():
    bar_reel("gc", "CO CIĘ", "ZATRZYMUJE?", "START: 7 DNI",
             ["ODKŁADANIE", "PERFEKCJONIZM", "PORÓWNYWANIE", "BRAK PLANU", "TY"],
             ["odkladanie", "perfekcjonizm", "porownywanie", "brak"], "zostajesz", "darmowego",
             "LINKI W BIO", "7 dni za darmo → Reset głowy")


def d1():
    bar_reel("d1", "KTO ZOSTANIE", "30 DNI?", "4 ZASADY",
             ["WYMÓWKI", "STRACH", "LENISTWO", "TELEFON", "TY"],
             ["wymowki", "strach", "lenistwo", "telefon"], "zostajesz", "zapisz",
             "ZAPISZ TO", "i zacznij dzisiaj")


def j1():
    bar_reel("j1", "KTO ZOSTANIE", "Z PENSJĄ?", "4 ZASADY",
             ["IMPULSY", "PROMOCJE", "SUBSKRYPCJE", "DROBNE", "TY"],
             ["impuls", "promocje", "subskrypcje", "drobne"], "zostajesz", "zapisz",
             "ZAPISZ TO", "przed następną wypłatą")


def j2():
    bar_reel("j2", "TWOJE PORANKI", "TO CHAOS?", "4 ZASADY",
             ["DRZEMKA", "TELEFON", "CHAOS", "BRAK PLANU", "TY"],
             ["drzemka", "telefon", "chaos", "brak"], "zostajesz", "darmowe",
             "LINK W BIO", "darmowe wyzwanie 7 dni")


def j3():
    bar_reel("j3", "NIE MOŻESZ SIĘ", "WYŁĄCZYĆ?", "4 ZASADY",
             ["ROZMYŚLANIE", "ZMĘCZENIE", "HAŁAS", "BEZSENNOŚĆ", "TY"],
             ["rozmyslanie", "zmeczenie", "halas", "bezsennosc"], "zostajesz", "reset",
             "LINK W BIO", "Reset głowy – 21 dni")


def k1():
    bar_reel("k1", "ZAKŁAD:", "DOTRWASZ?", "PENSJA DO 1.",
             ["IMPULSY", "PROMOCJE", "SUBSKRYPCJE", "DROBNE", "TY"],
             ["impuls", "promocje", "subskrypcje", "drobne"], "zostajesz", "napisz",
             "NAPISZ NUMER", "którą zrobisz pierwszą?")


def k2():
    bar_reel("k2", "ZAKŁAD:", "BEZ EKRANU?", "RANO · ZAKŁAD NA JUTRO",
             ["DRZEMKA", "TELEFON", "CHAOS", "BRAK PLANU", "TY"],
             ["drzemka", "telefon", "chaos", "brak"], "zostajesz", "darmowe",
             "LINK W BIO", "darmowe wyzwanie 7 dni")


def k3():
    bar_reel("k3", "ZASNĄĆ W", "10 MINUT?", "4 ZASADY",
             ["ROZMYŚLANIE", "ZMĘCZENIE", "HAŁAS", "BEZSENNOŚĆ", "TY"],
             ["rozmyslanie", "zmeczenie", "halas", "bezsennosc"], "zostajesz", "reset",
             "LINK W BIO", "Reset głowy – 21 dni")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
