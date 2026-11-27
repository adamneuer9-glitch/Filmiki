#!/usr/bin/env python3
"""Four reels for 27.11 evening: GłódSukcesu (stickmen) x2, VintedTips (flat cartoon) x2.
Usage: reels_2711.py [g1|g2|v1|v2 ...]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, stickman, flat_boy, word_pop, find

D = "/home/user/Filmiki/rolki/2711_wieczor"
RED, WHITE, GREY, DIM = (232, 45, 55), (240, 240, 240), (170, 170, 170), (90, 90, 90)
TEAL, PINK, GREEN = (40, 200, 170), (255, 92, 170), (60, 200, 110)


def fix(ws, repl):
    out = []
    for i, (w, a, b) in enumerate(ws):
        for k, v in repl.items():
            if isinstance(k, int):
                if k == i:
                    w = v
            elif w.strip(".,!?").lower() == k.lower():
                w = v
        out.append((w, a, b))
    return out


def dark_bg(c1=(26, 26, 28), c2=(12, 12, 13)):
    bg = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(bg)
    for y in range(H):
        t = abs(y - H * 0.45) / (H * 0.6)
        d.line([(0, y), (W, y)], fill=tuple(int(a * (1 - t) + b * t) for a, b in zip(c1, c2)))
    return bg


def lerp_pts(pts, t):
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t <= t1:
            return v0 + (v1 - v0) * (t - t0) / (t1 - t0)
    return pts[-1][1]


def check(d, x, y, s, col):
    d.line([(x - 18 * s, y), (x - 4 * s, y + 16 * s), (x + 22 * s, y - 18 * s)], fill=col, width=int(9 * s), joint="curve")


def cross(d, x, y, s, col):
    d.line([(x - 16 * s, y - 16 * s), (x + 16 * s, y + 16 * s)], fill=col, width=int(9 * s))
    d.line([(x - 16 * s, y + 16 * s), (x + 16 * s, y - 16 * s)], fill=col, width=int(9 * s))


# ======================= G1: drążek =======================
def g1():
    a = f"{D}/g1_drazek.mp3"
    ws = anim.words(a)
    dur = ws[-1][2] + 0.4
    drops = [find(ws, "odpada", 1), find(ws, "odpada", 2), find(ws, "odpada", 3)]
    t_zost, t_dys, t_ty = find(ws, "zostaja"), find(ws, "dyscyplina"), find(ws, "ty", 1)
    t_pyt, t_do, t_zostan = find(ws, "pytanie"), find(ws, "do", 2), find(ws, "zostan")
    days = [(0, 0), (drops[0], 3), (drops[1], 9), (drops[2], 14), (find(ws, "34"), 34)]
    names = ["MOTYWACJA", "TALENT", "EGO", "DYSCYPLINA", "TY"]
    xs = [150, 345, 540, 735, 930]
    bg = dark_bg()
    bar_y, s = 760, 0.82
    hip0 = bar_y + 150 * s + 2 * 82 * s * 0.97 + 46 * s * 0 + 4

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        # title
        pop = ease(t / 0.35)
        text(d, (W // 2, 150), "KTO WYTRZYMA", int(92 * (0.8 + 0.2 * pop)), WHITE)
        text(d, (W // 2, 255), "DO NOWEGO ROKU?", int(92 * (0.8 + 0.2 * pop)), RED)
        # bar + posts
        d.rounded_rectangle([60, bar_y - 14, W - 60, bar_y + 14], radius=14, fill=(200, 200, 200))
        for px in (70, W - 70):
            d.rectangle([px - 12, bar_y, px + 12, 1300], fill=(110, 110, 110))
        day = int(lerp_pts(days, t))
        for i, (x, nm) in enumerate(zip(xs, names)):
            fallen = i < 3 and t >= drops[i]
            dval = int(lerp_pts(days, drops[i])) if i < 3 and fallen else day
            col = WHITE if nm == "TY" else GREY
            sway = 10 * math.sin(t * 1.7 + i * 1.3)
            hy = hip0
            pose = dict(la=math.pi - 0.22, ra=math.pi + 0.22, ll=0.12 + 0.05 * math.sin(t * 2 + i), rl=-0.12, lle=0.05, rle=-0.05)
            if fallen:
                ft = t - drops[i]
                hy = hip0 + 0.5 * 5200 * ft * ft
                pose.update(la=math.pi - 0.9 - 2.5 * ft, ra=math.pi + 0.9 + 2.5 * ft, ll=0.5, rl=-0.5)
            if nm == "TY" and t_pyt and t_pyt + 0.4 <= t < t_do - 0.3:
                pose.update(ra=0.5 + 0.2 * math.sin(t * 9))  # one hand slips
                sway = 22 * math.sin(t * 6)
            if hy < H + 300:
                stickman(d, x + sway, hy, s, col, pose)
            # counter above bar
            ccol = RED if fallen else (WHITE if nm == "TY" else GREY)
            text(d, (x, bar_y - 75), str(dval), 64, ccol)
            text(d, (x, bar_y - 32), "DNI", 24, ccol)
            # label below
            lab_col = (RED if nm == "TY" else WHITE) if not fallen else DIM
            if t_zost and t >= t_zost and not fallen:
                glow = (i == 3 and t >= t_dys) or (i == 4 and t >= t_ty)
                lab_col = RED if glow else lab_col
            text(d, (x, 1265), nm, 30 if len(nm) > 6 else 36, lab_col)
            if fallen:
                cross(d, x, 1210, 1.2, RED)
        # captions + ending
        if t_do and t >= t_do:
            k = ease((t - t_do) / 0.3)
            text(d, (W // 2, 1480), "34 DNI", int(150 * (0.7 + 0.3 * k)), RED, stroke=6)
            if t >= t_zostan:
                text(d, (W // 2, 1640), "ZOSTAŃ NA DRĄŻKU", int(70 * (0.8 + 0.2 * ease((t - t_zostan) / 0.25))), WHITE)
        else:
            word_pop(img, ws, t, 1480, WHITE, size=104)
        return img
    anim.render(dur, draw, a, f"{D}/G1_kto_wytrzyma_do_nowego_roku.mp4")


# ======================= G2: ty vs ty z AI =======================
def g2():
    a = f"{D}/g2_ai.mp3"
    ws = anim.words(a)
    dur = ws[-1][2] + 0.5
    tl, tr = find(ws, "lewej"), find(ws, "prawej")
    t_op, t_gr, t_od = find(ws, "opisy"), find(ws, "grafiki"), find(ws, "odpowiedzi")
    t_8, t_ai, t_40 = find(ws, "8"), find(ws, "ai"), find(ws, "40")
    t_reszta, t_nast, t_po = find(ws, "reszta"), find(ws, "nastepny"), find(ws, "po", 3)
    t_wyg2, t_obs = find(ws, "wygrywa", 2), find(ws, "obserwuj")
    bg = dark_bg()
    tasks = [("OPISY", t_op), ("GRAFIKI", t_gr), ("ODPOWIEDZI", t_od)]

    def side(d, img, cx, t, ai):
        active = (t >= tl and t < tr and not ai) or (t >= tr and ai) or t < tl
        dimmed = (t_wyg2 and t >= t_wyg2 and not ai)
        col = (DIM if dimmed else (WHITE if active else GREY))
        # label
        text(d, (cx, 520), "Z AI" if ai else "BEZ AI", 64, RED if ai else col)
        # desk + laptop
        dy = 1150
        d.rectangle([cx - 230, dy, cx + 230, dy + 16], fill=(120, 120, 120))
        d.rectangle([cx + 170, dy + 16, cx + 186, dy + 220], fill=(90, 90, 90))
        d.rectangle([cx - 186, dy + 16, cx - 170, dy + 220], fill=(90, 90, 90))
        d.polygon([(cx + 20, dy), (cx + 150, dy), (cx + 175, dy - 110), (cx + 45, dy - 110)], fill=(70, 70, 75))
        if ai and t >= t_ai:
            text(d, (cx + 98, dy - 55), "AI", 40, RED)
        # stickman sitting / standing
        relax = ai and t >= t_reszta
        if relax:
            j = math.sin(t * 6)
            stickman(d, cx - 70, dy - 40, 0.8, col, dict(la=math.pi - 0.5 + 0.2 * j, ra=math.pi + 0.5 - 0.2 * j, ll=0.25, rl=-0.25))
        else:
            work = (not ai and t >= tl) or (ai and tr <= t < t_40)
            jit = 0.12 * math.sin(t * (40 if (work and not ai) else 25)) if work else 0
            stickman(d, cx - 90, dy - 10, 0.8, col,
                     dict(torso=-0.18, la=1.25 + jit, ra=1.05 - jit, lae=0.3, rae=0.4, ll=1.5, rl=1.45, lle=-1.5, rle=-1.45))
            if not ai and t >= t_8 and not dimmed:
                for k in range(2):  # sweat
                    sy = (t * 300 + k * 90) % 160
                    d.ellipse([cx - 40 + k * 30, dy - 330 + sy, cx - 28 + k * 30, dy - 310 + sy], fill=(120, 170, 230))
        # task cards
        for k, (nm, tt) in enumerate(tasks):
            if tt and t >= (tt if not ai else tr + 0.3 + 0.25 * k):
                y = 640 + k * 95
                p = ease((t - (tt if not ai else tr + 0.3 + 0.25 * k)) / 0.2)
                done = (ai and t >= t_ai + 0.2 + 0.25 * k) or (not ai and t >= t_8 + 1.5 + 1.2 * k)
                d.rounded_rectangle([cx - 200, y, cx - 200 + int(400 * p), y + 72], radius=18, fill=(40, 40, 44), outline=col, width=3)
                if p > 0.9:
                    text(d, (cx - 175, y + 36), nm, 34, col, anchor="lm")
                    if done:
                        check(d, cx + 160, y + 36, 1.0, GREEN if ai else GREY)
        if ai and t_nast and t >= t_nast:
            y = 640 + 3 * 95
            d.rounded_rectangle([cx - 200, y, cx + 200, y + 72], radius=18, fill=(70, 20, 25), outline=RED, width=3)
            text(d, (cx - 175, y + 36), "+ NOWY PROJEKT", 32, RED, anchor="lm")
        # time counter
        if not ai and t >= t_8:
            hrs = min(8, int(1 + (t - t_8) * 3))
            text(d, (cx, 1480), f"{hrs} h", 110, RED if hrs == 8 else WHITE)
        if ai and t >= t_40:
            text(d, (cx, 1480), "40 min", 100, GREEN)
        # clock (left spins)
        if not ai and t >= tl:
            ccx, ccy = cx - 160, 1450
            d.ellipse([ccx - 40, ccy - 40, ccx + 40, ccy + 40], outline=col, width=6)
            ang = t * 12
            d.line([(ccx, ccy), (ccx + 30 * math.sin(ang), ccy - 30 * math.cos(ang))], fill=col, width=5)

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        head = "PO MIESIĄCU" if (t_po and t >= t_po) else "TEN SAM CEL"
        text(d, (W // 2, 140), head, 84, WHITE)
        text(d, (W // 2, 235), "1000 ZŁ", 84, RED)
        # progress bars
        for k, (cx, ai) in enumerate(((270, False), (810, True))):
            if ai:
                pts = [(0, 0), (t_ai or 13, 0.05), (t_40 or 15, 0.35), (t_nast or 17, 0.6), (t_wyg2 or 21, 1.0)]
            else:
                pts = [(0, 0), (tl or 4, 0.0), (t_8 or 9, 0.12), (t_po or 18, 0.22), (dur, 0.3)]
            v = lerp_pts(pts, t)
            d.rounded_rectangle([cx - 230, 320, cx + 230, 360], radius=20, fill=(55, 55, 58))
            d.rounded_rectangle([cx - 230, 320, cx - 230 + int(460 * v), 360], radius=20, fill=GREEN if (ai and v >= 1) else (RED if ai else GREY))
            text(d, (cx, 400), f"{int(v * 1000)} zł", 40, WHITE)
        d.line([(W // 2, 470), (W // 2, 1560)], fill=(60, 60, 60), width=4)
        side(d, img, 270, t, False)
        side(d, img, 810, t, True)
        if t_obs and t >= t_obs:
            text(d, (W // 2, 1660), "OBSERWUJ", int(110 * (0.8 + 0.2 * ease((t - t_obs) / 0.25))), RED, stroke=5)
        else:
            word_pop(img, ws, t, 1660, WHITE, size=100)
        return img
    anim.render(dur, draw, a, f"{D}/G2_ty_vs_ty_z_ai.mp4")


# ======================= VintedTips helpers =======================
VBG1, VBG2 = (22, 26, 30), (10, 12, 14)


def jacket(img, cx, cy, s, col=(38, 40, 46)):
    d = ImageDraw.Draw(img)
    lt = tuple(min(255, c + 25) for c in col)
    d.rounded_rectangle([cx - 150 * s, cy - 150 * s, cx + 150 * s, cy + 170 * s], radius=int(40 * s), fill=col)
    for k in range(5):
        y = cy - 140 * s + k * 62 * s
        d.rounded_rectangle([cx - 145 * s, y, cx + 145 * s, y + 50 * s], radius=int(24 * s), fill=lt)
    d.rounded_rectangle([cx - 240 * s, cy - 130 * s, cx - 140 * s, cy + 150 * s], radius=int(45 * s), fill=col)
    d.rounded_rectangle([cx + 140 * s, cy - 130 * s, cx + 240 * s, cy + 150 * s], radius=int(45 * s), fill=col)
    d.line([(cx, cy - 150 * s), (cx, cy + 170 * s)], fill=(20, 20, 22), width=int(6 * s))
    d.rounded_rectangle([cx - 70 * s, cy - 190 * s, cx + 70 * s, cy - 140 * s], radius=int(20 * s), fill=lt)


def listing(img, x, y, w, title, price, price_col=TEAL, badge=None, strike=None, alpha=1.0):
    d = ImageDraw.Draw(img)
    h = 560
    d.rounded_rectangle([x, y, x + w, y + h], radius=40, fill=(245, 245, 245))
    d.rounded_rectangle([x + 24, y + 24, x + w - 24, y + 330], radius=26, fill=(200, 204, 208))
    jacket(img, x + w // 2, y + 185, 0.55)
    text(d, (x + 36, y + 380), title, 40, (25, 25, 25), anchor="lm")
    if strike:
        tw = d.textlength(title, font=anim.font(40))
        d.line([(x + 36, y + 404), (x + 36 + tw, y + 404)], fill=RED, width=6)
    text(d, (x + 36, y + 460), price, 70, price_col, anchor="lm")
    if badge:
        bw = d.textlength(badge[0], font=anim.font(34)) + 50
        d.rounded_rectangle([x + w - 36 - bw, y + 430, x + w - 36, y + 492], radius=31, fill=badge[1])
        text(d, (x + w - 36 - bw / 2, y + 461), badge[0], 34, WHITE)


def searchbar(img, y, q, t0, t, results=None):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([90, y, W - 90, y + 110], radius=55, fill=(245, 245, 245))
    n = int(max(0, t - t0) * 14)
    text(d, (150, y + 55), "⌕", 54, (120, 120, 120), anchor="lm", bold=True)
    text(d, (220, y + 55), q[:n] + ("|" if int(t * 3) % 2 == 0 else ""), 50, (25, 25, 25), anchor="lm")
    if results and n >= len(q):
        text(d, (W // 2, y + 170), results[0], 46, results[1])


def narrator(img, t, r):
    flat_boy(img, W // 2, 1440, 0.95, mouth=min(1, r * 1.8), blink=(t % 3.3) < 0.12)


# ======================= V1: literówka =======================
def v1():
    a = f"{D}/v1_literowka.mp3"
    ws = fix(anim.words(a), {14: "Nort", 15: "Fejs.", "Marek": "marek."})
    dur = ws[-1][2] + 0.4
    t_kurtka, t_ktos, t_nikt = find(ws, "kurtka"), find(ws, "ktos"), find(ws, "nikt")
    t_kup, t_sprz, t_wpisuj, t_zap = find(ws, "kupilem"), find(ws, "sprzedalem"), find(ws, "wpisuj"), find(ws, "zapisz")
    bg = dark_bg(VBG1, VBG2)

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        if t < t_kurtka:
            k = ease(t / 0.3)
            text(d, (W // 2, 380), "+260 ZŁ", int(190 * (0.7 + 0.3 * k)), TEAL, stroke=4)
            text(d, (W // 2, 560), "przez jedną literówkę", 58, WHITE)
        elif t < t_nikt:
            if t < t_ktos:
                searchbar(img, 280, "the north face", t_kurtka, t, ("1 284 wyników · od 250 zł", (200, 200, 200)))
            else:
                listing(img, 150, 200, W - 300, "Kurtka puchowa Nort Fejs", "89 zł")
                if t >= ws[14][1]:
                    f40 = anim.font(40)
                    x0 = 186 + d.textlength("Kurtka puchowa ", font=f40)
                    x1 = 186 + d.textlength("Kurtka puchowa Nort Fejs", font=f40)
                    d.line([(x0, 606), (x1, 606)], fill=RED, width=7)
                    text(d, (W // 2, 820), "LITERÓWKA = OKAZJA", 54, RED)
        elif t < t_kup:
            searchbar(img, 280, "nort fejs", t_nikt, t, ("Nikt tak nie szuka… oprócz mnie", TEAL))
            text(d, (W // 2, 620), "0", 200, RED)
            text(d, (W // 2, 760), "konkurencji", 54, WHITE)
        elif t < t_sprz:
            text(d, (W // 2, 260), "KUPIŁEM ZA", 54, (200, 200, 200))
            text(d, (W // 2, 390), "89 zł", int(160 * (0.75 + 0.25 * ease((t - t_kup) / 0.25))), TEAL)
            jacket(img, W // 2, 680, 0.8)
        elif t < t_wpisuj:
            listing(img, 150, 200, W - 300, "Kurtka puchowa The North Face", "349 zł", badge=("Sprzedane", GREEN))
            if t > t_sprz + 1.0:
                text(d, (W // 2, 850), "+260 ZŁ", int(120 * ease((t - t_sprz - 1.0) / 0.25)), TEAL, stroke=4)
        elif t < t_zap:
            text(d, (W // 2, 230), "SZUKAJ BŁĘDÓW:", 60, WHITE)
            for k, q in enumerate(["nort fejs", "adiddas", "ralf lauren", "carhart", "stone islend"]):
                tk = t_wpisuj + 0.6 + k * 0.55
                if t >= tk:
                    p = ease((t - tk) / 0.2)
                    y = 330 + k * 112
                    d.rounded_rectangle([W // 2 - 260, y, W // 2 - 260 + int(520 * p), y + 90], radius=45, fill=(245, 245, 245))
                    if p > 0.9:
                        text(d, (W // 2, y + 45), q, 48, (25, 25, 25))
        else:
            k = ease((t - t_zap) / 0.25)
            text(d, (W // 2, 420), "ZAPISZ", int(170 * (0.7 + 0.3 * k)), PINK, stroke=6)
            text(d, (W // 2, 600), "zanim zapomnisz", 60, WHITE)
        word_pop(img, ws, t, 1030, PINK, size=120)
        narrator(img, t, r)
        return img
    anim.render(dur, draw, a, f"{D}/V1_literowka_260zl.mp4")


# ======================= V2: DAC7 =======================
def v2():
    a = f"{D}/v2_dac7.mp3"
    ws = fix(anim.words(a), {"Wintet": "Vinted", "Wintet.": "Vinted.", "wyśnij": "wyślij"})
    dur = ws[-1][2] + 0.4
    t_plat, t_serio, t_to = find(ws, "platforma"), find(ws, "serio"), find(ws, "przepisy") - 0.15
    t_30, t_2, t_vin = find(ws, "30", 2) or find(ws, "sprzedazy"), find(ws, "2"), find(ws, "musi")
    t_ale, t_zgl, t_jesli = find(ws, "ale"), find(ws, "zgloszenie"), find(ws, "jesli")
    t_prob, t_zap = find(ws, "problem"), find(ws, "zapisz")
    bg = dark_bg(VBG1, VBG2)

    def row(d, y, s_txt, col, mark, p):
        d.rounded_rectangle([90, y, 90 + int((W - 180) * p), y + 120], radius=30, fill=(34, 38, 44))
        if p > 0.9:
            (check if mark == "ok" else cross)(d, 160, y + 60, 1.4, col)
            text(d, (220, y + 60), s_txt, 42, WHITE, anchor="lm")

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        if t < t_to:
            n = 29 if t < 0.5 else 30
            text(d, (W // 2, 230), "SPRZEDANE", 56, (200, 200, 200))
            text(d, (W // 2, 390), str(n), int(200 * (1.0 + (0.15 if 0.5 <= t < 0.8 else 0))), TEAL if n == 29 else RED)
            if t >= t_plat:
                p = ease((t - t_plat) / 0.3)
                y = int(-200 + 760 * p)
                d.rounded_rectangle([80, y, W - 80, y + 170], radius=36, fill=(250, 250, 250))
                d.ellipse([120, y + 45, 200, y + 125], fill=RED)
                text(d, (160, y + 85), "!", 56, WHITE)
                text(d, (230, y + 60), "Twoje dane trafią", 44, (25, 25, 25), anchor="lm")
                text(d, (230, y + 112), "do urzędu skarbowego", 44, RED, anchor="lm")
        elif t < t_ale:
            text(d, (W // 2, 230), "DAC7", 150, RED, stroke=4)
            if t >= t_30:
                row(d, 360, "30 sprzedaży w roku", WHITE, "x", ease((t - t_30) / 0.25))
            if t_2 and t >= t_2:
                text(d, (W // 2, 520), "LUB", 46, (200, 200, 200))
                row(d, 570, "2000 € w roku", WHITE, "x", ease((t - t_2) / 0.25))
            if t_vin and t >= t_vin:
                text(d, (W // 2, 790), "= platforma zgłasza Twoje dane", 46, TEAL)
        elif t < t_jesli:
            k = ease((t - t_zgl) / 0.25) if t >= t_zgl else 0
            text(d, (W // 2, 400), "ZGŁOSZENIE", 110, WHITE)
            if k:
                text(d, (W // 2, 560), "≠ PODATEK", int(130 * (0.7 + 0.3 * k)), GREEN, stroke=4)
        elif t < t_zap:
            text(d, (W // 2, 220), "KIEDY PŁACISZ?", 80, WHITE)
            row(d, 320, "Własne rzeczy > pół roku", GREEN, "ok", ease((t - t_jesli) / 0.25))
            if t > t_jesli + 1.5:
                text(d, (W // 2, 490), "→ zwykle 0 zł podatku", 48, GREEN)
            if t >= t_prob:
                row(d, 580, "Kupujesz, żeby odsprzedać", RED, "x", ease((t - t_prob) / 0.25))
                if t > t_prob + 1.6:
                    text(d, (W // 2, 750), "→ to już handel", 48, RED)
            text(d, (W // 2, 860), "pół roku liczone od końca miesiąca zakupu · to nie porada podatkowa", 22, (150, 150, 150), bold=True)
        else:
            k = ease((t - t_zap) / 0.25)
            text(d, (W // 2, 380), "ZAPISZ", int(160 * (0.7 + 0.3 * k)), PINK, stroke=6)
            text(d, (W // 2, 540), "i wyślij komuś, kto sprzedaje", 52, WHITE)
        word_pop(img, ws, t, 1030, PINK, size=120)
        narrator(img, t, r)
        return img
    anim.render(dur, draw, a, f"{D}/V2_dac7_skarbowka.mp4")


if __name__ == "__main__":
    for name in sys.argv[1:] or ["g1", "g2", "v1", "v2"]:
        globals()[name]()
