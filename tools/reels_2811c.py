#!/usr/bin/env python3
"""29.11 VintedTips: V7b (oryginał czy podróbka, nowy hook z kwotą + outro 'Zapisz / Obserwuj, jutro kolejny trik'),
V8 (negocjuj: zaproponuj cenę, kwoty podane jako PRZYKŁAD). Użycie: reels_2811c.py v7b v8"""
import os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, word_pop
from reels_2711 import dark_bg, RED, WHITE, GREY, PINK, TEAL, GREEN, VBG1, VBG2, fix
from reels_2811 import narrator, card
from reels_vt_zagranica_oryginal import paste_card

D = "/home/user/Filmiki/rolki/2811"


def v7b():
    a = f"{D}/v7b_oryginal.mp3"
    ws = fix(anim.words(a), {0: "200 zł", 1: "", 5: "Oryginał", 26: "Oryginał", 43: "dobra cena"})
    ws = [w for w in ws if w[0]]
    # indices shift by 1 after dropping the empty word (index 1)
    g = lambda i: ws[i - 1 if i > 1 else i]
    dur = ws[-1][2] + 0.4
    tm = [g(11)[1], g(20)[1], g(32)[1], g(41)[1]]
    t_or, t_zap, t_obs = g(5)[1], g(47)[1], g(51)[1]
    bg = dark_bg(VBG1, VBG2)
    items = [("Metka w środku", "równe szwy, kod produktu"), ("Kod w Google", "oryginał ma zdjęcia i opis"),
             ("Zdjęcie metki z bliska", "odmawia? uciekaj"), ("Zbyt dobra cena", "często podróbka")]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        if t < tm[0]:
            kk = ease(t / 0.25)
            text(d, (W // 2, 250), "200 ZŁ", int(190 * (0.7 + 0.3 * kk)), PINK, stroke=7)
            text(d, (W // 2, 390), "ZA LUKSUSOWĄ MARKĘ", 60, WHITE, stroke=3)
            for j, n in enumerate([21, 11]):
                paste_card(img, n, 470 + j * 185, p=(t - 0.3 - j * 0.25) / 0.3, width=860)
            if t >= t_or:
                k2 = ease((t - t_or) / 0.25)
                text(d, (W // 2, 950), "ORYGINAŁ CZY PODRÓBKA?", int(58 * (0.8 + 0.2 * k2)), RED, stroke=3)
        elif t < t_zap:
            text(d, (W // 2, 200), "SPRAWDŹ ZANIM KUPISZ:", 56, PINK)
            for k, (ti, su) in enumerate(items):
                if t >= tm[k]:
                    card(d, 270 + k * 180, str(k + 1), ti, su, p=ease((t - tm[k]) / 0.25), numcol=PINK if k < 3 else RED)
        elif t < t_obs:
            kk = ease((t - t_zap) / 0.25)
            text(d, (W // 2, 380), "ZAPISZ", int(170 * (0.7 + 0.3 * kk)), PINK, stroke=6)
            text(d, (W // 2, 560), "żeby nie wpaść", 60, WHITE)
        else:
            kk = ease((t - t_obs) / 0.25)
            text(d, (W // 2, 380), "OBSERWUJ", int(150 * (0.7 + 0.3 * kk)), PINK, stroke=6)
            text(d, (W // 2, 540), "jutro kolejny trik", 60, WHITE)
        word_pop(img, ws, t, 1030, PINK, size=116)
        narrator(img, t, r)
        return img
    anim.render(dur, draw, a, f"{D}/V7_oryginal_v2_full.mp4")


def v8():
    a = f"{D}/v8_negocjuj.mp3"
    ws = fix(anim.words(a), {44: "zniżka"})
    dur = ws[-1][2] + 0.4
    t_str, t_120 = ws[4][1], ws[5][1]
    tm = [ws[9][1], ws[17][1], ws[31][1]]
    t_30, t_zap, t_obs = ws[26][1], ws[50][1], ws[54][1]
    bg = dark_bg(VBG1, VBG2)
    items = [("Zaproponuj cenę", "zamiast „Kup teraz”"), ("Oferta: ok. -20%", "150 zł → 120 zł"),
             ("Kilka rzeczy = 1 wysyłka", "czasem zniżka na zestaw")]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        d.rounded_rectangle([W // 2 - 190, 100, W // 2 + 190, 160], radius=30, fill=(60, 60, 66))
        text(d, (W // 2, 130), "PRZYKŁADOWA KWOTA", 28, WHITE)
        if t < tm[0]:
            kk = ease(t / 0.25)
            text(d, (W // 2, 270), "KURTKA", 56, GREY)
            text(d, (W // 2, 430), "150 ZŁ", int(180 * (0.7 + 0.3 * kk)), WHITE, stroke=6)
            if t >= t_str:
                d.line([(W // 2 - 260, 430), (W // 2 + 260, 430)], fill=RED, width=14)
            if t >= t_120:
                k2 = ease((t - t_120) / 0.25)
                text(d, (W // 2, 640), "120 ZŁ", int(190 * (0.7 + 0.3 * k2)), PINK, stroke=7)
        elif t < t_zap:
            text(d, (W // 2, 230), "ZAPŁAĆ MNIEJ:", 56, PINK)
            for k, (ti, su) in enumerate(items):
                if t >= tm[k]:
                    card(d, 290 + k * 180, str(k + 1), ti, su, p=ease((t - tm[k]) / 0.25), numcol=GREEN)
            if t >= t_30:
                k3 = ease((t - t_30) / 0.25)
                text(d, (W // 2, 880), "-30 ZŁ", int(120 * (0.7 + 0.3 * k3)), GREEN, stroke=5)
        elif t < t_obs:
            kk = ease((t - t_zap) / 0.25)
            text(d, (W // 2, 380), "ZAPISZ", int(170 * (0.7 + 0.3 * kk)), PINK, stroke=6)
            text(d, (W // 2, 560), "żeby nie zapomnieć", 60, WHITE)
        else:
            kk = ease((t - t_obs) / 0.25)
            text(d, (W // 2, 380), "OBSERWUJ", int(150 * (0.7 + 0.3 * kk)), PINK, stroke=6)
            text(d, (W // 2, 540), "jutro kolejny trik", 60, WHITE)
        word_pop(img, ws, t, 1030, PINK, size=116)
        narrator(img, t, r)
        return img
    anim.render(dur, draw, a, f"{D}/V8_negocjuj_oferta_full.mp4")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
