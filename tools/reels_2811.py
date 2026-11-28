#!/usr/bin/env python3
"""28.11: G5 (drążek cz.2), V3 (3 powody bana), V4 (zapisane wyszukiwanie). Usage: reels_2811.py g5|v3|v4"""
import math, os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, stickman, word_pop, find, flat_boy
from reels_2711 import (dark_bg, RED, WHITE, GREY, DIM, cross, check, fix, VBG1, VBG2, PINK, TEAL, GREEN,
                        searchbar, listing, jacket)

D = "/home/user/Filmiki/rolki/2811"
os.makedirs(D, exist_ok=True)
CX = 460


# ======================= G5: kto spadnie pierwszy cz.2 (safe-zone native) =======================
def g5():
    a = f"{D}/g5_drazek2.mp3"
    ws = anim.words(a)
    dur = ws[-1][2] + 0.5
    names = ["WYMÓWKI", "STRACH", "LENISTWO", "TELEFON", "TY"]
    keys = ["wymowki", "strach", "lenistwo", "telefon"]
    drops = [(find(ws, k) or 0) + 1.0 for k in keys]
    t_zost, t_obs = find(ws, "zostajesz"), find(ws, "obserwuj")
    xs = [160, 320, 480, 640, 795]
    bar_y, s = 760, 0.7
    hip0 = bar_y + 150 * s + 2 * 82 * s * 0.97 + 4
    bg = dark_bg()

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        k = ease(t / 0.3)
        text(d, (CX, 345), "KTO SPADNIE", int(84 * (0.8 + 0.2 * k)), WHITE)
        text(d, (CX, 440), "PIERWSZY?", int(84 * (0.8 + 0.2 * k)), RED)
        d.rounded_rectangle([CX - 90, 500, CX + 90, 548], radius=24, fill=(60, 60, 64))
        text(d, (CX, 524), "CZĘŚĆ 2", 30, WHITE)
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
            text(d, (x, 1300), nm, 24 if len(nm) > 6 else 32, lab)
            if fallen:
                cross(d, x, 1250, 1.0, RED)
        if t_obs and t >= t_obs:
            k2 = ease((t - t_obs) / 0.3)
            text(d, (CX, 1420), "OBSERWUJ", int(100 * (0.7 + 0.3 * k2)), RED, stroke=5)
            text(d, (CX, 1500), "część 3: kto dotrwa do Sylwestra", 34, WHITE)
        else:
            word_pop(img, ws, t, 1450, WHITE, size=88)
        return img
    anim.render(dur, draw, a, f"{D}/G5_kto_spadnie_pierwszy_cz2_voice.mp4")


