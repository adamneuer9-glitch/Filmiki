#!/usr/bin/env python3
"""29.11: 5 wariantów wizualnych tej samej rolki (ten sam głos m1_ban.mp3). Usage: reels_2911_warianty.py a b c d e"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, word_pop, find, font
from reels_2711 import dark_bg, RED, WHITE, GREY, PINK, TEAL, GREEN, fix, VBG1, VBG2, check, cross

D = "/home/user/Filmiki/rolki/2911"
CX = 460
AMBER = (245, 170, 40)
AUDIO = f"{D}/m1_ban.mp3"


def timing():
    ws = [(w, float(s), float(e)) for w, s, e in anim.words(AUDIO)]
    ws = fix(ws, {"banana": "bana", "wintet": "Vinted?", "obserwacje": "obserwację."})
    T = dict(t1=find(ws, "raz."), t2=find(ws, "dwa"), t3=find(ws, "trzy", 2), sp=find(ws, "spokojnie"),
             dow=find(ws, "dowody"), odm=find(ws, "odmowe"), kons=find(ws, "konsultant"), obs=find(ws, "zostaw"))
    return ws, T


def prog(t, tt, dur=0.3):
    return ease((t - tt) / dur) if tt is not None else 0


def rr(d, box, fill, r=30, **kw):
    d.rounded_rectangle(box, radius=r, fill=fill, **kw)


def dot_icon(d, x, y, col, kind):
    d.ellipse([x - 32, y - 32, x + 32, y + 32], fill=col)
    if kind == "!":
        text(d, (x, y), "!", 44, (20, 20, 20))
    elif kind == "x":
        cross(d, x, y, 1.2, (20, 20, 20))
    else:
        check(d, x, y, 1.2, (20, 20, 20))


def observuj(d, t, T, y=1330):
    if t >= T["obs"]:
        k = prog(t, T["obs"], 0.25)
        text(d, (CX, y), "OBSERWUJ", int(110 * (0.7 + 0.3 * k)), PINK, stroke=5)
        text(d, (CX, y + 85), "cz. 2: gotowy wzór odwołania", 36, WHITE)
        return True
    return False


def out(name, dur, draw):
    anim.render(dur, draw, AUDIO, f"{D}/_tmp_{name}.mp4")
    os.system(f'bash {os.path.dirname(__file__)}/mix_music.sh {D}/_tmp_{name}.mp4 {D}/../muzyka/bounce_vinted.mp3 {D}/M1_wariant_{name}.mp4 -14 >/dev/null && rm {D}/_tmp_{name}.mp4')


# ---------------- A: telefon z powiadomieniami ----------------
def a():
    ws, T = timing()
    dur = ws[-1][2] + 0.4
    bg = dark_bg(VBG1, VBG2)
    notifs = [(0.3, RED, "!", "Konto zablokowane", "Naruszenie regulaminu"),
              (T["t1"], RED, "x", "Nowe konto?", "NIE. To tylko pogarsza sprawę"),
              (T["t2"], TEAL, "v", "Wiadomość wysłana", "Opis + dowody w załączniku"),
              (T["t3"], AMBER, "!", "Odmowa?", "Piszę jeszcze raz"),
              (T["kons"], GREEN, "v", "Odpisuje inny konsultant", "Sprawdzamy Twoje konto")]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        rr(d, [130, 300, 790, 1260], (14, 14, 16), 70, outline=(80, 80, 86), width=7)
        rr(d, [150, 320, 770, 1240], (20, 24, 32), 55)
        rr(d, [CX - 70, 335, CX + 70, 365], (6, 6, 8), 15)
        text(d, (CX, 470), "09:41", 120, WHITE)
        text(d, (CX, 555), "niedziela, 29 listopada", 30, GREY, bold=True)
        for i, (tt, col, kind, ti, su) in enumerate(notifs):
            p = prog(t, tt)
            if p <= 0:
                continue
            y = 620 + i * 125 + int((1 - p) * 40)
            w = int(580 * p)
            rr(d, [CX - 290, y, CX - 290 + w, y + 110], (46, 50, 60), 28)
            if p > 0.9:
                dot_icon(d, CX - 235, y + 55, col, kind)
                text(d, (CX - 185, y + 38), ti, 32, WHITE, anchor="lm")
                text(d, (CX - 185, y + 78), su, 25, (170, 170, 175), anchor="lm", bold=True)
        if not observuj(d, t, T):
            word_pop(img, ws, t, 1400, PINK, size=90)
        return img
    out("A_telefon", dur, draw)


# ---------------- B: pieczęć ----------------
def stamp(img, label, col, cx, cy, size, angle, scale=1.0):
    f = font(size)
    bb = f.getbbox(label)
    w, h = bb[2] - bb[0] + 70, bb[3] - bb[1] + 60
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([0, 0, w - 1, h - 1], radius=18, outline=col + (255,), width=10)
    ld.text((w // 2, h // 2 - bb[1] // 2 + 4), label, font=f, fill=col + (255,), anchor="mm")
    layer = layer.rotate(angle, expand=True, resample=Image.BICUBIC)
    if scale != 1.0:
        layer = layer.resize((int(layer.width * scale), int(layer.height * scale)))
    img.paste(layer, (int(cx - layer.width / 2), int(cy - layer.height / 2)), layer)


def b():
    ws, T = timing()
    dur = ws[-1][2] + 0.4
    bg = dark_bg(VBG1, VBG2)
    steps = [(T["t1"], "Bez nowego konta"), (T["t2"], "Wiadomość + dowody"), (T["t3"], "Odmowa? Napisz jeszcze raz")]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        rr(d, [100, 340, 820, 900], (238, 234, 224), 26)
        d.ellipse([140, 385, 260, 505], fill=(170, 170, 176))
        text(d, (300, 420), "KONTO UŻYTKOWNIKA", 40, (35, 35, 40), anchor="lm")
        text(d, (300, 470), "status:", 30, (110, 110, 115), anchor="lm", bold=True)
        for k in range(4):
            d.rounded_rectangle([140, 560 + k * 70, 780 - (k % 2) * 160, 584 + k * 70], radius=12, fill=(206, 202, 192))
        # stamps
        s1 = T["sp"] or 1.5
        if t >= 0.6:
            p = ease((t - 0.6) / 0.18)
            if t < T["kons"]:
                stamp(img, "ZABLOKOWANE", RED, 460, 720, 84, 12, 1.6 - 0.6 * p)
        if t >= T["kons"]:
            p = ease((t - T["kons"]) / 0.18)
            stamp(img, "ODWOŁANIE WYSŁANE", (30, 150, 80), 460, 720, 54, 8, 1.6 - 0.6 * p)
        d = ImageDraw.Draw(img)
        for i, (tt, lab) in enumerate(steps):
            y = 960 + i * 100
            p = prog(t, tt)
            rr(d, [60, y, 60 + int(800 * (0.35 + 0.65 * p)) if p > 0 else 60 + 280, y + 80], (34, 38, 44) if p > 0 else (24, 26, 30), 26)
            if p > 0.9:
                d.ellipse([78, y + 12, 134, y + 68], fill=GREEN)
                check(d, 106, y + 42, 1.0, (20, 20, 20))
                text(d, (160, y + 40), lab, 34, WHITE, anchor="lm")
        if not observuj(d, t, T, 1390):
            word_pop(img, ws, t, 1410, PINK, size=90)
        return img
    out("B_pieczec", dur, draw)


# ---------------- C: czat ----------------
def wrap(txt, size, maxw):
    f = font(size); words_, lines, cur = txt.split(), [], ""
    for w in words_:
        c = (cur + " " + w).strip()
        if f.getlength(c) <= maxw:
            cur = c
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def c():
    ws, T = timing()
    dur = ws[-1][2] + 0.4
    bg = dark_bg(VBG1, VBG2)
    msgs = [(0.4, "L", "Twoje konto zostało zablokowane."),
            (T["sp"], "R", "Spokojnie."),
            (T["t1"], "R", "1. Nie zakładam nowego konta"),
            (T["t2"], "R", "2. Piszę do supportu, z dowodami"),
            (T["odm"], "L", "Odmowa."),
            (T["kons"] - 0.2, "L", "Tu nowy konsultant. Sprawdzam sprawę.")]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        rr(d, [60, 320, 860, 410], (34, 38, 44), 30)
        d.ellipse([80, 335, 140, 395], fill=TEAL)
        text(d, (160, 355), "Support", 34, WHITE, anchor="lm")
        text(d, (160, 388), "pisze…" if int(t * 2) % 2 else "online", 22, GREY, anchor="lm", bold=True)
        y = 450
        for tt, side, msg in msgs:
            lines = wrap(msg, 34, 520)
            h = 28 + 46 * len(lines)
            if tt is None or t < tt - (0.6 if side == "L" else 0):
                continue
            if side == "L" and t < tt:   # kropki pisania
                rr(d, [60, y, 220, y + 70], (44, 48, 56), 30)
                for k in range(3):
                    yy = y + 35 - 8 * max(0, math.sin(t * 9 - k * 0.8))
                    d.ellipse([92 + k * 40 - 9, yy - 9, 92 + k * 40 + 9, yy + 9], fill=GREY)
                continue
            p = prog(t, tt, 0.2)
            w = max(f_len := int(max(font(34).getlength(l) for l in lines)) + 56, 120)
            x0 = 60 if side == "L" else 860 - w
            col = (44, 48, 56) if side == "L" else (200, 60, 130)
            rr(d, [x0, y + int((1 - p) * 20), x0 + w, y + h + int((1 - p) * 20)], col, 32)
            if p > 0.6:
                for i, ln in enumerate(lines):
                    text(d, (x0 + 28, y + 24 + 46 * i + 20), ln, 34, WHITE, anchor="lm")
            y += h + 24
        if not observuj(d, t, T, 1360):
            word_pop(img, ws, t, 1400, PINK, size=90)
        return img
    out("C_czat", dur, draw)


# ---------------- D: mail do supportu (pisanie) ----------------
def typed(s, t, t0, t1_):
    if t <= t0:
        return ""
    k = min(1.0, (t - t0) / max(0.1, t1_ - t0))
    return s[:int(len(s) * k)] + ("|" if k < 1.0 and int(t * 4) % 2 == 0 else "")


def d_():
    ws, T = timing()
    dur = ws[-1][2] + 0.4
    bg = dark_bg(VBG1, VBG2)

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        rr(d, [60, 330, 860, 1250], (30, 33, 40), 30)
        rr(d, [60, 330, 860, 400], (46, 50, 60), 30)
        for k, c_ in enumerate([RED, AMBER, GREEN]):
            d.ellipse([90 + k * 36 - 11, 365 - 11, 90 + k * 36 + 11, 365 + 11], fill=c_)
        second = t >= T["odm"] + 0.6
        text(d, (CX + 40, 365), "Odwołanie nr 2" if second else "Nowa wiadomość: Support", 28, GREY, bold=True)
        if t >= T["odm"]:   # odmowa
            p = prog(t, T["odm"], 0.2)
            if not second:
                rr(d, [90, 430, 90 + int(740 * p), 540], (110, 30, 36), 24)
                if p > 0.9:
                    text(d, (130, 485), "Odmowa. Decyzja pozostaje bez zmian.", 30, WHITE, anchor="lm")
        if not second:
            text(d, (100, 600 if t >= T["odm"] else 470), "Temat:", 30, GREY, anchor="lm", bold=True)
            yb = 600 if t >= T["odm"] else 470
            text(d, (230, yb), typed("Odwołanie od blokady", t, T["sp"], T["t1"]), 32, WHITE, anchor="lm")
            body = ["Dzień dobry,", "proszę o ponowne sprawdzenie", "mojego konta. Dowody w załączniku."]
            starts = [T["t2"], T["t2"] + 0.8, T["t2"] + 1.6]
            for i, ln in enumerate(body):
                text(d, (100, yb + 100 + i * 64), typed(ln, t, starts[i], starts[i] + 0.8), 32, WHITE, anchor="lm")
            for i, nm in enumerate(["zakupy.pdf", "zdjecia.jpg"]):
                p = prog(t, T["dow"] + i * 0.3 if T["dow"] else None)
                if p > 0:
                    rr(d, [100 + i * 280, yb + 330, 100 + i * 280 + int(250 * p), yb + 395], (46, 50, 60), 20)
                    if p > 0.9:
                        text(d, (225 + i * 280, yb + 362), nm, 28, TEAL)
        else:
            text(d, (100, 470), typed("Odwołanie nr 2: ponawiam prośbę.", t, T["odm"] + 0.6, T["kons"] - 0.4), 32, WHITE, anchor="lm")
            text(d, (100, 560), typed("Nowe dowody w załączniku.", t, T["odm"] + 1.8, T["kons"]), 32, WHITE, anchor="lm")
        # przycisk wyślij
        pressed = (t >= T["t3"] and t < T["odm"]) or t >= T["kons"]
        rr(d, [560, 1130, 830, 1215], GREEN if pressed else PINK, 30)
        text(d, (695, 1172), "Wysłano" if pressed else "Wyślij", 36, (20, 20, 20))
        if not observuj(d, t, T, 1360):
            word_pop(img, ws, t, 1400, PINK, size=90)
        return img
    out("D_mail", dur, draw)


# ---------------- E: kinetyczny tekst ----------------
def e():
    ws, T = timing()
    dur = ws[-1][2] + 0.4
    bg = dark_bg((26, 12, 14), (10, 8, 9))
    fall = [((i * 197) % 800 + 60, (i * 331) % 1200, 0.5 + (i % 4) * 0.25, 70 + (i % 3) * 40) for i in range(9)]

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        for x, y0, sp, sz in fall:
            y = (y0 + t * 220 * sp) % 1500 + 200
            d.ellipse([x - sz // 2, y - sz // 2, x + sz // 2, y + sz // 2], outline=(62, 26, 30), width=8)
            d.line([(x - sz * .35, y + sz * .35), (x + sz * .35, y - sz * .35)], fill=(62, 26, 30), width=8)
        sh = lambda a: (int(math.sin(t * 60) * a), int(math.cos(t * 47) * a))
        if t < T["t1"]:
            ox, oy = sh(8)
            k = ease(t / 0.2)
            if int(t * 6) % 2 == 0 and t < 1.5:
                d.rectangle([0, 0, W, H], fill=(60, 12, 16))
            text(d, (CX + ox, 600 + oy), "BAN", int(300 * (0.6 + 0.4 * k)), RED, stroke=8)
            text(d, (CX, 820), "NA VINTED?", int(100 * (0.6 + 0.4 * k)), WHITE, stroke=4)
        elif t < T["obs"]:
            stages = [(T["t1"], "1", ["NIE ZAKŁADAJ", "NOWEGO", "KONTA"]),
                      (T["t2"], "2", ["NAPISZ", "SPOKOJNIE", "I Z DOWODAMI"]),
                      (T["t3"], "3", ["ODMOWA?", "PISZ", "JESZCZE RAZ"])]
            tt, num, lines = [s for s in stages if t >= s[0]][-1]
            p = prog(t, tt, 0.18)
            ox, oy = sh(6 * (1 - p))
            text(d, (CX, 430), num, int(380 * (0.7 + 0.3 * p)), RED, stroke=6)
            for i, ln in enumerate(lines):
                lp = prog(t, tt + 0.15 * i, 0.18)
                sz = 96 if len(ln) < 10 else 76
                text(d, (CX + ox, 780 + i * 130 + int((1 - lp) * 40) + oy), ln, int(sz * (0.8 + 0.2 * lp)), WHITE if i < 2 else PINK, stroke=4)
        else:
            observuj(d, t, T, 700)
            text(d, (CX, 520), "ZOSTAW", 80, WHITE, stroke=4)
        # equalizer głosu
        for k in range(15):
            hgt = 20 + 220 * min(1, r * 1.6) * (0.4 + 0.6 * abs(math.sin(t * 9 + k * 1.3)))
            d.rounded_rectangle([140 + k * 46, 1450 - hgt, 140 + k * 46 + 28, 1450], radius=10, fill=PINK if k % 2 else RED)
        return img
    out("E_tekst", dur, draw)


if __name__ == "__main__":
    fn = dict(a=a, b=b, c=c, d=d_, e=e)
    for n in sys.argv[1:]:
        fn[n]()
