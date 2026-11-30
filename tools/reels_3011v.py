#!/usr/bin/env python3
"""30.11 VintedTips: format zwycięzcy (North Face 76 zł: 59 tys. wyśw.) = kwota z prawdziwego zamówienia + słowa do wyszukiwarki.
V9 puchowe cz.2, V10 swetry po obcemu, V11 ogłoszenia bez marki (+CTA poradnik). Użycie: reels_3011v.py v9 v10 v11"""
import os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, word_pop
from reels_2711 import dark_bg, RED, WHITE, GREY, PINK, TEAL, GREEN, VBG1, VBG2, fix
from reels_2811 import narrator, card
from reels_vt_zagranica_oryginal import paste_card

D = "/home/user/Filmiki/rolki/3011v"


def fit(d, s, size, maxw):
    while d.textlength(s, font=anim.font(size)) > maxw and size > 30:
        size -= 2
    return size


def hook(img, d, t, title, n, price, t_price=0.0):
    kk = ease(t / 0.25)
    text(d, (W // 2, 230), title, int(84 * (0.75 + 0.25 * kk)), WHITE, stroke=4)
    paste_card(img, n, 320, p=(t - 0.15) / 0.3)
    if t >= t_price:
        k2 = ease((t - t_price) / 0.2)
        text(d, (W // 2, 700), price, int(160 * (0.7 + 0.3 * k2)), PINK, stroke=6)


def rows(d, t, header, items, y0=265, step=175):
    text(d, (W // 2, 200), header, fit(d, header, 54, W - 140), PINK)
    for i, (wd, sub, price, tt) in enumerate(items):
        if t >= tt:
            p = ease((t - tt) / 0.25)
            y = y0 + i * step
            d.rounded_rectangle([90, y, 90 + int((W - 180) * p), y + 155], radius=34, fill=(34, 38, 44))
            if p > 0.9:
                text(d, (130, y + 58), wd, fit(d, wd, 62, 545), WHITE, anchor="lm")
                text(d, (130, y + 120), sub, 30, (170, 170, 170), anchor="lm", bold=True)
                d.rounded_rectangle([700, y + 33, 990, y + 123], radius=45, fill=TEAL)
                text(d, (845, y + 78), price, 44, WHITE)


def stream(img, d, t, t0, head, sub, cards):
    kk = ease((t - t0) / 0.25)
    text(d, (W // 2, 215), head, int(64 * (0.8 + 0.2 * kk)), WHITE, stroke=3)
    text(d, (W // 2, 295), sub, int(64 * (0.8 + 0.2 * kk)), PINK, stroke=3)
    base = int((t - t0) / 0.9)
    for j in range(3):
        paste_card(img, cards[(base + j) % len(cards)], 370 + j * 190, width=740)


def outro(d, t, t_zap, t_obs, zap_sub):
    if t < t_obs:
        kk = ease((t - t_zap) / 0.25)
        text(d, (W // 2, 380), "ZAPISZ", int(170 * (0.7 + 0.3 * kk)), PINK, stroke=6)
        text(d, (W // 2, 560), zap_sub, 60, WHITE)
    else:
        kk = ease((t - t_obs) / 0.25)
        text(d, (W // 2, 380), "OBSERWUJ", int(150 * (0.7 + 0.3 * kk)), PINK, stroke=6)
        text(d, (W // 2, 540), "jutro kolejny trik", 60, WHITE)


def finish(img, ws, t, r):
    word_pop(img, ws, t, 1030, PINK, size=116)
    narrator(img, t, r)
    return img


def v9():
    a = f"{D}/v9_puchowe.mp3"
    ws = fix(anim.words(a), {12: "Dunjakke", 15: "Untuvatakki", 20: "Vinterjakke", 22: "talvitakki."})
    dur = ws[-1][2] + 0.4
    T = lambda i: ws[i][1]
    bg = dark_bg(VBG1, VBG2)
    items = [("DUNJAKKE", "po norwesku · puchowa", "211 zł", T(12)), ("UNTUVATAKKI", "po fińsku · puchowa", "168 zł", T(15)),
             ("VINTERJAKKE", "po norwesku · zimowa", "118 zł", T(20)), ("TALVITAKKI", "po fińsku · zimowa", "104 zł", T(22))]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        if t < T(8):
            hook(img, d, t, "THE NORTH FACE", 32, "118 ZŁ")
            if t >= T(6):
                d.rounded_rectangle([W // 2 - 110, 830, W // 2 + 110, 890], radius=30, fill=(60, 60, 66))
                text(d, (W // 2, 860), "CZĘŚĆ 2", 34, WHITE)
        elif t < T(23):
            rows(d, t, "ZAMIAST „KURTKA PUCHOWA” WPISZ:", items)
        elif t < T(32):
            stream(img, d, t, T(23), "CENY Z MOICH ZAMÓWIEŃ", "104–211 ZŁ", [49, 19, 32, 18])
        else:
            outro(d, t, T(32), T(35), "te 4 słowa")
        return finish(img, ws, t, r)
    anim.render(dur, draw, a, f"{D}/V9_puchowe_cz2_full.mp4")


def v10():
    a = f"{D}/v10_swetry.mp3"
    ws = fix(anim.words(a), {6: "Swetry", 11: "Tröja", 14: "Stickad", 15: "tröja", 17: "sweter", 20: "Džemperis", 25: "barbati"})
    dur = ws[-1][2] + 0.4
    T = lambda i: ws[i][1]
    bg = dark_bg(VBG1, VBG2)
    items = [("TRÖJA", "po szwedzku · sweter", "65 zł", T(11)), ("STICKAD TRÖJA", "po szwedzku · z dzianiny", "65 zł", T(14)),
             ("DŽEMPERIS", "po litewsku · sweter", "109 zł", T(20)), ("BLUZA DE BARBATI", "po rumuńsku · męska bluza", "58 zł", T(23))]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        if t < T(11):
            hook(img, d, t, "RALPH LAUREN", 33, "58 ZŁ")
            if t >= T(6):
                text(d, (W // 2, 870), "SWETRY SZUKAJ PO OBCEMU", 50, WHITE, stroke=3)
        elif t < T(31):
            rows(d, t, "WPISZ W WYSZUKIWARKĘ:", items)
        elif t < T(40):
            stream(img, d, t, T(31), "CENY Z MOICH ZAMÓWIEŃ", "58–109 ZŁ", [33, 36, 35, 7])
        else:
            outro(d, t, T(40), T(43), "te 4 słowa")
        return finish(img, ws, t, r)
    anim.render(dur, draw, a, f"{D}/V10_swetry_po_obcemu_full.mp4")


def v11():
    a = f"{D}/v11_bez_marki.mp3"
    ws = fix(anim.words(a), {10: "Trik.", 47: "poradniku"})
    dur = ws[-1][2] + 0.4
    T = lambda i: ws[i][1]
    bg = dark_bg(VBG1, VBG2)
    steps = [("Wpisz samą kategorię", "np. „kurtka puchowa”", T(11)), ("Sortuj od najnowszych", "jesteś pierwszy", T(19)),
             ("Patrz na zdjęcia", "logo i metka zdradzą markę", T(22))]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        if t < T(10):
            hook(img, d, t, "KURTKA PUCHOWA", 42, "36 ZŁ")
            if t >= T(5):
                k2 = ease((t - T(5)) / 0.25)
                text(d, (W // 2, 870), "W TYTULE BEZ MARKI", int(58 * (0.8 + 0.2 * k2)), RED, stroke=3)
        elif t < T(38):
            text(d, (W // 2, 200), "TRIK:", 56, PINK)
            for k, (ti, su, tt) in enumerate(steps):
                if t >= tt:
                    card(d, 270 + k * 180, str(k + 1), ti, su, p=ease((t - tt) / 0.25), numcol=GREEN)
        elif t < T(44):
            stream(img, d, t, T(38), "BEZ MARKI W TYTULE", "MNIEJ KONKURENCJI", [42, 30, 41])
        elif t < T(49):
            kk = ease((t - T(44)) / 0.25)
            text(d, (W // 2, 300), "WIĘCEJ TRIKÓW", int(90 * (0.75 + 0.25 * kk)), WHITE, stroke=4)
            text(d, (W // 2, 450), "PORADNIK W BIO", int(110 * (0.75 + 0.25 * kk)), PINK, stroke=5)
            d.rounded_rectangle([170, 580, 910, 690], radius=55, fill=(245, 245, 245))
            text(d, (W // 2, 635), "linktr.ee/vintedTips", 54, (25, 25, 25))
        else:
            outro(d, t, T(49), T(50), "żeby nie zapomnieć")
        return finish(img, ws, t, r)
    anim.render(dur, draw, a, f"{D}/V11_bez_marki_full.mp4")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