# ======================= VintedTips helpers =======================
def narrator(img, t, r):
    flat_boy(img, W // 2, 1440, 0.95, mouth=min(1, r * 1.8), blink=(t % 3.3) < 0.12)


def card(d, y, num, title, sub=None, col=WHITE, p=1.0, numcol=PINK):
    d.rounded_rectangle([90, y, 90 + int((W - 180) * p), y + 150], radius=34, fill=(34, 38, 44))
    if p > 0.9:
        d.ellipse([120, y + 35, 200, y + 115], fill=numcol)
        text(d, (160, y + 75), num, 50, (20, 20, 20))
        text(d, (230, y + (55 if sub else 75)), title, 44, col, anchor="lm")
        if sub:
            text(d, (230, y + 108), sub, 32, (170, 170, 170), anchor="lm", bold=True)


# ======================= V3: 3 rzeczy = ban =======================
def v3():
    a = f"{D}/v3_ban.mp3"
    ws = fix(anim.words(a), {"Wintet": "Vinted", "Wintet.": "Vinted.", "Winted": "Vinted", "Winted.": "Vinted.", "Bana": "bana", "blik": "BLIK", 8: "Raz.", 23: "Dwa.", 28: "Trzy."})
    dur = ws[-1][2] + 0.4
    t1, t2, t3 = ws[8][1], ws[23][1], ws[28][1]
    t_juz, t_obs = find(ws, "juz"), find(ws, "obserwuj")
    bg = dark_bg(VBG1, VBG2)

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        if t < t1:
            k = ease(t / 0.3)
            d.ellipse([CX + 80 - 150, 210, CX + 80 + 150, 510], outline=RED, width=26)
            d.line([(CX + 80 - 105, 465), (CX + 80 + 105, 255)], fill=RED, width=26)
            text(d, (W // 2, 620), "3 RZECZY = BAN", int(96 * (0.75 + 0.25 * k)), WHITE, stroke=4)
        elif t < t_juz:
            text(d, (W // 2, 210), "BAN NA VINTED ZA:", 58, RED)
            items = [(t1, "1", "Płatność poza Vinted", "przelew, BLIK na telefon"),
                     (t2, "2", "Podróbki", "nawet „inspirowane”"),
                     (t3, "3", "Masowo nowe z metkami", "system widzi sklep")]
            for k, (tt, n, ti, su) in enumerate(items):
                if tt and t >= tt:
                    card(d, 290 + k * 180, n, ti, su, p=ease((t - tt) / 0.25), numcol=RED)
        elif t < t_obs:
            k = ease((t - t_juz) / 0.25)
            text(d, (W // 2, 300), "JUŻ MASZ BANA?", int(90 * (0.75 + 0.25 * k)), WHITE)
            text(d, (W // 2, 460), "PORADNIK W BIO", int(110 * (0.75 + 0.25 * k)), PINK, stroke=5)
            d.rounded_rectangle([170, 590, 910, 700], radius=55, fill=(245, 245, 245))
            text(d, (W // 2, 645), "linktr.ee/vintedTips", 54, (25, 25, 25))
        else:
            k = ease((t - t_obs) / 0.25)
            text(d, (W // 2, 380), "OBSERWUJ", int(150 * (0.7 + 0.3 * k)), PINK, stroke=6)
            text(d, (W // 2, 540), "cz. 2: co pisać do supportu", 54, WHITE)
        word_pop(img, ws, t, 1030, PINK, size=116)
        narrator(img, t, r)
        return img
    anim.render(dur, draw, a, f"{D}/V3_3_rzeczy_ban_full.mp4")


# ======================= V4: zapisane wyszukiwanie =======================
def v4():
    a = f"{D}/v4_okazje.mp3"
    ws = fix(anim.words(a), {"Wintet": "Vinted", "Wintet.": "Vinted", "Winted": "Vinted", 8: "Tak", 9: "je łapię!"})
    dur = ws[-1][2] + 0.4
    t_wp, t_us, t_sort = find(ws, "wpisuje"), find(ws, "ustawiam"), find(ws, "sortuje")
    t_kl, t_ter, t_jes, t_zap = find(ws, "klikam"), find(ws, "teraz"), find(ws, "jestem"), find(ws, "zapisz", 2) or find(ws, "zapisz")
    bg = dark_bg(VBG1, VBG2)

    def chip(d, x, y, s, on=True):
        tw = d.textlength(s, font=anim.font(40))
        d.rounded_rectangle([x, y, x + tw + 60, y + 80], radius=40, fill=(245, 245, 245) if on else (60, 60, 66))
        text(d, (x + 30 + tw / 2, y + 40), s, 40, (25, 25, 25) if on else WHITE)
        return x + tw + 80

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        if t < t_wp:
            sec = max(0, 180 - int(t * 70))
            text(d, (W // 2, 380), f"{sec // 60}:{sec % 60:02d}", 200, RED, stroke=4)
            text(d, (W // 2, 560), "tyle żyje dobra okazja", 56, WHITE)
        elif t < t_kl:
            searchbar(img, 220, "nike air max", t_wp, t)
            if t >= t_us:
                x = chip(d, 110, 400, "rozm. 43")
                if t >= t_us + 0.6:
                    chip(d, x, 400, "do 150 zł")
            if t_sort and t >= t_sort:
                chip(d, 110, 510, "najnowsze")
                check(d, 470, 550, 1.4, GREEN)
        elif t < t_ter:
            k = ease((t - t_kl) / 0.2)
            press = 1.0 - 0.06 * math.sin(min(1, (t - t_kl) / 0.4) * math.pi)
            w2 = int(380 * press)
            d.rounded_rectangle([W // 2 - w2, 360, W // 2 + w2, 500], radius=70, fill=TEAL)
            text(d, (W // 2, 430), "ZAPISZ WYSZUKIWANIE", int(52 * press), WHITE)
            text(d, (W // 2, 600), "+ powiadomienia ON", 50, WHITE)
        elif t < t_zap:
            p = ease((t - t_ter) / 0.3)
            y = int(-200 + 420 * p)
            d.rounded_rectangle([80, y, W - 80, y + 170], radius=36, fill=(250, 250, 250))
            d.ellipse([115, y + 45, 195, y + 125], fill=TEAL)
            text(d, (155, y + 85), "V", 46, WHITE)
            text(d, (225, y + 60), "Nowy przedmiot!", 42, (25, 25, 25), anchor="lm")
            text(d, (225, y + 112), "Nike Air Max 43 · 120 zł", 40, TEAL, anchor="lm")
            if t_jes and t >= t_jes:
                k = ease((t - t_jes) / 0.25)
                text(d, (W // 2, 560), "JESTEŚ PIERWSZY", int(96 * (0.7 + 0.3 * k)), PINK, stroke=5)
                text(d, (W // 2, 690), "zanim ktoś napisze „czy aktualne?”", 42, WHITE)
        else:
            k = ease((t - t_zap) / 0.25)
            text(d, (W // 2, 380), "ZAPISZ", int(170 * (0.7 + 0.3 * k)), PINK, stroke=6)
            text(d, (W // 2, 560), "i obserwuj po więcej trików", 56, WHITE)
        word_pop(img, ws, t, 1030, PINK, size=116)
        narrator(img, t, r)
        return img
    anim.render(dur, draw, a, f"{D}/V4_okazje_3_minuty_full.mp4")


# ======================= V5: co pisać do supportu (cz.2) =======================
def v5():
    a = f"{D}/v5_support.mp3"
    raw = anim.words(a)
    # locate the four list markers (whisper may write digits or words)
    marks = []
    for i, (w, st, en) in enumerate(raw):
        n = anim_norm(w)
        if n in ("raz", "1", "dwa", "2", "trzy", "3", "cztery", "4") and (not marks or st > marks[-1][1] + 1.5):
            marks.append((i, st))
    marks = marks[:4]
    repl = {"Wintet": "Vinted", "Wintet?": "Vinted?", "Wintet.": "Vinted.", "Winted": "Vinted", "Bana": "bana", "Bana?": "bana?", "banana": "bana", "capslocka.": "CAPS LOCKA.", "skupującymi.": "z kupującymi.", "poradników": "poradniku"}
    for k, (i, st) in enumerate(marks):
        repl[i] = ["Raz.", "Dwa.", "Trzy.", "Cztery."][k]
    ws = fix(raw, repl)
    tm = [st for i, st in marks] + [None] * (4 - len(marks))
    dur = ws[-1][2] + 0.4
    t_got, t_obs = find(ws, "gotowe"), find(ws, "obserwuj")
    bg = dark_bg(VBG1, VBG2)
    items = [("Zero emocji", "bez wyzwisk i CAPS LOCKA"), ("Konkrety", "login, data blokady, co sprzedawałeś"),
             ("Dowody", "zdjęcia, paragony, rozmowy"), ("Ręczna weryfikacja", "poproś o pracownika, nie system")]

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        if tm[0] is None or t < tm[0]:
            k = ease(t / 0.3)
            text(d, (W // 2, 300), "BAN NA VINTED?", int(96 * (0.75 + 0.25 * k)), RED, stroke=4)
            text(d, (W // 2, 440), "CO PISAĆ DO SUPPORTU", int(64 * (0.75 + 0.25 * k)), WHITE)
            d.rounded_rectangle([W // 2 - 90, 510, W // 2 + 90, 560], radius=25, fill=(60, 60, 66))
            text(d, (W // 2, 535), "CZĘŚĆ 2", 30, WHITE)
        elif t_got is None or t < t_got:
            text(d, (W // 2, 210), "NAPISZ TAK:", 58, PINK)
            for k, (ti, su) in enumerate(items):
                if tm[k] is not None and t >= tm[k]:
                    card(d, 280 + k * 170, str(k + 1), ti, su, p=ease((t - tm[k]) / 0.25), numcol=GREEN)
        elif t_obs is None or t < t_obs:
            k = ease((t - t_got) / 0.25)
            text(d, (W // 2, 300), "GOTOWE WZORY", int(96 * (0.75 + 0.25 * k)), WHITE)
            text(d, (W // 2, 450), "PORADNIK W BIO", int(110 * (0.75 + 0.25 * k)), PINK, stroke=5)
            d.rounded_rectangle([170, 580, 910, 690], radius=55, fill=(245, 245, 245))
            text(d, (W // 2, 635), "linktr.ee/vintedTips", 54, (25, 25, 25))
        else:
            k = ease((t - t_obs) / 0.25)
            text(d, (W // 2, 400), "OBSERWUJ", int(150 * (0.7 + 0.3 * k)), PINK, stroke=6)
        word_pop(img, ws, t, 1030, PINK, size=116)
        narrator(img, t, r)
        return img
    anim.render(dur, draw, a, f"{D}/V5_support_cz2_full.mp4")


def anim_norm(w):
    import unicodedata
    w = unicodedata.normalize("NFKD", w.lower().replace("ł", "l"))
    return "".join(c for c in w if c.isalnum())


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
