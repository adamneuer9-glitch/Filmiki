#!/usr/bin/env python3
"""VintedTips 6–8.12: TEST HOOKÓW (audyt 5.12: przegrywamy 1–2 s, 43–55% po 2 s vs hity 62–63%).
Jedna zmienna: pierwsze zdanie + nagłówek 1. ekranu (A zagadka / B korzyść-instrukcja / C sekret).
Stałe: montaż (pełny ekran, duże zdjęcie z zamówienia, naklejka z ceną od 1. klatki), tempo lektora 1,1,
środek scenariusza, długość ~20–22 s, CTA „Napisz SŁOWA”, muzyka, napisy.
Rozkład: 9 przedmiotów, każdy typ hooka 3 razy, każdy typ raz w każdym slocie (kwadrat łaciński).
Użycie: reels_0612h.py h1 h2 ... (PREV=katalog -> podgląd zamiast renderu)"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import ease, text
import reels_0412n as R
from reels_0412n import T, run, prep, searchbar, outro, fitsize, YEL
from reels_2711 import PINK, WHITE, GREEN, TEAL, GREY
from reels_v2 import put_photo, sticker, headline, card as order_card, CX

D = "/home/user/Filmiki/rolki/0612h"
R.D = D
TEMPO = 1.1
P = json.load(open(f"{D}/prompts.json"))

TITLE = {  # tytuł oferty jak na karcie zamówienia (dowód)
    "h1": "The North Face tuulitakki", "h2": "Přechodová bunda Peak performance", "h3": "North Face dunvest",
    "h4": "Bluza de barbati Ralph Lauren", "h5": "North face vinterjakke", "h6": "Moncler šilta striukė",
    "h7": "Dior stilīgi", "h8": "Brunello Cucinelli alpaca blend seelik", "h9": "Isabel Marant gröna sneakers"}
PL = {
    "h1": "wiatrówka north face", "h2": "kurtka peak performance", "h3": "kamizelka north face",
    "h4": "bluza męska ralph lauren", "h5": "kurtka zimowa north face", "h6": "kurtka moncler",
    "h7": "botki dior", "h8": "spódnica brunello", "h9": "sneakersy isabel marant"}
OUT = {k: f"H{k[1]}_{v['hook']}_{v['word'].replace('ė','e').replace('ī','i').replace('ö','o')}" for k, v in P.items()}


def hook_lines(v):
    pr, br = f"{v['price']} ZŁ", v["brand"]
    if v["hook"] == "A":
        return f"{pr} ZA {br}", "przez 1 słowo w tytule"
    if v["hook"] == "B":
        return "WPISZ TO 1 SŁOWO", f"{br} za {pr}"
    return "NIKT TEGO NIE WPISUJE", f"{br} za {pr}"


def make(k):
    v = P[k]
    audio, ws = prep(k, TEMPO)
    t_word = T(ws, "To", after=T(ws, "Vinted") if v["hook"] != "A" else T(ws, "tytule"))
    t_po, t_sp = T(ws, "Po", after=t_word), T(ws, "Sprzedający")
    t_pl, t_wiec = T(ws, "Polacy"), T(ws, "więc")
    t_dow, t_cta = T(ws, "Dowód"), T(ws, "Napisz")
    l1, l2 = hook_lines(v)
    n, price = v["zam"], f"{v['price']} ZŁ"
    oc = outro("slowa")

    def draw(img, d, t):
        if t >= t_cta:
            oc(img, d, t, t_cta); return
        if t < t_word:  # HOOK: zdjęcie + cena od 1. klatki, nagłówek zależny od wariantu
            headline(d, l1, l2, t, 0)
            x, y, w, h = put_photo(img, n, t, 0, cy=830, h=660)
            sticker(img, price, x + w - 30, y + h - 60, t, -0.2, size=118, col=GREEN)
            return
        if t < t_sp:  # SŁOWO
            text(d, (CX, 280), "WPISZ NA VINTED", 80, WHITE, stroke=5)
            searchbar(d, 360, v["word"], t, t_word + 0.3)
            if t >= t_po:
                k2 = ease((t - t_po) / 0.25)
                text(d, (CX, 600), f"po {v['lang']}:", 58, GREY, stroke=3)
                text(d, (CX, 700), v["meaning"].upper(), int(fitsize(d, v["meaning"].upper(), 104) * (0.75 + 0.25 * k2)), YEL, stroke=6)
            put_photo(img, n, t, t_word, cy=1080, h=380)
            return
        if t < t_dow:  # DLACZEGO DZIAŁA
            text(d, (CX, 300), "SPRZEDAJĄCY PISZE:", 62, WHITE, stroke=4)
            searchbar(d, 370, TITLE[k][:28], t, t_sp, typing=False)
            if t >= t_pl:
                text(d, (CX, 610), "POLACY SZUKAJĄ:", 62, WHITE, stroke=4)
                searchbar(d, 680, PL[k], t, t_pl + 0.2)
            if t >= t_wiec:
                k2 = ease((t - t_wiec) / 0.25)
                text(d, (CX, 930), "WIDZI MAŁO KTO", int(96 * (0.75 + 0.25 * k2)), PINK, stroke=6)
                text(d, (CX, 1045), "= mniej konkurencji", 56, TEAL, stroke=3)
            return
        # DOWÓD
        text(d, (CX, 290), "DOWÓD", 110, WHITE, stroke=6)
        x, y, w, h = put_photo(img, n, t, t_dow, cy=700, h=520)
        sticker(img, price, x + w - 30, y + h - 50, t, t_dow, size=100, col=GREEN)
        c = order_card(n, 820)
        p = ease((t - t_dow) / 0.25)
        img.paste(c, (CX - 410, 1010 + int((1 - p) * 200)))
        text(d, (CX, 1010 + c.height + 40), "↑ moje prawdziwe zamówienie", 36, (190, 190, 195), bold=True)

    run(k, ws, audio, draw, OUT[k])


if __name__ == "__main__":
    for nm in sys.argv[1:]:
        make(nm)
