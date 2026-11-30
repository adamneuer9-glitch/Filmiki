#!/usr/bin/env python3
"""1.12 VintedTips (format: słowo do wyszukiwarki + cena z prawdziwego zamówienia).
V12 Peak Performance, V13 buty, V14 bomber (+CTA). Użycie: reels_0112v.py v12 v13 v14"""
import os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W
from reels_2711 import dark_bg, VBG1, VBG2, PINK, fix
from reels_3011v import hook, rows, stream, outro, finish, text, ease

D = "/home/user/Filmiki/rolki/0112v"


def make(name, audio, repl, title, hook_card, price, rows_head, items, t_rows, t_stream, stream_cards, rng, t_zap, t_obs, t_cta=None):
    a = f"{D}/{audio}.mp3"
    ws = fix(anim.words(a), repl)
    dur = ws[-1][2] + 0.4
    T = lambda i: ws[i][1]
    bg = dark_bg(VBG1, VBG2)
    its = [(w, s, p, T(i)) for w, s, p, i in items]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        if t < T(t_rows):
            hook(img, d, t, title, hook_card, price)
        elif t < T(t_stream):
            rows(d, t, rows_head, its)
        elif t < T(t_cta if t_cta else t_zap):
            stream(img, d, t, T(t_stream), "CENY Z MOICH ZAMÓWIEŃ", rng, stream_cards)
        elif t_cta and t < T(t_zap):
            kk = ease((t - T(t_cta)) / 0.25)
            text(d, (W // 2, 300), "WIĘCEJ TRIKÓW", int(90 * (0.75 + 0.25 * kk)), (240, 240, 240), stroke=4)
            text(d, (W // 2, 450), "PORADNIK W BIO", int(110 * (0.75 + 0.25 * kk)), PINK, stroke=5)
            d.rounded_rectangle([170, 580, 910, 690], radius=55, fill=(245, 245, 245))
            text(d, (W // 2, 635), "linktr.ee/vintedTips", 54, (25, 25, 25))
        else:
            outro(d, t, T(t_zap), T(t_obs), "te słowa")
        return finish(img, ws, t, r)
    anim.render(dur, draw, a, f"{D}/{name}_full.mp4")


def v12():
    make("V12_peak_performance", "v12_peak",
         {0: "99 zł", 1: "", 2: "", 4: "Peak", 5: "Performance.", 10: "Takki", 13: "Jachetă", 16: "Přechodová", 21: "kurtka",
          31: "99", 32: "", 34: "133", 35: "", 36: ""},
         "PEAK PERFORMANCE", 37, "99 ZŁ", "WPISZ ZAMIAST „KURTKA”:",
         [("TAKKI", "po fińsku · kurtka", "99 zł", 10), ("JACHETĂ", "po rumuńsku · kurtka", "106 zł", 13),
          ("PŘECHODOVÁ BUNDA", "po czesku · przejściowa", "103 zł", 16), ("JAKKE", "po norwesku · kurtka", "133 zł", 23)],
         6, 26, [37, 50, 52, 13], "99–133 ZŁ", 38, 41)


def v13():
    make("V13_buty_po_obcemu", "v13_buty",
         {9: "Čižmy", 16: "Topánky", 21: "Tapkutės", 22: "po litewsku,"},
         "BOTKI", 25, "65 ZŁ", "BUTY PO OBCEMU:",
         [("ČIŽMY", "po słowacku · kozaki, botki", "65 zł", 9), ("TOPÁNKY", "po słowacku · buty", "30 zł", 16),
          ("TAPKUTĖS", "po litewsku · kapcie, klapki", "52 zł", 21)],
         4, 27, [25, 28, 39], "30–65 ZŁ", 36, 39)


def v14():
    make("V14_bomber", "v14_bomber",
         {6: "Bomberjacka", 7: "", 10: "Joped", 11: "", 16: "Sort", 17: "vinterjakke", 18: "", 29: "90", 31: "146", 32: "", 33: ""},
         "KURTKA BOMBER", 51, "90 ZŁ", "WPISZ W WYSZUKIWARKĘ:",
         [("BOMBERJACKA", "po szwedzku · bomberka", "146 zł", 6), ("JOPED", "po estońsku · kurtki", "90 zł", 10),
          ("SORT VINTERJAKKE", "po duńsku · czarna zimowa", "112 zł", 16)],
         5, 24, [51, 9, 15], "90–146 ZŁ", 41, 44, t_cta=35)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
