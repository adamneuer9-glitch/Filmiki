#!/usr/bin/env python3
"""Lepsze jutro -> LEKTURY I MATURA (od 30.11.2026).
Ludziki (anim.stickman) odgrywają fabułę lektury pod lektora ElevenLabs; sceny przełączane po słowach-kluczach
(znaczniki czasu słów z faster-whisper). Napisy słowo po słowie w bezpiecznej strefie (x 60-860, y 300-1500).
Użycie: lektury.py lalka   (wymaga rolki/lektury/<nazwa>_voice.mp3)"""
import math, os, sys, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, font, stickman, find, words

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/rolki/lektury"
os.makedirs(OUT, exist_ok=True)
CX = 460
BG1, BG2 = (26, 24, 38), (12, 11, 20)
YEL = (255, 214, 70)
WHITE = (240, 240, 248)
FLOOR_Y = 1250


def grad():
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(a * (1 - k) + b * k) for a, b in zip(BG1, BG2)))
    d.rectangle([0, FLOOR_Y, W, H], fill=(20, 18, 30))
    d.line([(0, FLOOR_Y), (W, FLOOR_Y)], fill=(60, 56, 84), width=4)
    return im


def caption(img, ws, t, y=1395, size=96, col=YEL):
    cur = None
    for w, a, b in ws:
        if a - 0.02 <= t <= b + 0.12:
            cur = (w, a)
    if not cur:
        return
    w, a = cur
    w = w.strip(".,!?…:;\"„”").upper()
    if not w:
        return
    sz = int(size * (0.7 + 0.3 * ease((t - a) / 0.09)))
    d = ImageDraw.Draw(img)
    while d.textlength(w, font=font(sz)) > 760 and sz > 40:
        sz -= 6
    d.text((CX, y), w, font=font(sz), fill=col, anchor="mm", stroke_width=max(4, sz // 14), stroke_fill=(10, 10, 16))


def label(d, x, y, s, col=YEL, size=34):
    f = font(size)
    w = d.textlength(s, font=f)
    d.rounded_rectangle([x - w / 2 - 14, y - size * 0.7, x + w / 2 + 14, y + size * 0.7], radius=12, fill=(10, 10, 16))
    d.text((x, y), s, font=f, fill=col, anchor="mm")


def note(d, s, y=560, size=44, col=WHITE):
    f = font(size)
    lines, cur = [], ""
    for wd in s.split(" "):
        test = (cur + " " + wd).strip()
        if d.textlength(test, font=f) <= 760 or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = wd
    lines.append(cur)
    for i, l in enumerate(lines):
        d.text((CX, y + i * size * 1.2), l, font=f, fill=col, anchor="mm", stroke_width=3, stroke_fill=(10, 10, 16))


def person(d, x, t, name, col, pose=None, s=1.0, ncol=YEL, y=1050, walk=False):
    p = dict(pose or {})
    if walk:
        k = math.sin(t * 9)
        p.setdefault("ll", 0.35 * k)
        p.setdefault("rl", -0.35 * k)
        p.setdefault("la", 0.4 * -k)
        p.setdefault("ra", 0.4 * k)
    bob = 4 * math.sin(t * 3 + x)
    hx, hy, hr = stickman(d, x, y + bob, s=s, color=col, pose=p)
    if name:
        label(d, hx, hy - hr - 40, name, ncol, size=30)
    return hx, hy, hr


def heart(d, x, y, r, col=(235, 70, 90)):
    d.ellipse([x - r, y - r, x, y], fill=col)
    d.ellipse([x, y - r, x + r, y], fill=col)
    d.polygon([(x - r, y - r / 2), (x + r, y - r / 2), (x, y + r)], fill=col)


# ================================================================ LALKA
def lalka(ws, dur):
    bg = grad()
    K = lambda w, n=1, dflt=None: find(ws, w, n, dflt)
    t_war = K("Warszawa", 1, 3.0)
    t_iza = K("zakochuje", 1, t_war + 2.5)
    t_sub = K("subiektem", 1, t_iza + 2)
    t_pow = K("powstaniu", 1, t_sub + 1.5)
    t_syb = K("Syberie", 1, t_pow + 1.2)
    t_maj = K("Majatek", 1, t_syb + 1.2)
    t_rob = K("robi", 1, t_maj + 3)
    t_poc = K("pociagu", 1, t_rob + 3)
    t_zal = K("Zalamany", 1, t_poc + 4)
    t_rat = K("Ratuje", 1, t_zal + 1.5)
    t_zak = K("Zakonczenie", 1, t_rat + 2)
    t_wyl = K("wylatuja", 1, t_zak + 2)
    t_mat = K("mature", 1, t_wyl + 2)
    t_zap = K("Zapisz", 1, t_mat + 3)
    WOK, IZA, STA, WYS = (236, 236, 244), (255, 170, 205), (140, 200, 255), (255, 170, 90)

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), "LALKA · Bolesław Prus", font=font(34, True), fill=(170, 166, 200), anchor="mm")
        if t < t_war:                                   # HAK
            k = ease(t / 0.3)
            d.text((CX, 470), "LALKA", font=font(int(150 * (0.8 + 0.2 * k))), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=(10, 10, 16))
            d.text((CX, 590), "w 40 sekund", font=font(62), fill=WHITE, anchor="mm")
            note(d, "zanim ktoś zapyta Cię na maturze", 690, 44, (200, 200, 220))
            person(d, 300, t, "WOKULSKI", WOK)
            person(d, 620, t, "IZABELA", IZA, ncol=(255, 170, 205))
        elif t < t_sub:                                 # Warszawa, Wokulski + Izabela
            for i, (bx, bh) in enumerate([(70, 260), (180, 340), (300, 220), (640, 300), (760, 380)]):
                d.rectangle([bx, FLOOR_Y - bh, bx + 95, FLOOR_Y], fill=(40, 38, 60))
                for yy in range(FLOOR_Y - bh + 30, FLOOR_Y - 30, 50):
                    d.rectangle([bx + 20, yy, bx + 36, yy + 22], fill=(240, 200, 100))
                    d.rectangle([bx + 58, yy, bx + 74, yy + 22], fill=(240, 200, 100))
            note(d, "Warszawa, 2. połowa XIX wieku", 500, 46)
            person(d, 300, t, "WOKULSKI · kupiec", WOK)
            if t >= t_iza - 0.6:
                person(d, 620, t, "IZABELA ŁĘCKA", IZA, ncol=(255, 170, 205))
                if t >= t_iza:
                    heart(d, 460 + 6 * math.sin(t * 8), 860, 40 + 6 * math.sin(t * 8))
        elif t < t_maj:                                 # przeszłość
            if t < t_pow:
                note(d, "subiekt w winiarni", 500, 50)
                person(d, CX, t, "WOKULSKI", WOK, pose=dict(ra=-1.6, rae=0.0))
                d.rectangle([CX - 270, 760, CX - 130, 776], fill=(200, 200, 210))
                d.ellipse([CX - 220, 726, CX - 180, 760], fill=(180, 60, 80))
            elif t < t_syb:
                note(d, "powstanie styczniowe (1863)", 500, 50)
                person(d, CX - 40, t, "WOKULSKI", WOK, pose=dict(ra=-2.6, la=0.6), walk=True)
                d.line([(CX + 60, 700), (CX + 60, 560)], fill=(200, 200, 210), width=8)
                d.rectangle([CX + 64, 560, CX + 190, 610], fill=(240, 240, 248))
                d.rectangle([CX + 64, 610, CX + 190, 660], fill=(220, 50, 60))
            else:
                note(d, "zesłanie na Syberię", 500, 50, (180, 220, 255))
                for i in range(40):
                    x = (i * 97 + 30) % 800 + 70
                    y = (i * 151 + t * 160) % 760 + 560
                    d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(230, 240, 255))
                person(d, CX, t, "WOKULSKI", WOK, pose=dict(la=0.2, ra=-0.2, torso=0.15))
        elif t < t_rob:                                 # fortuna
            note(d, "wojna rosyjsko-turecka: dostawy dla wojska", 500, 44)
            person(d, 260, t, "WOKULSKI", WOK, pose=dict(ra=-2.4, la=2.4))
            n = int(min(12, (t - t_maj) * 6))
            for i in range(n):
                cx, cy = 620 + (i % 3) * 70 - 70, 1220 - (i // 3) * 60
                d.rectangle([cx - 30, cy - 26, cx + 30, cy + 26], fill=(160, 110, 60), outline=(90, 60, 30), width=4)
            d.text((640, 760), "$$$", font=font(90), fill=YEL, anchor="mm")
        elif t < t_poc:                                 # robi wszystko dla Izabeli
            note(d, "kupuje kamienicę Łęckich, wchodzi do salonów", 500, 44)
            d.rectangle([560, 720, 840, FLOOR_Y], fill=(70, 64, 96))
            d.polygon([(545, 720), (700, 640), (855, 720)], fill=(90, 80, 120))
            for yy in (770, 880, 990, 1100):
                for xx in (590, 670, 750):
                    d.rectangle([xx, yy, xx + 50, yy + 60], fill=(240, 200, 100))
            if t > t_rob + 1.0:
                d.text((700, 940), "KUPIONA", font=font(54), fill=(235, 70, 90), anchor="mm", stroke_width=4, stroke_fill=(255, 255, 255))
            person(d, 260, t, "WOKULSKI", WOK, pose=dict(ra=-1.3))
        elif t < t_zal:                                 # pociąg
            note(d, "w pociągu: flirt po angielsku", 500, 46)
            for i in range(8):
                x = (i * 140 - t * 400) % 1000 - 60
                d.line([(x, 600), (x - 60, 600)], fill=(80, 76, 110), width=6)
            d.rounded_rectangle([60, 660, 860, 1240], radius=40, fill=(56, 52, 84))
            for xx in (110, 330, 550):
                d.rounded_rectangle([xx, 700, xx + 180, 820], radius=16, fill=(30, 28, 48))
            person(d, 230, t, "WOKULSKI", WOK, pose=dict(torso=-0.15))
            person(d, 560, t, "IZABELA", IZA, ncol=(255, 170, 205))
            person(d, 740, t, "STARSKI", STA, ncol=STA, pose=dict(la=0.9))
            if t > t_poc + 0.8:
                for i, (bx, by) in enumerate([(560, 640), (740, 600)]):
                    if int(t * 2 + i) % 2 == 0:
                        d.rounded_rectangle([bx - 60, by - 40, bx + 60, by + 30], radius=20, fill=(255, 255, 255))
                        d.text((bx, by - 5), "EN", font=font(40), fill=(30, 30, 40), anchor="mm")
                d.text((230, 640), "!", font=font(110), fill=(235, 70, 90), anchor="mm")
        elif t < t_zak:                                 # tory i ratunek
            note(d, "załamany kładzie się na torach", 500, 46)
            d.line([(60, 1150), (860, 1150)], fill=(150, 150, 170), width=10)
            d.line([(60, 1210), (860, 1210)], fill=(150, 150, 170), width=10)
            for x in range(80, 860, 70):
                d.rectangle([x, 1140, x + 26, 1222], fill=(110, 80, 50))
            if t < t_rat:
                person(d, 560, t, "", WOK, pose=dict(torso=math.pi / 2, la=1.4, ra=1.6, ll=1.5, rl=1.7), y=1150)
                label(d, 420, 1060, "WOKULSKI", YEL, 30)
            else:
                note(d, "ratuje go dróżnik Wysocki", 580, 46, (255, 190, 120))
                k = ease((t - t_rat) / 0.8)
                person(d, 380 - 60 * k, t, "WOKULSKI", WOK, pose=dict(torso=math.pi / 2 * (1 - k), la=1.0))
                person(d, 720 - 120 * k, t, "WYSOCKI", WYS, ncol=WYS, pose=dict(la=1.5, ra=1.2), walk=k < 1)
        elif t < t_mat:                                 # zakończenie otwarte
            note(d, "zakończenie otwarte: Wokulski znika", 500, 46)
            for (x0, h) in [(150, 300), (300, 220), (520, 340), (690, 180)]:
                d.rectangle([x0, FLOOR_Y - h, x0 + 110, FLOOR_Y], fill=(90, 86, 104))
                d.polygon([(x0, FLOOR_Y - h), (x0 + 50, FLOOR_Y - h - 50), (x0 + 110, FLOOR_Y - h)], fill=(90, 86, 104))
            label(d, CX, 1200, "ruiny zamku w Zasławiu", (220, 220, 230), 32)
            if t >= t_wyl:
                k = (t - t_wyl) * 2.2
                for i, c in enumerate([(255, 220, 90), (255, 150, 60), (235, 70, 60)]):
                    rr = 80 + 120 * k * (1 - i * 0.2)
                    d.ellipse([CX - rr, 940 - rr, CX + rr, 940 + rr], fill=c)
                d.text((CX, 940), "?", font=font(160), fill=(30, 26, 40), anchor="mm")
        elif t < t_zap:                                 # na maturę
            d.rounded_rectangle([70, 520, 850, 1200], radius=40, fill=(34, 30, 52), outline=YEL, width=6)
            d.text((CX, 600), "NA MATURĘ ZAPAMIĘTAJ:", font=font(46), fill=YEL, anchor="mm")
            note(d, "Wokulski = romantyk", 760, 64)
            note(d, "+ pozytywista", 860, 64)
            note(d, "w jednej osobie", 960, 50, (200, 200, 220))
            person(d, 760, t, "", WOK, s=0.55, y=1150)
        else:                                           # CTA
            d.text((CX, 600), "ZAPISZ", font=font(110), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
            d.text((CX, 720), "przed sprawdzianem", font=font(56), fill=WHITE, anchor="mm")
            d.text((CX, 900), "Obserwuj:", font=font(46), fill=(200, 200, 220), anchor="mm")
            d.text((CX, 980), "jutro kolejna lektura", font=font(56), fill=WHITE, anchor="mm")
            person(d, 300, t, "", WOK, s=0.6, y=1180, pose=dict(ra=-2.6))
            person(d, 620, t, "", IZA, s=0.6, y=1180, pose=dict(la=2.6))
        caption(img, ws, t)
        return img
    return draw


def hook_card(d, t, title, sub="w 40 sekund", tsize=130):
    k = ease(t / 0.3)
    f = tsize
    while d.textlength(title, font=font(f)) > 780 and f > 60:
        f -= 6
    d.text((CX, 470), title, font=font(int(f * (0.8 + 0.2 * k))), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=(10, 10, 16))
    d.text((CX, 590), sub, font=font(62), fill=WHITE, anchor="mm")


def end_cards(d, t, kind, l1, l2, l3=""):
    if kind == "matura":
        d.rounded_rectangle([70, 520, 850, 1200], radius=40, fill=(34, 30, 52), outline=YEL, width=6)
        d.text((CX, 600), "NA MATURĘ ZAPAMIĘTAJ:", font=font(46), fill=YEL, anchor="mm")
        note(d, l1, 760, 62)
        note(d, l2, 880, 54, (220, 220, 235))
        if l3:
            note(d, l3, 1000, 46, (200, 200, 220))
    else:
        d.text((CX, 600), "ZAPISZ", font=font(110), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 720), "przed sprawdzianem", font=font(56), fill=WHITE, anchor="mm")
        d.text((CX, 900), "Obserwuj:", font=font(46), fill=(200, 200, 220), anchor="mm")
        d.text((CX, 980), "jutro kolejna lektura", font=font(56), fill=WHITE, anchor="mm")


SCENE_TS = []


def scenes(ws, keys):
    """keys: [(słowo, nth, fn)] -> funkcja zwracająca (fn, czas_startu_sceny) dla czasu t"""
    ts = []
    last = 0.0
    for w, n, fn in keys:
        a = find(ws, w, n, None) if w else 0.0
        if a is None:
            a = last + 1.5
        ts.append((a, fn))
        last = a

    SCENE_TS[:] = [a for a, fn in ts]

    def pick(t):
        cur = ts[0]
        for a, fn in ts:
            if t >= a - 0.05:
                cur = (a, fn)
        return cur[1], cur[0]
    return pick


# ================================================================ ZBRODNIA I KARA
def zbrodnia(ws, dur):
    bg = grad()
    RAS, LICH, LIZ, POR, SON = (236, 236, 244), (170, 170, 180), (200, 190, 160), (140, 200, 255), (255, 200, 120)

    def s_hook(d, t, t0):
        hook_card(d, t, "ZBRODNIA I KARA")
        note(d, "zanim ktoś zapyta Cię na maturze", 690, 44, (200, 200, 220))
        person(d, CX, t, "RASKOLNIKOW", RAS)

    def s_peters(d, t, t0):
        for bx, bh in [(70, 300), (190, 220), (640, 340), (760, 260)]:
            d.rectangle([bx, FLOOR_Y - bh, bx + 100, FLOOR_Y], fill=(44, 42, 62))
        note(d, "Petersburg, XIX wiek", 500, 48)
        person(d, 300 + 60 * (t - t0), t, "RASKOLNIKOW · student", RAS, walk=True)

    def s_teoria(d, t, t0):
        note(d, "teoria: wybitni mogą łamać prawo", 500, 46)
        d.ellipse([480, 600, 840, 820], fill=(250, 250, 252))
        d.ellipse([440, 840, 470, 870], fill=(250, 250, 252))
        d.text((660, 680), "NAPOLEON", font=font(44), fill=(30, 30, 40), anchor="mm")
        d.text((660, 750), "= wolno mu?", font=font(38, True), fill=(30, 30, 40), anchor="mm")
        person(d, 300, t, "RASKOLNIKOW", RAS, pose=dict(ra=-2.4, rae=0.6))

    def s_zabija(d, t, t0):
        note(d, "zabija siekierą lichwiarkę", 500, 48)
        k = ease((t - t0 - 0.4) / 0.4)
        person(d, 300, t, "RASKOLNIKOW", RAS, pose=dict(ra=-2.8 + 2.0 * k))
        d.line([(380, 700 + 160 * k), (430, 640 + 160 * k)], fill=(150, 150, 160), width=10)
        person(d, 640, t, "LICHWIARKA", LICH, ncol=LICH, pose=dict(torso=1.4 * k))
        if 0.35 < t - t0 < 0.6:
            d.rectangle([0, 0, W, H], fill=(120, 20, 30))

    def s_liza(d, t, t0):
        note(d, "wraca siostra, Lizawieta — ją też zabija", 500, 44)
        person(d, 300, t, "RASKOLNIKOW", RAS, pose=dict(ra=-2.2))
        person(d, 700 - 120 * ease((t - t0) / 0.8), t, "LIZAWIETA", LIZ, ncol=LIZ, walk=t - t0 < 0.8)

    def s_lup(d, t, t0):
        note(d, "łup pod kamieniem — nawet nie zagląda", 500, 44)
        d.ellipse([520, 1120, 820, 1260], fill=(110, 106, 120))
        d.rectangle([600, 1150, 680, 1200], fill=(160, 120, 60))
        person(d, 300, t, "RASKOLNIKOW", RAS, pose=dict(torso=0.3, ra=-0.8))

    def s_goraczka(d, t, t0):
        note(d, "zamiast triumfu: gorączka i strach", 500, 46, (255, 150, 150))
        sh = 8 * math.sin(t * 40)
        person(d, CX + sh, t, "RASKOLNIKOW", RAS, pose=dict(la=2.6, ra=-2.6, lae=0.8, rae=-0.8))
        for i in range(5):
            y = 700 + ((t * 300 + i * 70) % 300)
            d.ellipse([CX + 90 + i * 8, y, CX + 102 + i * 8, y + 18], fill=(140, 200, 255))

    def s_porfiry(d, t, t0):
        note(d, "śledczy Porfiry: gra w kotka i myszkę", 500, 44)
        a = (t - t0) * 2.2
        person(d, CX + 220 * math.cos(a), t, "PORFIRY", POR, ncol=POR, walk=True)
        person(d, CX, t, "RASKOLNIKOW", RAS, pose=dict(la=0.1, ra=-0.1))

    def s_sonia(d, t, t0):
        note(d, "Sonia czyta o wskrzeszeniu Łazarza", 500, 46, SON)
        d.ellipse([480, 720, 820, 1060], fill=(70, 60, 50))
        person(d, 300, t, "RASKOLNIKOW", RAS, pose=dict(torso=0.25))
        person(d, 650, t, "SONIA", SON, ncol=SON, pose=dict(ra=-1.3, la=1.3))
        d.rectangle([560, 820, 640, 880], fill=(240, 236, 224))

    def s_wina(d, t, t0):
        note(d, "przyznaje się do winy → katorga na Syberii", 500, 44)
        for i in range(30):
            x = (i * 97 + 30) % 800 + 70
            y = (i * 151 + t * 160) % 760 + 560
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(230, 240, 255))
        person(d, 340, t, "RASKOLNIKOW", RAS, pose=dict(la=0.5, ra=-0.5))
        d.line([(300, 900), (380, 900)], fill=(150, 150, 160), width=8)

    def s_jedzie(d, t, t0):
        s_wina(d, t, t0)
        person(d, 720 - 120 * ease((t - t0) / 0.8), t, "SONIA jedzie za nim", SON, ncol=SON, walk=t - t0 < 0.8)
        heart(d, 520, 1000, 32)

    def s_mat(d, t, t0):
        end_cards(d, t, "matura", "kara = sumienie", "nie więzienie")

    def s_cta(d, t, t0):
        end_cards(d, t, "cta", "", "")

    pick = scenes(ws, [("", 1, s_hook), ("Petersburg", 1, s_peters), ("wierzy", 1, s_teoria), ("zabija", 1, s_zabija),
                       ("wraca", 1, s_liza), ("Lup", 1, s_lup), ("Zamiast", 1, s_goraczka), ("Sedzia", 1, s_porfiry),
                       ("Ratunkiem", 1, s_sonia), ("przyznaje", 1, s_wina), ("Sonia", 2, s_jedzie), ("mature", 1, s_mat),
                       ("Zapisz", 1, s_cta)])

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), "ZBRODNIA I KARA · Fiodor Dostojewski", font=font(32, True), fill=(170, 166, 200), anchor="mm")
        fn, t0 = pick(t)
        fn(d, t, t0)
        caption(img, ws, t)
        return img
    return draw


# ================================================================ WESELE
def wesele(ws, dur):
    bg = grad()
    PM, PN, GOS, JAS, WER, GH = (236, 236, 244), (255, 170, 205), (200, 220, 160), (255, 190, 120), (230, 230, 230), (190, 200, 230)

    def chochol(d, x, t, s=1.0):
        sway = 10 * math.sin(t * 2.5)
        d.polygon([(x - 90 * s, FLOOR_Y), (x + 90 * s, FLOOR_Y), (x + sway, FLOOR_Y - 320 * s)], fill=(196, 160, 80))
        for i in range(6):
            yy = FLOOR_Y - 40 * s - i * 45 * s
            d.line([(x - 70 * s + i * 10 * s, yy), (x + 70 * s - i * 10 * s, yy - 10)], fill=(150, 116, 50), width=5)
        label(d, x, FLOOR_Y - 360 * s, "CHOCHOŁ", (230, 200, 120), 30)

    def horn(d, x, y, s=1.0):
        d.polygon([(x - 50 * s, y - 10 * s), (x + 40 * s, y - 34 * s), (x + 50 * s, y + 20 * s), (x - 50 * s, y + 10 * s)], fill=(255, 205, 60))
        d.ellipse([x + 30 * s, y - 40 * s, x + 66 * s, y + 26 * s], fill=(240, 170, 40))

    def hat(d, x, y):
        d.rounded_rectangle([x - 50, y - 26, x + 50, y + 10], radius=12, fill=(60, 40, 40))
        for k, c in enumerate([(40, 160, 140), (60, 90, 200), (40, 160, 140)]):
            d.ellipse([x - 14 + k * 14 - 8, y - 90, x - 14 + k * 14 + 8, y - 26], fill=c)

    def s_hook(d, t, t0):
        hook_card(d, t, "WESELE")
        note(d, "jak stracić szansę przez czapkę", 660, 46, (200, 200, 220))
        person(d, CX, t, "", JAS, ncol=JAS)
        hat(d, CX, 806)

    def s_bron(d, t, t0):
        note(d, "Bronowice pod Krakowem, 1900", 500, 48)
        d.rectangle([520, 860, 840, FLOOR_Y], fill=(210, 200, 170))
        d.polygon([(500, 870), (680, 700), (860, 870)], fill=(150, 110, 60))
        d.rectangle([640, 1060, 720, FLOOR_Y], fill=(90, 70, 50))
        person(d, 280, t, "", PM)

    def s_slub(d, t, t0):
        note(d, "poeta z miasta żeni się z chłopką", 500, 46)
        person(d, 320, t, "PAN MŁODY · poeta", PM)
        person(d, 600, t, "PANNA MŁODA", PN, ncol=PN)
        d.polygon([(560, 1060), (640, 1060), (680, 1200), (520, 1200)], fill=(255, 255, 255))
        heart(d, 460, 820, 34)

    def s_grupy(d, t, t0):
        note(d, "inteligencja i chłopi: razem, ale się nie rozumieją", 500, 42)
        for i, x in enumerate((150, 290)):
            person(d, x, t, "PANOWIE" if i == 0 else "", PM, s=0.8, y=1080, pose=dict(ra=-1.2 if i else -0.3))
        for i, x in enumerate((630, 770)):
            person(d, x, t, "CHŁOPI" if i == 0 else "", GOS, ncol=GOS, s=0.8, y=1080, pose=dict(la=1.2 if i else 0.3))
        for x in (300, 640):
            d.text((x, 650), "?", font=font(100), fill=(235, 90, 90), anchor="mm")

    def s_chochol(d, t, t0):
        note(d, "na wesele zostaje zaproszony Chochoł", 500, 46, (230, 200, 120))
        chochol(d, 620, t)
        person(d, 260, t, "PAN MŁODY", PM, pose=dict(ra=-1.6))

    def s_zjawy(d, t, t0):
        note(d, "w nocy przychodzą zjawy", 500, 48, GH)
        for i, (x, n) in enumerate([(200, "STAŃCZYK"), (460, "RYCERZ"), (720, "UPIÓR")]):
            fl = 20 * math.sin(t * 2 + i)
            person(d, x, t, n, GH, ncol=GH, y=1030 + fl, s=0.9)

    def s_wern(d, t, t0):
        note(d, "Wernyhora: złoty róg — o świcie zwołaj powstanie", 500, 42, YEL)
        person(d, 280, t, "WERNYHORA", WER, ncol=WER, pose=dict(ra=-1.5))
        person(d, 640, t, "GOSPODARZ", GOS, ncol=GOS, pose=dict(la=1.5))
        k = ease((t - t0 - 0.5) / 1.0)
        horn(d, 400 + 140 * k, 900)

    def s_oddaje(d, t, t0):
        note(d, "Gospodarz oddaje róg Jaśkowi", 500, 46)
        person(d, 280, t, "GOSPODARZ", GOS, ncol=GOS, pose=dict(ra=-1.5))
        person(d, 640, t, "JASIEK", JAS, ncol=JAS, pose=dict(la=1.5))
        k = ease((t - t0 - 0.3) / 0.9)
        horn(d, 400 + 140 * k, 900)

    def s_czapka(d, t, t0):
        note(d, "schyla się po czapkę z pawimi piórami… róg przepada", 500, 42, (255, 160, 120))
        k = ease((t - t0) / 0.6)
        person(d, CX, t, "JASIEK", JAS, ncol=JAS, pose=dict(torso=0.9 * k, ra=-0.2 - 1.0 * k))
        hat(d, CX + 170, FLOOR_Y - 20)
        hy = 780 + 480 * ease((t - t0 - 0.4) / 0.8)
        horn(d, CX - 220, min(hy, FLOOR_Y - 30))
        if t - t0 > 1.2:
            d.text((CX - 220, 900), "!", font=font(120), fill=(235, 90, 90), anchor="mm")

    def s_taniec(d, t, t0):
        note(d, "o świcie: chocholi taniec", 500, 48, (230, 200, 120))
        chochol(d, CX, t, 0.8)
        for i in range(5):
            a = t * 1.2 + i * 2 * math.pi / 5
            x = CX + 300 * math.cos(a)
            y = 1180 + 60 * math.sin(a)
            person(d, x, t, "", (200, 200, 215), s=0.55, y=y, pose=dict(la=1.2, ra=-1.2))

    def s_mat(d, t, t0):
        end_cards(d, t, "matura", "chocholi taniec =", "niemoc i uśpienie narodu")

    def s_cta(d, t, t0):
        end_cards(d, t, "cta", "", "")

    pick = scenes(ws, [("", 1, s_hook), ("Rok", 1, s_bron), ("Poeta", 1, s_slub), ("weselu", 1, s_grupy),
                       ("zaproszony", 1, s_chochol), ("nocy", 1, s_zjawy), ("Wernyhora", 1, s_wern),
                       ("oddaje", 1, s_oddaje), ("schyla", 1, s_czapka), ("zaczarowani", 1, s_taniec),
                       ("mature", 1, s_mat), ("Zapisz", 1, s_cta)])

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), "WESELE · Stanisław Wyspiański", font=font(32, True), fill=(170, 166, 200), anchor="mm")
        fn, t0 = pick(t)
        fn(d, t, t0)
        caption(img, ws, t)
        return img
    return draw


# ================================================================ PAN TADEUSZ (nowa budowa: zero planszy tytułowej, zwrot co 5-7 s)
def pantadeusz(ws, dur):
    bg = grad()
    ROB, TAD, GER, STO, ZOS, ROS = (150, 120, 90), (255, 190, 120), (200, 170, 120), (170, 140, 200), (255, 170, 205), (255, 110, 110)
    CROSS = (255, 255, 255)

    def s_hook(d, t, t0):
        k = ease(t / 0.2)
        d.text((CX, 470), "KSIĄDZ ROBAK", font=font(int(112 * (0.85 + 0.15 * k))), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=(10, 10, 16))
        d.text((CX, 600), "nie jest tym, za kogo się podaje", font=font(46), fill=WHITE, anchor="mm")
        person(d, CX, t, "ROBAK", ROB, ncol=YEL, pose=dict(la=0.1, ra=-0.1))
        d.polygon([(CX - 60, 840), (CX + 60, 840), (CX, 760)], fill=(60, 50, 40))
        d.text((CX + 120 + 6 * math.sin(t * 9), 820), "?", font=font(150), fill=(235, 90, 90), anchor="mm")

    def s_litwa(d, t, t0):
        note(d, "Litwa, 1811 · Soplicowo", 500, 50)
        d.rectangle([520, 860, 840, FLOOR_Y], fill=(210, 200, 170))
        d.polygon([(500, 870), (680, 700), (860, 870)], fill=(150, 110, 60))
        d.rectangle([640, 1060, 720, FLOOR_Y], fill=(90, 70, 50))
        for i in range(30):
            x = (i * 53) % 440 + 40
            d.line([(x, FLOOR_Y), (x + 6, FLOOR_Y - 26)], fill=(90, 140, 80), width=4)
        k = ease((t - t0) / 1.4)
        person(d, 40 + 280 * k, t, "TADEUSZ", TAD, ncol=TAD, walk=k < 1)

    def s_zamek(d, t, t0):
        note(d, "spór o zamek: Soplicowie vs Horeszkowie", 500, 44)
        d.rectangle([330, 640, 590, 1000], fill=(90, 86, 104))
        for x in (330, 400, 470, 540):
            d.rectangle([x, 600, x + 40, 640], fill=(90, 86, 104))
        d.rectangle([420, 860, 500, 1000], fill=(40, 36, 52))
        sh = 6 * math.sin(t * 7)
        person(d, 130 + sh, t, "SOPLICOWIE", TAD, ncol=TAD, s=0.8, y=1100, pose=dict(ra=-1.6))
        person(d, 780 - sh, t, "HORESZKOWIE", STO, ncol=STO, s=0.8, y=1100, pose=dict(la=1.6))

    def s_gerwazy(d, t, t0):
        note(d, "Gerwazy, klucznik Horeszków: „zemsta!”", 500, 44, (255, 160, 140))
        sh = 10 * math.sin(t * 12)
        person(d, CX + sh, t, "GERWAZY", GER, ncol=GER, pose=dict(ra=-2.6, rae=0.4))
        for i in range(4):
            a = t * 3 + i * 1.6
            d.ellipse([CX + 150 + 40 * math.cos(a) - 14, 760 + 30 * math.sin(a) - 14, CX + 150 + 40 * math.cos(a) + 14, 760 + 30 * math.sin(a) + 14], outline=YEL, width=5)
        d.text((CX - 180, 700), "!!!", font=font(100), fill=(235, 90, 90), anchor="mm")

    def s_tajem(d, t, t0):
        note(d, "w okolicy kręci się tajemniczy ksiądz", 500, 44)
        x = 880 - 560 * ease((t - t0) / 2.0)
        person(d, x, t, "KSIĄDZ ROBAK", ROB, ncol=YEL, walk=True)
        d.polygon([(x - 50, 820), (x + 50, 820), (x, 760)], fill=(60, 50, 40))
        for k in range(3):
            d.text((x - 30 + k * 30, 700 - 10 * math.sin(t * 6 + k)), "?", font=font(70), fill=(235, 90, 90), anchor="mm")

    def s_prawda(d, t, t0):
        k = ease((t - t0) / 0.5)
        d.rectangle([0, 0, W, H], fill=(18, 14, 28))
        note(d, "PRAWDA", 480, 90, YEL)
        person(d, 300, t, "", ROB, pose=dict(ra=-1.5))
        if t - t0 > 1.2:
            d.rounded_rectangle([60, 640, 860, 780], radius=24, fill=(250, 250, 252))
            d.text((CX, 710), "ROBAK = JACEK SOPLICA", font=font(52), fill=(30, 30, 40), anchor="mm")
        if t - t0 > 2.6:
            label(d, 640, 960, "OJCIEC TADEUSZA", TAD, 40)
            person(d, 640, t, "", TAD, s=0.9, y=1180)

    def s_zabil(d, t, t0):
        note(d, "dawno temu zabił Stolnika Horeszkę", 500, 46, (255, 150, 150))
        k = ease((t - t0 - 0.8) / 0.5)
        person(d, 260, t, "JACEK", ROB, ncol=YEL, pose=dict(ra=-1.55, rae=0.0))
        d.line([(340, 820), (480, 820)], fill=(200, 200, 210), width=8)
        if t - t0 > 0.8:
            d.ellipse([500 + 140 * (t - t0 - 0.8), 806, 520 + 140 * (t - t0 - 0.8), 826], fill=YEL)
        person(d, 700, t, "STOLNIK", STO, ncol=STO, pose=dict(torso=1.4 * k))
        if 0.8 < t - t0 < 1.3:
            d.rectangle([0, 0, W, H], fill=(120, 20, 30))

    def s_pokutuje(d, t, t0):
        note(d, "dziś pokutuje i szykuje powstanie", 500, 48, (180, 220, 255))
        person(d, 300, t, "ROBAK", ROB, ncol=YEL, pose=dict(la=0.4, ra=-2.4, rae=0.5))
        d.line([(400, 700), (400, 560)], fill=(200, 200, 210), width=8)
        d.rectangle([404, 560, 530, 610], fill=(240, 240, 248))
        d.rectangle([404, 610, 530, 660], fill=(220, 50, 60))
        for k in range(3):
            person(d, 560 + k * 110, t, "", (200, 200, 215), s=0.5, y=1180, walk=True)

    def s_zajazd(d, t, t0):
        note(d, "wybucha zajazd na Soplicowo", 500, 50, (255, 160, 120))
        sh = 14 * math.sin(t * 14)
        person(d, 230 + sh, t, "", GER, s=0.9, pose=dict(ra=-2.4))
        person(d, 640 - sh, t, "", TAD, s=0.9, pose=dict(la=2.4))
        for k in range(5):
            x = 150 + ((t * 300 + k * 160) % 640)
            d.text((x, 760 + 20 * math.sin(t * 8 + k)), "!", font=font(90), fill=(255, 190, 70), anchor="mm")

    def s_rosjanie(d, t, t0):
        note(d, "wkraczają Rosjanie · Robak ginie", 500, 48, (255, 130, 130))
        for k in range(4):
            x = 800 - 120 * ((t - t0) * 0.7) - k * 90
            person(d, x, t, "" if k else "ROSJANIE", (190, 80, 80), ncol=(255, 130, 130), s=0.7, y=1150, walk=True)
        k = ease((t - t0 - 1.5) / 0.6)
        person(d, 220, t, "ROBAK", ROB, ncol=YEL, y=1150, s=0.9, pose=dict(torso=1.35 * k))

    def s_zosia(d, t, t0):
        note(d, "Tadeusz i Zosia: rody się godzą", 500, 50, ZOS)
        person(d, 300, t, "TADEUSZ", TAD, ncol=TAD)
        person(d, 620, t, "ZOSIA", ZOS, ncol=ZOS)
        heart(d, 460 + 6 * math.sin(t * 8), 800, 44)
        d.polygon([(560, 1070), (680, 1070), (700, 1210), (540, 1210)], fill=(255, 255, 255))

    def s_mat(d, t, t0):
        end_cards(d, t, "matura", "epopeja narodowa", "Robak = winny, który odkupuje winę")

    def s_cta(d, t, t0):
        d.text((CX, 600), "ZAPISZ", font=font(110), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 720), "przed sprawdzianem", font=font(56), fill=WHITE, anchor="mm")
        d.text((CX, 900), "Obserwuj:", font=font(46), fill=(200, 200, 220), anchor="mm")
        d.text((CX, 980), "jutro cz. 2: motywy", font=font(56), fill=WHITE, anchor="mm")

    pick = scenes(ws, [("", 1, s_hook), ("Do", 1, s_litwa), ("wojna", 1, s_zamek), ("Gerwazy", 1, s_gerwazy),
                       ("Tymczasem", 1, s_tajem), ("prawda", 1, s_prawda), ("Dawno", 1, s_zabil), ("pokutuje", 1, s_pokutuje),
                       ("wybucha", 1, s_zajazd), ("wkraczaja", 1, s_rosjanie), ("zakochuje", 1, s_zosia),
                       ("mature", 1, s_mat), ("Zapisz", 1, s_cta)])

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), "PAN TADEUSZ · Adam Mickiewicz", font=font(32, True), fill=(170, 166, 200), anchor="mm")
        fn, t0 = pick(t)
        fn(d, t, t0)
        caption(img, ws, t)
        return img
    return draw


# ================================================================ PAN TADEUSZ cz.2: 3 motywy (hak-tajemnica: tęsknota)
def pantadeusz2(ws, dur):
    bg = grad()
    MIC, ZOS, TAD, ROB, SOP, HOR = (236, 236, 244), (255, 170, 205), (255, 190, 120), (150, 120, 90), (255, 190, 120), (170, 140, 200)

    def num(d, t, t0, n, title, col=YEL):
        k = ease((t - t0) / 0.25)
        d.rounded_rectangle([70, 380, 250, 520], radius=30, fill=col)
        d.text((160, 450), str(n), font=font(int(120 * (0.8 + 0.2 * k))), fill=(18, 16, 28), anchor="mm")
        d.text((280, 450), title, font=font(78), fill=WHITE, anchor="lm", stroke_width=4, stroke_fill=(10, 10, 16))

    def s_hook(d, t, t0):
        d.text((CX, 470), "ZA CZYM TĘSKNIŁ", font=font(84), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 580), "Mickiewicz?", font=font(110), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        person(d, CX, t, "MICKIEWICZ", MIC, pose=dict(ra=-1.2, rae=0.5))
        d.rectangle([CX + 40, 880, CX + 160, 940], fill=(240, 236, 224))
        d.text((CX + 220 + 6 * math.sin(t * 8), 800), "?", font=font(150), fill=(235, 90, 90), anchor="mm")

    def s_paryz(d, t, t0):
        note(d, "emigracja w Paryżu — a pisze o Litwie", 500, 44)
        label(d, 220, 640, "PARYŻ", (200, 200, 220), 36)
        d.rectangle([160, 680, 280, 1230], fill=(60, 56, 84))
        d.polygon([(160, 680), (220, 560), (280, 680)], fill=(80, 76, 110))
        person(d, 220, t, "", MIC, s=0.5, y=1150)
        k = ease((t - t0) / 1.5)
        for i in range(8):
            x = 320 + 520 * i / 7
            d.ellipse([x - 8, 900 - 160 * math.sin(math.pi * i / 7) * k - 8, x + 8, 900 - 160 * math.sin(math.pi * i / 7) * k + 8], fill=YEL)
        label(d, 700, 960, "LITWA", (140, 220, 150), 36)
        for x in (620, 700, 780):
            d.polygon([(x - 40, 1230), (x + 40, 1230), (x, 1080)], fill=(60, 120, 70))

    def s_m1(d, t, t0):
        num(d, t, t0, 1, "OJCZYZNA")
        for x in range(60, 860, 90):
            h = 160 + (x * 7) % 90
            d.polygon([(x - 40, FLOOR_Y), (x + 40, FLOOR_Y), (x, FLOOR_Y - h)], fill=(50, 110, 70))
        d.rectangle([380, 900, 520, 1100], fill=(210, 200, 170))
        d.polygon([(360, 910), (450, 810), (540, 910)], fill=(150, 110, 60))
        note(d, "lasy, pola, wsie opisane jak na żywo", 640, 42, (200, 220, 200))

    def s_m1b(d, t, t0):
        s_m1(d, t, t0)
        d.rounded_rectangle([90, 700, 830, 800], radius=24, fill=(250, 250, 252))
        d.text((CX, 750), "„Litwo! Ojczyzno moja!”", font=font(54), fill=(30, 30, 40), anchor="mm")

    def s_m2(d, t, t0):
        num(d, t, t0, 2, "ZGODA")
        sh = 8 * math.sin(t * 10) if t - t0 < 3.2 else 0
        person(d, 200 + sh, t, "SOPLICOWIE", SOP, ncol=SOP, s=0.9, y=1150, pose=dict(ra=-1.6))
        person(d, 720 - sh, t, "HORESZKOWIE", HOR, ncol=HOR, s=0.9, y=1150, pose=dict(la=1.6))
        d.rectangle([420, 760, 500, 830], fill=(90, 86, 104))

    def s_m2b(d, t, t0):
        num(d, t, t0, 2, "ZGODA")
        k = ease((t - t0) / 0.8)
        person(d, 200 + 140 * k, t, "TADEUSZ", TAD, ncol=TAD, s=0.9, y=1150, pose=dict(ra=-0.4))
        person(d, 720 - 140 * k, t, "ZOSIA", ZOS, ncol=ZOS, s=0.9, y=1150, pose=dict(la=0.4))
        heart(d, 460 + 6 * math.sin(t * 8), 800, 46)

    def s_m3(d, t, t0):
        num(d, t, t0, 3, "WINA I POKUTA")
        person(d, 300, t, "JACEK SOPLICA", SOP, ncol=SOP, pose=dict(ra=-1.55))
        d.line([(380, 820), (500, 820)], fill=(200, 200, 210), width=8)
        person(d, 700, t, "STOLNIK", HOR, ncol=HOR, pose=dict(torso=1.4 * ease((t - t0 - 1.0) / 0.5)))

    def s_m3b(d, t, t0):
        num(d, t, t0, 3, "WINA I POKUTA")
        person(d, 460, t, "KSIĄDZ ROBAK", ROB, ncol=YEL, pose=dict(ra=-1.0, la=1.0))
        d.rectangle([700, 760, 720, 960], fill=(220, 220, 230))
        d.rectangle([660, 810, 760, 830], fill=(220, 220, 230))

    def s_mat(d, t, t0):
        d.rounded_rectangle([70, 520, 850, 1200], radius=40, fill=(34, 30, 52), outline=YEL, width=6)
        d.text((CX, 600), "NA MATURĘ — 3 SŁOWA:", font=font(46), fill=YEL, anchor="mm")
        for i, wd in enumerate(["ojczyzna", "zgoda", "pokuta"]):
            if t - t0 > 0.4 * i:
                d.text((CX, 760 + i * 130), wd.upper(), font=font(96), fill=WHITE, anchor="mm")

    def s_cta(d, t, t0):
        d.text((CX, 600), "ZAPISZ", font=font(110), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 720), "przed sprawdzianem", font=font(56), fill=WHITE, anchor="mm")
        d.text((CX, 900), "Obserwuj:", font=font(46), fill=(200, 200, 220), anchor="mm")
        d.text((CX, 980), "jutro zakończenie wyjaśnione", font=font(48), fill=WHITE, anchor="mm")

    pick = scenes(ws, [("", 1, s_hook), ("Mieszkal", 1, s_paryz), ("Motyw", 1, s_m1), ("Zaczyna", 1, s_m1b),
                       ("Motyw", 2, s_m2), ("godza", 1, s_m2b), ("Motyw", 3, s_m3), ("potem", 1, s_m3b),
                       ("mature", 1, s_mat), ("Zapisz", 1, s_cta)])

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), "PAN TADEUSZ cz. 2 · motywy", font=font(32, True), fill=(170, 166, 200), anchor="mm")
        fn, t0 = pick(t)
        fn(d, t, t0)
        caption(img, ws, t)
        return img
    return draw


# ================================================================ ANTYGONA (hak: wiedziała, że zginie)
def antygona(ws, dur):
    bg = grad()
    ANT, ISM, KRE, POL, STR, HAJ, TEJ, EUR = (255, 190, 215), (230, 170, 255), (255, 120, 110), (180, 180, 190), (150, 170, 200), (140, 210, 255), (200, 200, 150), (255, 210, 150)

    def columns(d):
        for x in (90, 250, 650, 810):
            d.rectangle([x - 28, 700, x + 28, FLOOR_Y], fill=(70, 66, 96))
            d.rectangle([x - 40, 680, x + 40, 710], fill=(90, 86, 120))

    def crown(d, x, y):
        d.polygon([(x - 40, y), (x - 40, y - 40), (x - 20, y - 15), (x, y - 50), (x + 20, y - 15), (x + 40, y - 40), (x + 40, y)], fill=(255, 205, 60))

    def s_hook(d, t, t0):
        k = ease(t / 0.2)
        d.text((CX, 440), "WIEDZIAŁA,", font=font(int(100 * (0.85 + 0.15 * k))), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 560), "ŻE ZGINIE", font=font(int(110 * (0.85 + 0.15 * k))), fill=(255, 100, 100), anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        person(d, CX, t, "ANTYGONA", ANT, ncol=ANT, pose=dict(la=0.2, ra=-0.2))
        d.text((CX + 140, 800), "I ZROBIŁA TO", font=font(44), fill=WHITE, anchor="lm")

    def s_teby(d, t, t0):
        note(d, "Teby · nowy król Kreon", 500, 50)
        columns(d)
        person(d, CX, t, "KREON", KRE, ncol=KRE, pose=dict(ra=-2.0))
        crown(d, CX, 770)

    def s_zakaz(d, t, t0):
        note(d, "zakaz: nikt nie pochowa Polinika", 500, 46, (255, 150, 140))
        columns(d)
        person(d, 260, t, "KREON", KRE, ncol=KRE, pose=dict(ra=-2.0))
        crown(d, 260, 770)
        d.rounded_rectangle([450, 800, 800, 940], radius=20, fill=(235, 60, 60))
        d.text((625, 870), "ZAKAZ", font=font(80), fill=(255, 255, 255), anchor="mm")
        person(d, 640, t, "", POL, s=0.8, y=1230, pose=dict(torso=math.pi / 2))
        label(d, 640, 1120, "POLINIK", (200, 200, 210), 30)

    def s_umrze(d, t, t0):
        note(d, "kto złamie zakaz — umrze", 500, 52, (255, 130, 130))
        for i in range(3):
            x = 220 + 240 * i
            d.polygon([(x - 50, 800), (x + 50, 800), (x, 900)], fill=(235, 60, 60))
            d.text((x, 840), "!", font=font(70), fill=(255, 255, 255), anchor="mm")
        person(d, CX, t, "ANTYGONA", ANT, ncol=ANT, y=1150, s=0.9)

    def s_ismena(d, t, t0):
        note(d, "siostra Ismena boi się i odmawia", 500, 46, ISM)
        sh = 10 * math.sin(t * 14)
        person(d, 200 + sh, t, "ISMENA", ISM, ncol=ISM, pose=dict(la=1.8, ra=-1.8))
        person(d, 680, t, "ANTYGONA", ANT, ncol=ANT, pose=dict(ra=-1.0))

    def s_nie(d, t, t0):
        note(d, "Antygona nie", 500, 70, ANT)
        person(d, CX, t, "ANTYGONA", ANT, ncol=ANT, pose=dict(ra=-2.4, la=2.4))

    def s_ziemia(d, t, t0):
        note(d, "sama sypie ziemię na ciało brata", 500, 46)
        person(d, 640, t, "", POL, s=0.8, y=1230, pose=dict(torso=math.pi / 2))
        k = 0.5 + 0.5 * math.sin(t * 6)
        person(d, 300, t, "ANTYGONA", ANT, ncol=ANT, pose=dict(torso=0.5, ra=-0.5 - k))
        for i in range(14):
            x = 380 + (i * 37 + t * 120) % 260
            y = 940 + (i * 53 + t * 260) % 260
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(150, 120, 80))

    def s_straz(d, t, t0):
        note(d, "strażnicy ją łapią", 500, 54, STR)
        k = ease((t - t0) / 1.0)
        person(d, 300, t, "ANTYGONA", ANT, ncol=ANT, pose=dict(la=1.4, ra=-1.4))
        person(d, 820 - 340 * k, t, "STRAŻNIK", STR, ncol=STR, walk=k < 1, s=0.9)
        person(d, 940 - 340 * k, t, "", STR, walk=k < 1, s=0.9)

    def s_mur(d, t, t0):
        note(d, "Kreon każe zamurować ją w grocie", 500, 44, (255, 150, 140))
        person(d, CX, t, "ANTYGONA", ANT, ncol=ANT, y=1180, s=0.9)
        rows = int(min(8, (t - t0) * 3))
        for r in range(rows):
            for c in range(6):
                x = 160 + c * 100 + (50 if r % 2 else 0)
                d.rectangle([x, 1260 - r * 60 - 60, x + 94, 1260 - r * 60 - 6], fill=(120, 106, 100), outline=(70, 60, 56), width=3)

    def s_hajmon(d, t, t0):
        note(d, "Hajmon, jej narzeczony, błaga ojca o litość", 500, 42, HAJ)
        person(d, 640, t, "KREON", KRE, ncol=KRE, pose=dict(ra=-2.0))
        crown(d, 640, 770)
        k = ease((t - t0) / 0.5)
        person(d, 260, t, "HAJMON", HAJ, ncol=HAJ, pose=dict(torso=0.5 * k, la=1.9, ra=-1.9))
        d.text((460, 700), "„Zlituj się!”", font=font(46), fill=WHITE, anchor="mm")

    def s_nadarmo(d, t, t0):
        d.rectangle([0, 0, W, H], fill=(24, 12, 18))
        d.text((CX, 620), "NA DARMO", font=font(120), fill=(255, 100, 100), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
        person(d, 260, t, "", HAJ, s=0.7, y=1200, pose=dict(torso=0.5, la=1.9, ra=-1.9))
        person(d, 660, t, "", KRE, s=0.7, y=1200, pose=dict(torso=-0.2))

    def s_tej(d, t, t0):
        note(d, "Tejrezjasz ostrzega króla", 500, 50, TEJ)
        person(d, 260, t, "TEJREZJASZ", TEJ, ncol=TEJ, pose=dict(ra=-1.5))
        d.line([(180, 1250), (180, 800)], fill=(150, 110, 60), width=10)
        person(d, 680, t, "KREON", KRE, ncol=KRE)
        crown(d, 680, 770)
        d.text((460, 620), "!", font=font(150), fill=(255, 100, 100), anchor="mm")

    def s_pozno(d, t, t0):
        note(d, "Kreon zmienia zdanie — za późno", 500, 48, (255, 150, 140))
        person(d, CX, t, "KREON", KRE, ncol=KRE, pose=dict(la=1.8, ra=-1.8))
        crown(d, CX, 770)
        r = 80 + 40 * ((t - t0) % 1.0)
        d.ellipse([CX - r, 1000 - r, CX + r, 1000 + r], outline=(255, 205, 60), width=6)
        d.text((CX, 1000), "0:00", font=font(60), fill=(255, 205, 60), anchor="mm")

    def s_tragedia(d, t, t0):
        note(d, "tragedia: ginie Antygona, Hajmon, Eurydyka", 500, 42, (200, 200, 220))
        names = [("ANTYGONA", ANT, 200), ("HAJMON", HAJ, 460), ("EURYDYKA", EUR, 720)]
        for i, (n, c, x) in enumerate(names):
            k = ease((t - t0 - i * 1.0) / 0.5)
            person(d, x, t, n, c, ncol=c, s=0.75, y=1200, pose=dict(torso=math.pi / 2 * k))
        d.text((CX, 760), "ludziki padają…", font=font(40), fill=(150, 150, 170), anchor="mm")

    def s_sam(d, t, t0):
        note(d, "Kreon zostaje sam", 500, 64, KRE)
        person(d, CX, t, "KREON", KRE, ncol=KRE, pose=dict(la=0.6, ra=-0.6, torso=0.25))
        d.polygon([(CX + 90, 1240), (CX + 90, 1210), (CX + 110, 1228), (CX + 130, 1200), (CX + 150, 1228), (CX + 170, 1210), (CX + 170, 1240)], fill=(255, 205, 60))

    def s_mat(d, t, t0):
        d.rounded_rectangle([70, 520, 850, 1200], radius=40, fill=(34, 30, 52), outline=YEL, width=6)
        d.text((CX, 600), "NA MATURĘ:", font=font(46), fill=YEL, anchor="mm")
        d.text((CX, 760), "prawo boskie", font=font(76), fill=(150, 210, 255), anchor="mm")
        d.text((CX, 860), "KONTRA", font=font(54), fill=(255, 100, 100), anchor="mm")
        d.text((CX, 960), "prawo państwa", font=font(76), fill=(255, 190, 120), anchor="mm")

    def s_cta(d, t, t0):
        d.text((CX, 600), "ZAPISZ", font=font(110), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 720), "przed sprawdzianem", font=font(56), fill=WHITE, anchor="mm")
        d.text((CX, 900), "Obserwuj:", font=font(46), fill=(200, 200, 220), anchor="mm")
        d.text((CX, 980), "jutro cz. 2: motywy", font=font(56), fill=WHITE, anchor="mm")

    pick = scenes(ws, [("", 1, s_hook), ("Teby", 1, s_teby), ("zakazuje", 1, s_zakaz), ("Kto", 1, s_umrze), ("Siostra", 1, s_ismena),
                       ("Antygona", 2, s_nie), ("Sama", 1, s_ziemia), ("Straznicy", 1, s_straz), ("zamurowac", 1, s_mur),
                       ("Jej", 1, s_hajmon), ("darmo", 1, s_nadarmo), ("Tejrezjasz", 1, s_tej), ("zmienia", 1, s_pozno),
                       ("Antygona", 3, s_tragedia), ("Kreon", 6, s_sam), ("mature", 1, s_mat), ("Zapisz", 1, s_cta)])

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), "ANTYGONA · Sofokles", font=font(32, True), fill=(170, 166, 200), anchor="mm")
        fn, t0 = pick(t)
        fn(d, t, t0)
        caption(img, ws, t)
        return img
    return draw


# ================================================================ LALKA cz.2: 3 motywy (hak: dlaczego Lalka nazywa się Lalka?)
def lalka2(ws, dur):
    bg = grad()
    WOK, IZA, ARY, KUP = (236, 236, 244), (255, 170, 205), (200, 170, 255), (255, 200, 110)

    def num(d, t, t0, n, title):
        k = ease((t - t0) / 0.25)
        d.rounded_rectangle([70, 380, 250, 520], radius=30, fill=YEL)
        d.text((160, 450), str(n), font=font(int(120 * (0.8 + 0.2 * k))), fill=(18, 16, 28), anchor="mm")
        fs = 70
        while d.textlength(title, font=font(fs)) > 570 and fs > 30:
            fs -= 2
        d.text((280, 450), title, font=font(fs), fill=WHITE, anchor="lm", stroke_width=4, stroke_fill=(10, 10, 16))

    def doll(d, x, y, s=1.0):
        d.ellipse([x - 40 * s, y - 40 * s, x + 40 * s, y + 40 * s], fill=(255, 220, 200))
        d.polygon([(x - 50 * s, y + 30 * s), (x + 50 * s, y + 30 * s), (x + 70 * s, y + 170 * s), (x - 70 * s, y + 170 * s)], fill=(235, 120, 170))
        for sx in (-1, 1):
            d.line([(x + sx * 20 * s, y - 40 * s), (x + sx * 20 * s, y - 120 * s)], fill=(200, 200, 210), width=3)
        d.line([(x - 20 * s, y - 120 * s), (x + 20 * s, y - 120 * s)], fill=(200, 200, 210), width=6)

    def s_hook(d, t, t0):
        d.text((CX, 440), "DLACZEGO", font=font(100), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 560), "„LALKA” TAK SIĘ", font=font(88), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 660), "NAZYWA?", font=font(100), fill=(255, 100, 100), anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        doll(d, CX, 880 + 10 * math.sin(t * 5), 1.0)
        d.text((CX + 170, 900), "?", font=font(150), fill=(235, 90, 90), anchor="mm")

    def s_m1(d, t, t0):
        num(d, t, t0, 1, "MIŁOŚĆ BEZ WZAJEMNOŚCI")
        person(d, 230, t, "WOKULSKI", WOK, pose=dict(ra=-1.5))
        person(d, 650, t, "IZABELA", IZA, ncol=IZA, pose=dict(torso=0.05))
        heart(d, 340 + 6 * math.sin(t * 8), 860, 40)
        if t - t0 > 2.0:
            d.rounded_rectangle([480, 640, 840, 720], radius=24, fill=(250, 250, 252))
            d.text((660, 680), "„kupiec…”", font=font(46), fill=(40, 30, 40), anchor="mm")

    def s_m2(d, t, t0):
        num(d, t, t0, 2, "KLASY")
        d.rectangle([60, 1000, 860, 1030], fill=(70, 66, 96))
        person(d, 230, t, "WOKULSKI · kupiec", KUP, ncol=KUP, y=1050, s=0.9, pose=dict(ra=-1.4))
        person(d, 640, t, "ARYSTOKRACJA", ARY, ncol=ARY, y=830 + 10 * math.sin(t * 3), s=0.9)
        if t - t0 > 1.5:
            d.text((230, 700), "$$$", font=font(70), fill=YEL, anchor="mm")
            d.text((CX, 900), "↑ z góry", font=font(40), fill=(200, 200, 220), anchor="mm")

    def s_m3(d, t, t0):
        num(d, t, t0, 3, "IDEALIZM")
        person(d, 300, t, "WOKULSKI", WOK, pose=dict(ra=-2.4, la=0.5))
        d.text((600, 760), "ROMANTYK", font=font(60), fill=(255, 150, 190), anchor="mm")
        d.text((600, 860), "w świecie", font=font(44), fill=WHITE, anchor="mm")
        d.text((600, 940), "POZYTYWISTÓW", font=font(54), fill=(150, 210, 255), anchor="mm")
        sh = 8 * math.sin(t * 20) if t - t0 > 3.0 else 0
        d.line([(120 + sh, 1180), (180, 1250)], fill=(230, 70, 90), width=6)

    def s_tytul(d, t, t0):
        note(d, "TYTUŁ: 3 tropy", 480, 70, YEL)
        k = int((t - t0) / 1.6)
        if k >= 0:
            doll(d, 230, 720, 1.0)
            label(d, 230, 1000, "Izabela, piękna i chłodna", IZA, 30)
        if k >= 1:
            d.rounded_rectangle([420, 620, 700, 800], radius=16, fill=(110, 80, 60))
            label(d, 560, 850, "proces o lalkę", WHITE, 30)
        if k >= 2:
            for i, x in enumerate((730, 800, 860)):
                d.line([(x, 560), (x, 640)], fill=(200, 200, 210), width=3)
                person(d, x, t + i, "", (200, 200, 215), s=0.35, y=770, pose=dict(la=1.6, ra=-1.6))
            label(d, 790, 880, "ludzie grają role", WHITE, 28)

    def s_mat(d, t, t0):
        d.rounded_rectangle([70, 520, 850, 1200], radius=40, fill=(34, 30, 52), outline=YEL, width=6)
        d.text((CX, 600), "NA MATURĘ — 3 SŁOWA:", font=font(46), fill=YEL, anchor="mm")
        for i, wd in enumerate(["miłość", "klasy", "idealizm"]):
            if t - t0 > 0.4 * i:
                d.text((CX, 760 + i * 130), wd.upper(), font=font(96), fill=WHITE, anchor="mm")

    def s_cta(d, t, t0):
        d.text((CX, 600), "ZAPISZ", font=font(110), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 720), "przed sprawdzianem", font=font(56), fill=WHITE, anchor="mm")
        d.text((CX, 900), "Obserwuj:", font=font(46), fill=(200, 200, 220), anchor="mm")
        d.text((CX, 980), "jutro zakończenie wyjaśnione", font=font(48), fill=WHITE, anchor="mm")

    pick = scenes(ws, [("", 1, s_hook), ("pierwszy", 1, s_m1), ("drugi", 1, s_m2), ("trzeci", 1, s_m3),
                       ("tytul", 1, s_tytul), ("mature", 1, s_mat), ("Zapisz", 1, s_cta)])

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), "LALKA cz. 2 · motywy", font=font(32, True), fill=(170, 166, 200), anchor="mm")
        fn, t0 = pick(t)
        fn(d, t, t0)
        caption(img, ws, t)
        return img
    return draw


# ================================================================ ANTYGONA cz.2: 3 motywy (hak: kto naprawdę przegrywa?)
def antygona2(ws, dur):
    bg = grad()
    ANT, KRE, HAJ, TEJ, POL = (255, 190, 215), (255, 120, 110), (140, 210, 255), (200, 200, 150), (180, 180, 190)

    def num(d, t, t0, n, title):
        k = ease((t - t0) / 0.25)
        d.rounded_rectangle([70, 380, 250, 520], radius=30, fill=YEL)
        d.text((160, 450), str(n), font=font(int(120 * (0.8 + 0.2 * k))), fill=(18, 16, 28), anchor="mm")
        fs = 70
        while d.textlength(title, font=font(fs)) > 570 and fs > 30:
            fs -= 2
        d.text((280, 450), title, font=font(fs), fill=WHITE, anchor="lm", stroke_width=4, stroke_fill=(10, 10, 16))

    def crown(d, x, y):
        d.polygon([(x - 40, y), (x - 40, y - 40), (x - 20, y - 15), (x, y - 50), (x + 20, y - 15), (x + 40, y - 40), (x + 40, y)], fill=(255, 205, 60))

    def s_hook(d, t, t0):
        d.text((CX, 440), "KTO W ANTYGONIE", font=font(78), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 560), "NAPRAWDĘ", font=font(96), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 670), "PRZEGRYWA?", font=font(100), fill=(255, 100, 100), anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        person(d, 280, t, "ANTYGONA", ANT, ncol=ANT, y=1100, s=0.9)
        person(d, 640, t, "KREON", KRE, ncol=KRE, y=1100, s=0.9)
        crown(d, 640, 840)
        d.text((460, 900 + 8 * math.sin(t * 6)), "?", font=font(150), fill=(235, 90, 90), anchor="mm")

    def s_m1(d, t, t0):
        num(d, t, t0, 1, "PRAWO BOSKIE vs PAŃSTWA")
        person(d, 220, t, "ANTYGONA", ANT, ncol=ANT, s=0.9, y=1120, pose=dict(ra=-2.2))
        d.text((220, 740), "bogowie", font=font(54), fill=(150, 210, 255), anchor="mm")
        person(d, 680, t, "KREON", KRE, ncol=KRE, s=0.9, y=1120, pose=dict(la=1.8))
        crown(d, 680, 840)
        d.text((680, 740), "zakaz", font=font(54), fill=(255, 150, 120), anchor="mm")
        d.line([(460, 760), (460, 1200)], fill=(120, 116, 150), width=6)
        person(d, 460, t, "", POL, s=0.5, y=1230, pose=dict(torso=math.pi / 2))

    def s_m2(d, t, t0):
        num(d, t, t0, 2, "DUMA (HYBRIS)")
        person(d, 460, t, "KREON", KRE, ncol=KRE, pose=dict(ra=-2.5, la=2.5))
        crown(d, 460, 770)
        k = int((t - t0) / 1.3)
        for i, (n, c, x) in enumerate([("SYN", HAJ, 130), ("WRÓŻBITA", TEJ, 790)]):
            if i <= k:
                person(d, x, t, n, c, ncol=c, s=0.6, y=1200, pose=dict(ra=-1.3) if x < 460 else dict(la=1.3))
                d.text((x + (150 if x < 460 else -150), 1000), "NIE!", font=font(60), fill=(255, 100, 100), anchor="mm")

    def s_m3(d, t, t0):
        num(d, t, t0, 3, "RODZINA I LOJALNOŚĆ")
        person(d, 300, t, "ANTYGONA", ANT, ncol=ANT, y=1050, pose=dict(torso=0.4))
        person(d, 640, t, "POLINIK", POL, ncol=POL, y=1230, pose=dict(torso=math.pi / 2))
        heart(d, 470 + 6 * math.sin(t * 8), 800, 40)

    def s_koniec(d, t, t0):
        note(d, "Kreon traci syna i żonę", 500, 52, (255, 150, 140))
        person(d, CX, t, "KREON", KRE, ncol=KRE, pose=dict(la=0.6, ra=-0.6, torso=0.25))
        d.polygon([(CX + 90, 1240), (CX + 90, 1210), (CX + 110, 1228), (CX + 130, 1200), (CX + 150, 1228), (CX + 170, 1210), (CX + 170, 1240)], fill=(255, 205, 60))

    def s_pamiec(d, t, t0):
        note(d, "Antygona zostaje w pamięci jako ta, która nie ustąpiła", 500, 44, ANT)
        person(d, CX, t, "ANTYGONA", ANT, ncol=ANT, pose=dict(ra=-2.6, la=2.6))
        for i in range(12):
            a = i * math.pi / 6 + t
            d.line([(CX + 200 * math.cos(a), 800 + 200 * math.sin(a)), (CX + 250 * math.cos(a), 800 + 250 * math.sin(a))], fill=(255, 214, 120), width=6)

    def s_mat(d, t, t0):
        d.rounded_rectangle([70, 520, 850, 1200], radius=40, fill=(34, 30, 52), outline=YEL, width=6)
        d.text((CX, 600), "NA MATURĘ — 3 HASŁA:", font=font(46), fill=YEL, anchor="mm")
        for i, wd in enumerate(["prawo boskie", "hybris", "rodzina"]):
            if t - t0 > 0.4 * i:
                d.text((CX, 760 + i * 130), wd.upper(), font=font(80), fill=WHITE, anchor="mm")

    def s_cta(d, t, t0):
        d.text((CX, 600), "ZAPISZ", font=font(110), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 720), "przed sprawdzianem", font=font(56), fill=WHITE, anchor="mm")
        d.text((CX, 900), "Obserwuj:", font=font(46), fill=(200, 200, 220), anchor="mm")
        d.text((CX, 980), "jutro zakończenie wyjaśnione", font=font(48), fill=WHITE, anchor="mm")

    pick = scenes(ws, [("", 1, s_hook), ("pierwszy", 1, s_m1), ("drugi", 1, s_m2), ("trzeci", 1, s_m3),
                       ("Koncu", 1, s_koniec), ("pamieci", 1, s_pamiec), ("mature", 1, s_mat), ("Zapisz", 1, s_cta)])

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), "ANTYGONA cz. 2 · motywy", font=font(32, True), fill=(170, 166, 200), anchor="mm")
        fn, t0 = pick(t)
        fn(d, t, t0)
        caption(img, ws, t)
        return img
    return draw


def cta_end(d, t, t0):
    d.text((CX, 600), "ZAPISZ", font=font(110), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
    d.text((CX, 720), "przed sprawdzianem", font=font(56), fill=WHITE, anchor="mm")
    d.text((CX, 900), "Obserwuj:", font=font(46), fill=(200, 200, 220), anchor="mm")
    d.text((CX, 980), "jutro nowa lektura", font=font(56), fill=WHITE, anchor="mm")


def big_hook(d, t, lines, cols):
    k = ease(t / 0.2)
    for i, (l, c) in enumerate(zip(lines, cols)):
        d.text((CX, 440 + i * 115), l, font=font(int((92 if i != len(lines) - 1 else 100) * (0.85 + 0.15 * k))), fill=c, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))


def matura_card(d, t, t0, head, words_, size=84):
    d.rounded_rectangle([70, 520, 850, 1200], radius=40, fill=(34, 30, 52), outline=YEL, width=6)
    d.text((CX, 600), head, font=font(46), fill=YEL, anchor="mm")
    for i, wd in enumerate(words_):
        if t - t0 > 0.45 * i:
            d.text((CX, 780 + i * 140), wd.upper(), font=font(size), fill=WHITE, anchor="mm")


# ================================================================ LALKA: zakończenie wyjaśnione (hak: czy Wokulski zginął?)
def lalkakoniec(ws, dur):
    bg = grad()
    WOK, IZA, RZE, SZL = (236, 236, 244), (255, 170, 205), (200, 220, 160), (255, 200, 110)

    def s_hook(d, t, t0):
        big_hook(d, t, ["CZY WOKULSKI", "ZGINĄŁ", "W LALCE?"], [YEL, (255, 100, 100), WHITE])
        person(d, CX, t, "WOKULSKI", WOK, y=1120, s=0.9)
        d.text((CX + 160, 900 + 8 * math.sin(t * 6)), "?", font=font(160), fill=(235, 90, 90), anchor="mm")

    def s_znika(d, t, t0):
        note(d, "po próbie samobójczej Wokulski znika", 500, 46)
        k = ease((t - t0) / 3.0)
        x = 460 + 560 * k
        person(d, x, t, "WOKULSKI", WOK, walk=True, y=1130)
        d.rectangle([0, 0, int(300 * (1 - k)), 0], fill=bg.getpixel((1, 1)))

    def s_zaslaw(d, t, t0):
        note(d, "Zasław: ruiny zamku wylatują w powietrze", 500, 44)
        for (x0, h) in [(150, 300), (300, 220), (520, 340), (690, 180)]:
            d.rectangle([x0, FLOOR_Y - h, x0 + 110, FLOOR_Y], fill=(90, 86, 104))
        k = (t - t0) * 2.0
        for j, c in enumerate([(255, 220, 90), (255, 150, 60), (235, 70, 60)]):
            rr = min(200, 40 + 90 * k * (1 - j * 0.25))
            d.ellipse([CX - rr, 940 - rr, CX + rr, 940 + rr], fill=c)

    def s_pyt(d, t, t0):
        note(d, "zginął, czy zniknął?", 500, 64, YEL)
        d.text((CX, 840 + 10 * math.sin(t * 5)), "?", font=font(420), fill=(255, 214, 70), anchor="mm", stroke_width=6, stroke_fill=(10, 10, 16))
        d.text((CX, 1120), "ZAKOŃCZENIE OTWARTE", font=font(54), fill=WHITE, anchor="mm")

    def s_rzecki(d, t, t0):
        note(d, "Rzecki umiera, sklep przejmuje Szlangbaum", 500, 44)
        k = ease((t - t0) / 0.8)
        person(d, 230, t, "RZECKI", RZE, ncol=RZE, y=1200, s=0.9, pose=dict(torso=math.pi / 2 * k))
        d.rectangle([520, 760, 860, FLOOR_Y], fill=(70, 64, 96))
        d.rectangle([540, 780, 840, 850], fill=(30, 28, 44))
        d.text((690, 815), "SZLANGBAUM", font=font(38), fill=YEL, anchor="mm")
        if t - t0 > 1.4:
            person(d, 700 - 60 * ease((t - t0 - 1.4) / 0.8), t, "", SZL, s=0.6, y=1200, walk=True)

    def s_izabela(d, t, t0):
        note(d, "Izabela idzie do klasztoru", 500, 46, IZA)
        d.rectangle([160, 700, 760, FLOOR_Y], fill=(80, 72, 100))
        d.polygon([(160, 700), (460, 560), (760, 700)], fill=(100, 90, 130))
        d.rectangle([410, 900, 510, FLOOR_Y], fill=(30, 26, 44))
        k = ease((t - t0) / 1.5)
        person(d, 150 + 300 * k, t, "IZABELA", IZA, ncol=IZA, walk=k < 1, y=1200, s=0.8)

    def s_mat(d, t, t0):
        matura_card(d, t, t0, "NA MATURĘ:", ["otwarte", "zakończenie"], 88)
        d.text((CX, 1100), "Prus nie rozstrzyga losu Wokulskiego", font=font(34), fill=(200, 200, 220), anchor="mm")

    pick = scenes(ws, [("", 1, s_hook), ("znika", 1, s_znika), ("Zaslawiu", 1, s_zaslaw), ("Zginal", 2, s_pyt),
                       ("Rzecki", 1, s_rzecki), ("Izabela", 1, s_izabela), ("mature", 1, s_mat), ("Zapisz", 1, cta_end)])

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), "LALKA cz. 3 · zakończenie", font=font(32, True), fill=(170, 166, 200), anchor="mm")
        fn, t0 = pick(t)
        fn(d, t, t0)
        caption(img, ws, t)
        return img
    return draw


# ================================================================ ANTYGONA: zakończenie wyjaśnione (hak: czy Kreon mógł ją uratować?)
def antygonakoniec(ws, dur):
    bg = grad()
    ANT, KRE, HAJ, TEJ, EUR = (255, 190, 215), (255, 120, 110), (140, 210, 255), (200, 200, 150), (255, 210, 150)

    def crown(d, x, y):
        d.polygon([(x - 40, y), (x - 40, y - 40), (x - 20, y - 15), (x, y - 50), (x + 20, y - 15), (x + 40, y - 40), (x + 40, y)], fill=(255, 205, 60))

    def s_hook(d, t, t0):
        big_hook(d, t, ["CZY KREON", "MÓGŁ JĄ", "URATOWAĆ?"], [YEL, WHITE, (255, 100, 100)])
        person(d, 280, t, "ANTYGONA", ANT, ncol=ANT, y=1150, s=0.85)
        person(d, 640, t, "KREON", KRE, ncol=KRE, y=1150, s=0.85)
        crown(d, 640, 900)

    def s_tej(d, t, t0):
        note(d, "ostrzeżenie Tejrezjasza: Kreon zmienia decyzję", 500, 44, TEJ)
        person(d, 230, t, "TEJREZJASZ", TEJ, ncol=TEJ, pose=dict(ra=-1.5))
        person(d, 680, t, "KREON", KRE, ncol=KRE, pose=dict(la=1.8, ra=-1.8))
        crown(d, 680, 770)

    def s_bieg(d, t, t0):
        note(d, "biegnie do groty… za późno", 500, 52, (255, 150, 140))
        k = ease((t - t0) / 3.0)
        person(d, 120 + 560 * k, t, "KREON", KRE, ncol=KRE, walk=True, y=1180, s=0.9)
        d.polygon([(660, FLOOR_Y), (860, FLOOR_Y), (860, 900), (760, 840), (660, 900)], fill=(70, 62, 60))
        d.text((460, 760), "0:00", font=font(80), fill=(255, 205, 60), anchor="mm")

    def s_hajmon(d, t, t0):
        note(d, "Hajmon rzuca się na ojca, a potem ginie", 500, 44, HAJ)
        person(d, 220, t, "HAJMON", HAJ, ncol=HAJ, pose=dict(ra=-1.6))
        person(d, 660, t, "KREON", KRE, ncol=KRE, pose=dict(la=1.2))
        k = ease((t - t0 - 2.0) / 0.6)
        if k > 0:
            d.rectangle([0, 0, 0, 0], fill=(0, 0, 0))

    def s_eur(d, t, t0):
        note(d, "Eurydyka, żona Kreona, też nie żyje", 500, 46, EUR)
        names = [("ANTYGONA", ANT, 200), ("HAJMON", HAJ, 470), ("EURYDYKA", EUR, 740)]
        for i, (n, c, x) in enumerate(names):
            k = ease((t - t0 - 0.6 * i) / 0.5)
            person(d, x, t, n, c, ncol=c, s=0.7, y=1200, pose=dict(torso=math.pi / 2 * k))

    def s_sam(d, t, t0):
        note(d, "Kreon zostaje sam: „to moja wina”", 500, 50, KRE)
        person(d, CX, t, "KREON", KRE, ncol=KRE, pose=dict(la=0.6, ra=-0.6, torso=0.25))
        d.polygon([(CX + 90, 1240), (CX + 90, 1210), (CX + 110, 1228), (CX + 130, 1200), (CX + 150, 1228), (CX + 170, 1210), (CX + 170, 1240)], fill=(255, 205, 60))

    def s_chor(d, t, t0):
        note(d, "morał chóru: pycha prowadzi do upadku", 500, 46, (200, 200, 230))
        for i in range(5):
            person(d, 130 + i * 175, t, "", (200, 200, 215), s=0.55, y=1200, pose=dict(la=1.0, ra=-1.0))
        label(d, CX, 1000, "CHÓR", WHITE, 40)

    def s_mat(d, t, t0):
        matura_card(d, t, t0, "NA MATURĘ:", ["wina tragiczna", "Kreona"], 70)
        d.text((CX, 1100), "duma, która niszczy", font=font(40), fill=(200, 200, 220), anchor="mm")

    pick = scenes(ws, [("", 1, s_hook), ("Tejrezjasza", 1, s_tej), ("biegnie", 1, s_bieg), ("Hajmon", 1, s_hajmon),
                       ("Eurydyka", 1, s_eur), ("sam", 1, s_sam), ("Chor", 1, s_chor), ("mature", 1, s_mat), ("Zapisz", 1, cta_end)])

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), "ANTYGONA cz. 3 · zakończenie", font=font(32, True), fill=(170, 166, 200), anchor="mm")
        fn, t0 = pick(t)
        fn(d, t, t0)
        caption(img, ws, t)
        return img
    return draw


# ================================================================ PAN TADEUSZ: zakończenie wyjaśnione (hak: kto musi zginąć?)
def pantadeuszkoniec(ws, dur):
    bg = grad()
    ROB, TAD, ZOS, ROS, SZL = (150, 120, 90), (255, 190, 120), (255, 170, 205), (255, 110, 110), (255, 200, 120)

    def s_hook(d, t, t0):
        big_hook(d, t, ["KTO MUSI", "ZGINĄĆ, ŻEBY", "BYŁA ZGODA?"], [YEL, WHITE, (255, 100, 100)])
        person(d, 300, t, "TADEUSZ", TAD, ncol=TAD, y=1150, s=0.85)
        person(d, 620, t, "ROBAK", ROB, ncol=YEL, y=1150, s=0.85)
        d.text((460, 900 + 8 * math.sin(t * 6)), "?", font=font(150), fill=(235, 90, 90), anchor="mm")

    def s_bitwa(d, t, t0):
        note(d, "Rosjanie atakują Soplicowo, szlachta broni dworu razem", 500, 42, (255, 150, 140))
        d.rectangle([60, 900, 280, FLOOR_Y], fill=(210, 200, 170))
        d.polygon([(40, 910), (170, 780), (300, 910)], fill=(150, 110, 60))
        for k in range(4):
            x = 860 - ((t - t0) * 90) % 500 - k * 70
            person(d, x, t, "" if k else "ROSJANIE", ROS, ncol=ROS, s=0.6, y=1180, walk=True)
        for k in range(3):
            person(d, 360 + k * 80, t, "" if k else "SZLACHTA", TAD, ncol=TAD, s=0.6, y=1180, pose=dict(ra=-1.5))
        for i in range(8):
            x = 700 - (t * 400 + i * 100) % 500
            d.ellipse([x - 6, 820 + 12 * (i % 3) - 6, x + 6, 820 + 12 * (i % 3) + 6], fill=(255, 214, 70))

    def s_ranny(d, t, t0):
        note(d, "Robak zostaje ciężko ranny", 500, 54, ROB)
        k = ease((t - t0) / 0.8)
        person(d, CX, t, "ROBAK", ROB, ncol=YEL, pose=dict(torso=0.9 * k, la=1.2, ra=-1.2))
        d.text((CX + 160, 760), "!", font=font(120), fill=(235, 90, 90), anchor="mm")

    def s_umiera(d, t, t0):
        note(d, "umiera jako Jacek Soplica, który odkupił winę", 500, 42, (200, 200, 230))
        k = ease((t - t0) / 1.0)
        person(d, CX, t, "JACEK SOPLICA", TAD, ncol=YEL, y=1200, pose=dict(torso=math.pi / 2 * k))
        d.rectangle([700, 760, 720, 960], fill=(220, 220, 230))
        d.rectangle([660, 810, 760, 830], fill=(220, 220, 230))

    def s_zgoda(d, t, t0):
        note(d, "zgoda: Tadeusz uwalnia chłopów", 500, 48, (150, 230, 160))
        person(d, 260, t, "TADEUSZ", TAD, ncol=TAD, pose=dict(ra=-1.4))
        for k in range(3):
            person(d, 520 + k * 120, t, "CHŁOPI" if k == 0 else "", (180, 200, 160), s=0.6, y=1180, pose=dict(la=1.5, ra=-1.5))
        d.line([(480, 1100), (580, 1100)], fill=(200, 200, 210), width=6)
        if t - t0 > 1.0:
            d.text((600, 740), "WOLNI", font=font(80), fill=(150, 230, 160), anchor="mm", stroke_width=4, stroke_fill=(10, 10, 16))

    def s_para(d, t, t0):
        note(d, "Tadeusz i Zosia zostają parą", 500, 52, ZOS)
        person(d, 300, t, "TADEUSZ", TAD, ncol=TAD)
        person(d, 620, t, "ZOSIA", ZOS, ncol=ZOS)
        heart(d, 460 + 6 * math.sin(t * 8), 800, 44)

    def s_napoleon(d, t, t0):
        note(d, "armia Napoleona wchodzi na Litwę: wraca nadzieja", 500, 42, YEL)
        for k in range(6):
            x = 60 + ((t - t0) * 160 + k * 150) % 800
            person(d, x, t, "" if k else "NAPOLEON", (130, 160, 255), ncol=(130, 160, 255), s=0.55, y=1180, walk=True)
        d.polygon([(380, 700), (540, 700), (460, 610)], fill=(30, 30, 40))

    def s_polonez(d, t, t0):
        note(d, "uczta i polonez", 500, 60, YEL)
        for k in range(6):
            x = 130 + k * 130
            person(d, x, t + k * 0.4, "", TAD if k % 2 == 0 else ZOS, s=0.55, y=1180 + 20 * math.sin(t * 4 + k), pose=dict(la=1.0, ra=-1.4))

    def s_mat(d, t, t0):
        matura_card(d, t, t0, "NA MATURĘ — KONIEC TO:", ["wspólnota", "nadzieja"], 90)

    pick = scenes(ws, [("", 1, s_hook), ("Rosjanie", 1, s_bitwa), ("ranny", 1, s_ranny), ("Umiera", 1, s_umiera),
                       ("przychodzi", 1, s_zgoda), ("zostaja", 1, s_para), ("Napoleona", 1, s_napoleon), ("Calosc", 1, s_polonez),
                       ("mature", 1, s_mat), ("Zapisz", 1, cta_end)])

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), "PAN TADEUSZ cz. 3 · zakończenie", font=font(32, True), fill=(170, 166, 200), anchor="mm")
        fn, t0 = pick(t)
        fn(d, t, t0)
        caption(img, ws, t)
        return img
    return draw


# ================================================================ wspólne rekwizyty (seria 5-6.12)
def chochol_m(d, x, t, s=1.0):
    sway = 10 * math.sin(t * 2.5)
    d.polygon([(x - 90 * s, FLOOR_Y), (x + 90 * s, FLOOR_Y), (x + sway, FLOOR_Y - 320 * s)], fill=(196, 160, 80))
    for i in range(6):
        yy = FLOOR_Y - 40 * s - i * 45 * s
        d.line([(x - 70 * s + i * 10 * s, yy), (x + 70 * s - i * 10 * s, yy - 10)], fill=(150, 116, 50), width=5)
    label(d, x, FLOOR_Y - 360 * s, "CHOCHOŁ", (230, 200, 120), 30)


def horn_m(d, x, y, s=1.0):
    d.polygon([(x - 50 * s, y - 10 * s), (x + 40 * s, y - 34 * s), (x + 50 * s, y + 20 * s), (x - 50 * s, y + 10 * s)], fill=(255, 205, 60))
    d.ellipse([x + 30 * s, y - 40 * s, x + 66 * s, y + 26 * s], fill=(240, 170, 40))


def bars(d, x0, x1, y0=620, y1=FLOOR_Y):
    d.rectangle([x0, y0, x1, y1], outline=(120, 120, 140), width=8)
    for x in range(x0 + 40, x1, 50):
        d.line([(x, y0), (x, y1)], fill=(120, 120, 140), width=8)


def num_title(d, t, t0, n, txt, col=WHITE):
    k = ease((t - t0) / 0.3)
    d.rounded_rectangle([70, 470, 210, 610], radius=20, fill=YEL)
    d.text((140, 540), str(n), font=font(100), fill=(14, 12, 22), anchor="mm")
    f = 80
    while d.textlength(txt, font=font(f)) > 600 and f > 40:
        f -= 4
    d.text((240 + 30 * (1 - k), 540), txt, font=font(f), fill=col, anchor="lm", stroke_width=4, stroke_fill=(10, 10, 16))


def wrap_draw(name, label_txt, keys, bg):
    pick = scenes(None, keys) if False else None


def make_draw(ws, label_txt, keys):
    bg = grad()
    pick = scenes(ws, keys)

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((CX, 330), label_txt, font=font(32, True), fill=(170, 166, 200), anchor="mm")
        fn, t0 = pick(t)
        fn(d, t, t0)
        caption(img, ws, t)
        return img
    return draw


# ================================================================ ZBRODNIA I KARA cz. 2: motywy
def zbrodnia2(ws, dur):
    RAS, SON, POR = (236, 236, 244), (255, 200, 120), (140, 200, 255)

    def s_hook(d, t, t0):
        big_hook(d, t, ["DLACZEGO", "SIĘ PRZYZNAŁ,", "SKORO NIE BYŁO", "DOWODÓW?"], [YEL, WHITE, WHITE, (255, 100, 100)])
        person(d, CX, t, "RASKOLNIKOW", RAS, y=1150, s=0.8)

    def s_srodek(d, t, t0):
        note(d, "zbrodnia niszczy go od środka", 500, 50, (255, 150, 140))
        k = (t - t0)
        person(d, CX + 6 * math.sin(t * 30) * min(1, k), t, "RASKOLNIKOW", RAS, pose=dict(la=2.6, ra=-2.6, torso=0.15))
        for i in range(5):
            a = t * 2 + i * 1.25
            d.text((CX + 230 * math.cos(a), 820 + 120 * math.sin(a)), "?", font=font(70), fill=(235, 90, 90), anchor="mm")

    def s_teoria(d, t, t0):
        num_title(d, t, t0, 1, "NADCZŁOWIEK")
        person(d, 250, t, "RASKOLNIKOW", RAS)
        d.ellipse([430, 700, 840, 900], fill=(250, 250, 252))
        d.ellipse([400, 920, 430, 950], fill=(250, 250, 252))
        d.text((635, 770), "NAPOLEON", font=font(44), fill=(30, 30, 40), anchor="mm")
        d.text((635, 835), "może łamać prawo?", font=font(34, True), fill=(30, 30, 40), anchor="mm")

    def s_wina(d, t, t0):
        num_title(d, t, t0, 2, "WINA I KARA")
        note(d, "kara = gorączka, lęk, samotność", 680, 44, (255, 150, 140))
        person(d, CX, t, "RASKOLNIKOW", RAS, y=1180, pose=dict(torso=math.pi / 2 * 0.9, la=0.3, ra=-0.3))
        for i in range(3):
            yy = 900 - ((t * 60 + i * 40) % 120)
            d.text((CX + 120 + i * 40, yy), "z", font=font(50), fill=(200, 200, 220), anchor="mm")

    def s_sonia(d, t, t0):
        num_title(d, t, t0, 3, "ODKUPIENIE")
        person(d, 280, t, "SONIA", SON, ncol=SON, pose=dict(la=1.2, ra=-0.4))
        d.rectangle([360, 860, 440, 940], fill=(140, 40, 40))
        d.line([(400, 870), (400, 930)], fill=YEL, width=6)
        d.line([(380, 890), (420, 890)], fill=YEL, width=6)
        person(d, 660, t, "RASKOLNIKOW", RAS)
        d.text((460, 690), "o wskrzeszeniu Łazarza", font=font(40, True), fill=YEL, anchor="mm")

    def s_mat(d, t, t0):
        matura_card(d, t, t0, "NA MATURĘ: 3 SŁOWA", ["nadczłowiek", "sumienie", "odkupienie"], 70)

    return make_draw(ws, "ZBRODNIA I KARA cz. 2 · motywy", [("", 1, s_hook), ("Bo", 1, s_srodek), ("pierwszy", 1, s_teoria),
                     ("drugi", 1, s_wina), ("trzeci", 1, s_sonia), ("mature", 1, s_mat), ("Zapisz", 1, cta_end)])


# ================================================================ ZBRODNIA I KARA cz. 3: zakończenie
def zbrodnia3(ws, dur):
    RAS, SON, POL = (236, 236, 244), (255, 200, 120), (140, 200, 255)

    def s_hook(d, t, t0):
        big_hook(d, t, ["CZY RASKOLNIKOW", "ZOSTAŁ", "UKARANY?"], [YEL, WHITE, (255, 100, 100)])
        person(d, CX, t, "RASKOLNIKOW", RAS, y=1150, s=0.85)

    def s_post(d, t, t0):
        note(d, "przyznaje się na posterunku", 500, 50)
        d.rectangle([520, 760, 860, FLOOR_Y], fill=(60, 66, 96))
        d.text((690, 800), "POSTERUNEK", font=font(36, True), fill=YEL, anchor="mm")
        k = ease((t - t0) / 1.5)
        person(d, 150 + 280 * k, t, "RASKOLNIKOW", RAS, walk=k < 1)
        person(d, 700, t, "POLICJA", POL, ncol=POL, s=0.8, y=1150)

    def s_sad(d, t, t0):
        k = ease((t - t0) / 0.3)
        d.text((CX, 620), "8 LAT", font=font(int(160 * (0.7 + 0.3 * k))), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=(10, 10, 16))
        d.text((CX, 760), "katorgi na Syberii", font=font(56), fill=WHITE, anchor="mm")
        bars(d, 260, 660, 860)
        person(d, CX, t, "", RAS, s=0.7, y=1150)

    def s_sonia(d, t, t0):
        note(d, "Sonia jedzie za nim na Syberię", 500, 48, SON)
        for i in range(12):
            x = (i * 83 + t * 30) % 920
            d.text((x, 640 + (i * 37) % 300), "*", font=font(40), fill=(220, 230, 255), anchor="mm")
        k = ease((t - t0) / 2.5)
        person(d, 120 + 300 * k, t, "SONIA", SON, ncol=SON, walk=k < 1)
        person(d, 700, t, "RASKOLNIKOW", RAS)

    def s_chlod(d, t, t0):
        note(d, "na początku jest wobec niej chłodny", 500, 46, (170, 200, 255))
        person(d, 200, t, "SONIA", SON, ncol=SON)
        person(d, 720, t, "RASKOLNIKOW", RAS, pose=dict(torso=-0.15))
        d.line([(360, 900), (560, 900)], fill=(140, 180, 255), width=6)
        d.text((460, 860), "dystans", font=font(36, True), fill=(140, 180, 255), anchor="mm")

    def s_rzeka(d, t, t0):
        note(d, "nad rzeką: płacze, obejmuje jej kolana", 500, 44, YEL)
        d.rectangle([0, FLOOR_Y - 30, 920, FLOOR_Y + 40], fill=(50, 90, 160))
        person(d, 560, t, "SONIA", SON, ncol=SON)
        person(d, 400, t, "RASKOLNIKOW", RAS, y=1150, pose=dict(torso=0.7, la=1.3, ra=1.0, ll=1.3, rl=1.2))
        heart(d, 480, 720 + 8 * math.sin(t * 6), 40)

    def s_ewang(d, t, t0):
        note(d, "odrodzenie: Ewangelia od Soni", 500, 50, (150, 230, 160))
        d.rectangle([330, 760, 590, 960], fill=(120, 40, 40), outline=YEL, width=6)
        d.line([(460, 790), (460, 930)], fill=YEL, width=14)
        d.line([(410, 830), (510, 830)], fill=YEL, width=14)
        for i in range(8):
            a = i * math.pi / 4 + t
            d.line([(460 + 170 * math.cos(a), 860 + 170 * math.sin(a)), (460 + 220 * math.cos(a), 860 + 220 * math.sin(a))], fill=YEL, width=6)

    def s_mat(d, t, t0):
        matura_card(d, t, t0, "NA MATURĘ — ZAKOŃCZENIE:", ["nadzieja", "na przemianę"], 76)
        d.text((CX, 1110), "dzięki miłości Soni", font=font(40), fill=(200, 200, 220), anchor="mm")

    return make_draw(ws, "ZBRODNIA I KARA cz. 3 · zakończenie", [("", 1, s_hook), ("przyznaje", 1, s_post), ("Sad", 1, s_sad),
                     ("Sonia", 1, s_sonia), ("poczatku", 1, s_chlod), ("pewnego", 1, s_rzeka), ("odrodzenie", 1, s_ewang),
                     ("mature", 1, s_mat), ("Zapisz", 1, cta_end)])


# ================================================================ WESELE cz. 2: motywy
def wesele2(ws, dur):
    PM, PN, CZE, DZ, WER, GOS = (236, 236, 244), (255, 170, 205), (255, 190, 120), (140, 200, 255), (230, 230, 230), (200, 220, 160)

    def s_hook(d, t, t0):
        big_hook(d, t, ["DLACZEGO", "NIKT NIE RUSZYŁ", "DO POWSTANIA?"], [YEL, WHITE, (255, 100, 100)])
        chochol_m(d, CX, t, 0.8)

    def s_konf(d, t, t0):
        num_title(d, t, t0, 1, "PAN I CHŁOP")
        person(d, 260, t, "PAN MŁODY", PM)
        person(d, 660, t, "PANNA MŁODA", PN, ncol=PN)
        heart(d, 460, 820, 34)
        d.text((460, 960), "≠", font=font(90), fill=(235, 90, 90), anchor="mm")

    def s_czep(d, t, t0):
        note(d, "„Cóż tam, panie, w polityce?”", 690, 48, CZE)
        person(d, 260, t, "CZEPIEC", CZE, ncol=CZE, pose=dict(la=1.3))
        person(d, 660, t, "DZIENNIKARZ", DZ, ncol=DZ, pose=dict(torso=-0.2, ra=-0.8))
        d.text((660, 760), "...", font=font(70), fill=(200, 200, 220), anchor="mm")

    def s_zjawy(d, t, t0):
        num_title(d, t, t0, 2, "ZJAWY")
        note(d, "każdy widzi swoją słabość", 680, 46, (200, 210, 240))
        person(d, 260, t, "", GOS)
        a = 120 + 60 * math.sin(t * 2)
        gh = Image.new("RGBA", (300, 500), (0, 0, 0, 0))
        gd = ImageDraw.Draw(gh)
        gd.ellipse([90, 20, 210, 140], fill=(200, 210, 255, int(a)))
        gd.polygon([(60, 140), (240, 140), (270, 480), (30, 480)], fill=(200, 210, 255, int(a)))
        d._image.paste(gh, (520, 780 + int(10 * math.sin(t * 3))), gh)

    def s_wer(d, t, t0):
        note(d, "Wernyhora daje złoty róg", 500, 50, YEL)
        person(d, 260, t, "WERNYHORA", WER, ncol=WER, pose=dict(la=1.3))
        person(d, 660, t, "GOSPODARZ", GOS, ncol=GOS)
        horn_m(d, 460, 900 + 10 * math.sin(t * 4), 1.2)

    def s_choch(d, t, t0):
        num_title(d, t, t0, 3, "CHOCHOLI TANIEC")
        chochol_m(d, 140, t, 0.6)
        for k in range(4):
            a = t * 1.5 + k * math.pi / 2
            person(d, 560 + 170 * math.cos(a), t, "", [PM, PN, CZE, GOS][k], s=0.6, y=1180 + 30 * math.sin(a))

    def s_mat(d, t, t0):
        matura_card(d, t, t0, "NA MATURĘ:", ["chocholi taniec", "= niemoc narodu"], 64)

    return make_draw(ws, "WESELE cz. 2 · motywy", [("", 1, s_hook), ("pierwszy", 1, s_konf), ("Czepiec", 1, s_czep),
                     ("drugi", 1, s_zjawy), ("Wernyhora", 1, s_wer), ("trzeci", 1, s_choch), ("mature", 1, s_mat), ("Zapisz", 1, cta_end)])


# ================================================================ WESELE cz. 3: zakończenie
def wesele3(ws, dur):
    GOS, JAS, WER, CH = (200, 220, 160), (255, 190, 120), (230, 230, 230), (180, 200, 160)

    def s_hook(d, t, t0):
        big_hook(d, t, ["KTO ZGUBIŁ", "ZŁOTY RÓG", "W WESELU?"], [WHITE, YEL, WHITE])
        horn_m(d, CX, 950 + 10 * math.sin(t * 4), 1.6)

    def s_wer(d, t, t0):
        note(d, "Wernyhora: o świcie zwołaj ludzi", 500, 46, YEL)
        person(d, 260, t, "WERNYHORA", WER, ncol=WER, pose=dict(la=1.3))
        person(d, 660, t, "GOSPODARZ", GOS, ncol=GOS)
        horn_m(d, 460, 900, 1.2)

    def s_jas(d, t, t0):
        note(d, "Gospodarz przekazuje zadanie Jaśkowi", 500, 44, GOS)
        person(d, 260, t, "GOSPODARZ", GOS, ncol=GOS, pose=dict(la=1.3))
        person(d, 660, t, "JASIEK", JAS, ncol=JAS)
        k = ease((t - t0) / 1.5)
        horn_m(d, 380 + 200 * k, 900, 1.0)

    def s_czapka(d, t, t0):
        note(d, "schyla się po czapkę z pawimi piórami…", 500, 44, JAS)
        k = ease((t - t0 - 1.0) / 1.0)
        person(d, 460, t, "JASIEK", JAS, ncol=JAS, pose=dict(torso=0.9 * k, la=0.6 + 0.6 * k))
        d.ellipse([560, 1180, 680, 1230], fill=(60, 60, 80))
        for i in range(5):
            d.line([(620, 1190), (580 + i * 22, 1110)], fill=(60, 160, 140), width=5)
            d.ellipse([570 + i * 22, 1100, 590 + i * 22, 1120], fill=(40, 90, 200))
        horn_m(d, 300, 900 + 300 * k, 1.0)
        if k > 0.8:
            d.text((300, 1050), "GUBI RÓG!", font=font(50), fill=(235, 90, 90), anchor="mm", stroke_width=4, stroke_fill=(10, 10, 16))

    def s_kosy(d, t, t0):
        note(d, "o świcie chłopi czekają na znak…", 500, 46, (255, 200, 150))
        d.ellipse([700, 600, 860, 760], fill=(255, 190, 110))
        for k in range(5):
            x = 120 + k * 150
            person(d, x, t, "CHŁOPI" if k == 0 else "", CH, ncol=CH, s=0.6, y=1180, pose=dict(la=2.6))
            d.line([(x - 40, 900), (x - 40, 1040)], fill=(150, 116, 60), width=6)
            d.polygon([(x - 40, 900), (x + 20, 880), (x - 40, 920)], fill=(200, 200, 210))

    def s_taniec(d, t, t0):
        note(d, "znaku nie ma: Chochoł gra, wszyscy tańczą jak we śnie", 500, 40, (200, 200, 230))
        chochol_m(d, 140, t, 0.6)
        for k in range(4):
            a = t * 1.2 + k * math.pi / 2
            person(d, 560 + 170 * math.cos(a), t, "", [GOS, JAS, CH, WER][k], s=0.6, y=1180 + 30 * math.sin(a))

    def s_sznur(d, t, t0):
        k = ease((t - t0) / 0.3)
        d.text((CX, 600), "„OSTAŁ CI SIĘ", font=font(int(70 * (0.8 + 0.2 * k))), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        d.text((CX, 690), "INO SZNUR”", font=font(int(70 * (0.8 + 0.2 * k))), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        person(d, CX, t, "JASIEK", JAS, ncol=JAS, pose=dict(la=1.0))
        pts = [(CX + 80 + i * 12, 950 + 30 * math.sin(i * 0.8 + t * 3)) for i in range(15)]
        d.line(pts, fill=(200, 170, 110), width=6)

    def s_mat(d, t, t0):
        matura_card(d, t, t0, "NA MATURĘ:", ["marazm", "i niemoc narodu"], 72)

    return make_draw(ws, "WESELE cz. 3 · zakończenie", [("", 1, s_hook), ("Wernyhora", 1, s_wer), ("Gospodarz", 1, s_jas),
                     ("Jasiek", 2, s_czapka), ("swicie", 2, s_kosy), ("Wtedy", 1, s_taniec), ("Jaskowi", 2, s_sznur),
                     ("mature", 1, s_mat), ("Zapisz", 1, cta_end)])


# ================================================================ DZIADY cz. III: fabuła
def dziady(ws, dur):
    KON, PIO, ROS = (236, 236, 244), (200, 180, 150), (255, 110, 110)

    def s_hook(d, t, t0):
        big_hook(d, t, ["DLACZEGO KONRAD", "PRAWIE", "BLUŹNI BOGU?"], [YEL, WHITE, (255, 100, 100)])
        person(d, CX, t, "KONRAD", KON, y=1150, s=0.85, pose=dict(la=2.6, ra=-2.6))

    def s_wilno(d, t, t0):
        note(d, "Wilno 1823: Rosjanie więżą filomatów", 500, 46, ROS)
        bars(d, 160, 760)
        for k in range(3):
            person(d, 300 + k * 160, t, "", (200, 200, 220), s=0.6, y=1180)
        person(d, 840, t, "", ROS, s=0.6, y=1180)

    def s_gustaw(d, t, t0):
        k = ease((t - t0 - 1.0) / 0.8)
        note(d, "Gustaw przemienia się w Konrada", 500, 48)
        col = tuple(int(a + (b - a) * k) for a, b in zip((170, 170, 200), KON))
        person(d, CX, t, "GUSTAW" if k < 0.5 else "KONRAD", col, ncol=YEL)
        if 0 < k < 1:
            for i in range(10):
                a = i * 0.63 + t * 3
                d.ellipse([CX + 160 * math.cos(a) - 8, 880 + 160 * math.sin(a) - 8, CX + 160 * math.cos(a) + 8, 880 + 160 * math.sin(a) + 8], fill=YEL)

    def s_impro(d, t, t0):
        note(d, "Wielka Improwizacja: władza nad duszami", 500, 46, YEL)
        person(d, CX, t, "KONRAD", KON, pose=dict(la=2.7, ra=-2.7))
        if int(t * 3) % 3 == 0:
            d.line([(700, 600), (650, 700), (700, 700), (640, 820)], fill=(255, 240, 150), width=8)
        d.text((CX - 200, 720), "?!", font=font(100), fill=(255, 100, 100), anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))

    def s_piotr(d, t, t0):
        note(d, "ratuje go ksiądz Piotr: egzorcyzm", 500, 46, PIO)
        person(d, 260, t, "KS. PIOTR", PIO, ncol=PIO, pose=dict(la=1.4))
        d.line([(400, 760), (400, 880)], fill=YEL, width=10)
        d.line([(360, 800), (440, 800)], fill=YEL, width=10)
        person(d, 660, t, "KONRAD", KON, y=1150, pose=dict(torso=0.6, la=0.2, ra=-0.2))

    def s_wizja(d, t, t0):
        note(d, "widzenie: Polska jak Chrystus zmartwychwstanie", 500, 42, YEL)
        r = 150 + 15 * math.sin(t * 3)
        d.ellipse([CX - r, 880 - r, CX + r, 880 + r], fill=(255, 230, 140))
        d.line([(CX, 760), (CX, 1000)], fill=(120, 40, 40), width=18)
        d.line([(CX - 80, 820), (CX + 80, 820)], fill=(120, 40, 40), width=18)
        d.text((CX, 1110), "POLSKA", font=font(50), fill=WHITE, anchor="mm")

    def s_mat(d, t, t0):
        matura_card(d, t, t0, "NA MATURĘ:", ["mesjanizm"], 90)
        d.text((CX, 980), "Polska =", font=font(46), fill=(200, 200, 220), anchor="mm")
        d.text((CX, 1060), "Chrystus narodów", font=font(56), fill=WHITE, anchor="mm")

    return make_draw(ws, "DZIADY cz. III · Mickiewicz", [("", 1, s_hook), ("Wilno", 1, s_wilno), ("celi", 1, s_gustaw),
                     ("Wielka", 1, s_impro), ("Ratuje", 1, s_piotr), ("widzenie", 1, s_wizja), ("mature", 1, s_mat), ("Zapisz", 1, cta_end)])


# ================================================================ DZIADY cz. 2: motywy
def dziady2(ws, dur):
    KON, PIO, ROS = (236, 236, 244), (200, 180, 150), (255, 110, 110)

    def s_hook(d, t, t0):
        big_hook(d, t, ["KONRAD:", "BOHATER", "CZY PYSZNY", "BUNTOWNIK?"], [YEL, WHITE, WHITE, (255, 100, 100)])
        person(d, CX, t, "KONRAD", KON, y=1150, s=0.8, pose=dict(la=2.6, ra=-2.6))

    def s_mart(d, t, t0):
        num_title(d, t, t0, 1, "MARTYROLOGIA")
        bars(d, 160, 620, y0=700)
        for k in range(2):
            person(d, 280 + k * 180, t, "", (200, 200, 220), s=0.6, y=1180, pose=dict(torso=0.3))
        person(d, 760, t, "ROSJANIN", ROS, ncol=ROS, s=0.75, y=1180, pose=dict(ra=-1.4))

    def s_bal(d, t, t0):
        note(d, "Nowosilcow: śledztwa i bal", 500, 48, ROS)
        person(d, 300, t, "SENATOR", ROS, ncol=ROS, pose=dict(la=1.6, ra=-1.6))
        for i in range(3):
            x = 560 + i * 110
            y = 900 + 30 * math.sin(t * 4 + i)
            person(d, x, t, "", (180, 170, 220), s=0.5, y=y + 200)
        d.ellipse([650, 720, 690, 750], fill=YEL)
        d.line([(686, 735), (686, 640), (720, 660)], fill=YEL, width=7)

    def s_prom(d, t, t0):
        num_title(d, t, t0, 2, "PROMETEIZM")
        r = 70 + 8 * math.sin(t * 5)
        d.ellipse([650 - r, 820 - r, 650 + r, 820 + r], fill=(255, 150, 60))
        d.ellipse([650 - r * 0.5, 820 - r * 0.5, 650 + r * 0.5, 820 + r * 0.5], fill=(255, 230, 120))
        person(d, 330, t, "KONRAD", KON, pose=dict(ra=-2.5))
        d.text((650, 970), "cierpię za naród", font=font(38, True), fill=WHITE, anchor="mm")

    def s_pycha(d, t, t0):
        note(d, "...ale gubi go PYCHA", 500, 54, (255, 100, 100))
        person(d, CX, t, "KONRAD", KON, pose=dict(la=2.7, ra=-2.7))
        if int(t * 3) % 3 == 0:
            d.line([(700, 620), (650, 720), (700, 720), (640, 840)], fill=(255, 240, 150), width=8)
        d.text((CX - 200, 720), "?!", font=font(100), fill=(255, 100, 100), anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))

    def s_mes(d, t, t0):
        num_title(d, t, t0, 3, "MESJANIZM")
        person(d, 250, t, "KS. PIOTR", PIO, ncol=PIO, pose=dict(la=1.4, ra=-1.4))
        r = 120 + 12 * math.sin(t * 3)
        d.ellipse([640 - r, 860 - r, 640 + r, 860 + r], fill=(255, 230, 140))
        d.line([(640, 760), (640, 980)], fill=(120, 40, 40), width=16)
        d.line([(570, 815), (710, 815)], fill=(120, 40, 40), width=16)
        d.text((640, 1060), "Chrystus narodów", font=font(40, True), fill=WHITE, anchor="mm")

    def s_mat(d, t, t0):
        matura_card(d, t, t0, "NA MATURĘ: 3 SŁOWA", ["martyrologia", "prometeizm", "mesjanizm"], 70)

    return make_draw(ws, "DZIADY cz. III · motywy", [("", 1, s_hook), ("pierwszy", 1, s_mart), ("senator", 1, s_bal),
                     ("drugi", 1, s_prom), ("ale", 1, s_pycha), ("trzeci", 1, s_mes), ("mature", 1, s_mat), ("Zapisz", 1, cta_end)])


def glass_house(d, x, y, s=1.0, t=0.0, broken=False):
    w, h = 220 * s, 180 * s
    col = (150, 220, 255) if not broken else (110, 110, 130)
    d.rectangle([x - w / 2, y - h, x + w / 2, y], fill=(120, 200, 240, 0) if False else None, outline=col, width=6)
    d.polygon([(x - w / 2 - 20 * s, y - h), (x + w / 2 + 20 * s, y - h), (x, y - h - 90 * s)], outline=col, width=6)
    for i in range(1, 3):
        d.line([(x - w / 2 + i * w / 3, y - h), (x - w / 2 + i * w / 3, y)], fill=col, width=4)
    d.line([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2)], fill=col, width=4)
    if not broken:
        g = int(40 * (1 + math.sin(t * 4)))
        d.line([(x - w / 2 + 20, y - h + 20), (x - w / 2 + 50 + g, y - 30)], fill=(240, 250, 255), width=5)
    else:
        d.line([(x - 40 * s, y - h), (x + 10 * s, y - h / 2), (x - 20 * s, y)], fill=(255, 100, 100), width=6)


# ================================================================ PRZEDWIOŚNIE cz. 1: fabuła
def przedwiosnie(ws, dur):
    CEZ, OJC, MAT, ROS = (236, 236, 244), (200, 180, 150), (255, 180, 200), (255, 110, 110)

    def s_hook(d, t, t0):
        big_hook(d, t, ["SZKLANE DOMY:", "PIĘKNE", "KŁAMSTWO?"], [YEL, WHITE, (255, 100, 100)])
        glass_house(d, CX, 1180, 0.9, t)

    def s_baku(d, t, t0):
        note(d, "Cezary dorasta w Baku", 500, 50)
        for i, x in enumerate([180, 330, 640, 780]):
            hh = 180 + 60 * (i % 2)
            d.rectangle([x - 60, FLOOR_Y - hh, x + 60, FLOOR_Y], fill=(70, 60, 80))
        person(d, CX, t, "CEZARY", CEZ, s=0.85, y=1150)

    def s_rew(d, t, t0):
        note(d, "rewolucja: matka umiera", 500, 50, ROS)
        for i in range(4):
            fx = 150 + i * 210
            fh = 70 + 25 * math.sin(t * 8 + i)
            d.polygon([(fx - 40, FLOOR_Y), (fx + 40, FLOOR_Y), (fx, FLOOR_Y - fh - 60)], fill=(255, 120, 40))
        person(d, 300, t, "CEZARY", CEZ, pose=dict(la=2.4, ra=-2.4))
        person(d, 640, t, "MATKA", MAT, ncol=MAT, y=1180, pose=dict(torso=math.pi / 2 * 0.9, la=0.3, ra=-0.3))

    def s_ojciec(d, t, t0):
        note(d, "ojciec: w Polsce są szklane domy!", 500, 44, YEL)
        person(d, 240, t, "SEWERYN", OJC, ncol=OJC, pose=dict(ra=-1.8))
        person(d, 420, t, "CEZARY", CEZ, s=0.8, y=1120)
        glass_house(d, 690, 1000, 0.9, t)
        d.ellipse([550, 680, 830, 1050], outline=(220, 220, 240), width=4)

    def s_umiera(d, t, t0):
        note(d, "ojciec umiera w drodze", 500, 50, (200, 200, 220))
        d.rectangle([150, 1000, 780, 1150], fill=(60, 55, 70))
        for x in (220, 710):
            d.ellipse([x - 45, 1120, x + 45, 1210], fill=(30, 30, 40))
        person(d, 600, t, "SEWERYN", OJC, ncol=OJC, y=1180, pose=dict(torso=math.pi / 2 * 0.9, la=0.3, ra=-0.3))
        person(d, 260, t, "CEZARY", CEZ, s=0.8, y=1120, pose=dict(torso=0.3))

    def s_polska(d, t, t0):
        note(d, "w Polsce: zamiast domów - bieda", 500, 46, ROS)
        glass_house(d, 650, FLOOR_Y, 0.9, t, broken=True)
        d.text((650, 720), "?", font=font(140), fill=(255, 100, 100), anchor="mm")
        person(d, 260, t, "CEZARY", CEZ, pose=dict(la=1.0, ra=-1.0))

    def s_wojna(d, t, t0):
        note(d, "wojna z bolszewikami, potem Nawłoć", 500, 42)
        person(d, 300, t, "CEZARY", CEZ, walk=True, pose=dict(ra=-1.2))
        d.line([(340, 880), (470, 780)], fill=(140, 120, 90), width=10)
        d.rectangle([590, 860, 840, FLOOR_Y], fill=(220, 210, 180))
        d.polygon([(570, 860), (860, 860), (715, 740)], fill=(150, 60, 50))
        d.text((715, 1200), "NAWŁOĆ", font=font(36, True), fill=(40, 30, 30), anchor="mm")

    def s_mat(d, t, t0):
        matura_card(d, t, t0, "NA MATURĘ:", ["szklane domy", "= utopia"], 80)
        d.text((CX, 1060), "mit idealnej Polski", font=font(48), fill=WHITE, anchor="mm")

    return make_draw(ws, "PRZEDWIOŚNIE · Żeromski", [("", 1, s_hook), ("Baku", 1, s_baku), ("Wybucha", 1, s_rew),
                     ("Ojciec", 1, s_ojciec), ("umiera", 2, s_umiera), ("Polsce", 1, s_polska), ("walczy", 1, s_wojna),
                     ("mature", 1, s_mat), ("Zapisz", 1, cta_end)])


# ================================================================ PRZEDWIOŚNIE cz. 2: motywy
def przedwiosnie2(ws, dur):
    CEZ, LUL, GAJ = (236, 236, 244), (255, 110, 110), (140, 200, 255)

    def s_hook(d, t, t0):
        big_hook(d, t, ["KTO MA RACJĘ:", "GAJOWIEC", "CZY LULEK?"], [YEL, (140, 200, 255), (255, 110, 110)])
        person(d, 240, t, "GAJOWIEC", GAJ, ncol=GAJ, y=1150, s=0.75)
        person(d, 680, t, "LULEK", LUL, ncol=LUL, y=1150, s=0.75, pose=dict(ra=-2.5))

    def s_utop(d, t, t0):
        num_title(d, t, t0, 1, "UTOPIA")
        glass_house(d, 640, 1150, 1.0, t)
        person(d, 250, t, "CEZARY", CEZ, pose=dict(ra=-1.4))

    def s_rew(d, t, t0):
        num_title(d, t, t0, 2, "REWOLUCJA")
        person(d, 300, t, "LULEK", LUL, ncol=LUL, pose=dict(ra=-2.7, la=1.0))
        d.rectangle([520, 700, 760, 860], fill=(200, 40, 40))
        d.line([(520, 700), (520, 1200)], fill=(140, 120, 90), width=10)
        d.text((640, 780), "SIŁĄ!", font=font(60), fill=WHITE, anchor="mm")

    def s_ref(d, t, t0):
        num_title(d, t, t0, 3, "REFORMA")
        person(d, 260, t, "GAJOWIEC", GAJ, ncol=GAJ, pose=dict(ra=-1.0))
        k = min(4, int((t - t0) * 1.5) + 1)
        for i in range(k):
            d.rectangle([520 + (i % 2) * 130, 1170 - (i // 2) * 90 - 80, 640 + (i % 2) * 130, 1170 - (i // 2) * 90], fill=(200, 120, 80), outline=(120, 60, 40), width=4)
        d.text((650, 760), "powoli", font=font(48, True), fill=GAJ, anchor="mm")

    def s_cez(d, t, t0):
        note(d, "Cezary nie ufa gotowym receptom", 500, 46)
        person(d, CX, t, "CEZARY", CEZ, pose=dict(la=2.2, ra=-2.2))
        d.text((CX - 230, 760), "?", font=font(110), fill=LUL, anchor="mm")
        d.text((CX + 230, 760), "?", font=font(110), fill=GAJ, anchor="mm")

    def s_mat(d, t, t0):
        matura_card(d, t, t0, "NA MATURĘ: 3 SŁOWA", ["utopia", "rewolucja", "reforma"], 76)

    return make_draw(ws, "PRZEDWIOŚNIE cz. 2 · motywy", [("", 1, s_hook), ("pierwszy", 1, s_utop), ("drugi", 1, s_rew),
                     ("trzeci", 1, s_ref), ("Cezary", 2, s_cez), ("mature", 1, s_mat), ("Zapisz", 1, cta_end)])


# ================================================================ PRZEDWIOŚNIE cz. 3: zakończenie
def przedwiosnie3(ws, dur):
    CEZ, KAR, LAU, ROB = (236, 236, 244), (255, 200, 220), (200, 160, 255), (190, 190, 200)

    def s_hook(d, t, t0):
        big_hook(d, t, ["DLACZEGO", "MARSZ NA", "BELWEDER?"], [WHITE, YEL, (255, 100, 100)])
        person(d, CX, t, "CEZARY", CEZ, y=1150, s=0.8, walk=True)

    def s_milosc(d, t, t0):
        note(d, "Cezary: zawód miłosny", 500, 50, (255, 150, 170))
        heart(d, CX, 760, 70)
        d.line([(CX - 10, 700), (CX + 15, 760), (CX - 5, 820)], fill=(20, 20, 30), width=8)
        person(d, CX, t, "CEZARY", CEZ, y=1150, pose=dict(torso=0.4))

    def s_kar(d, t, t0):
        note(d, "Karolina otruta, Laura odrzuca", 500, 46)
        person(d, 300, t, "KAROLINA", KAR, ncol=KAR, y=1180, pose=dict(torso=math.pi / 2 * 0.9, la=0.3, ra=-0.3))
        person(d, 520, t, "CEZARY", CEZ, s=0.85, y=1120)
        person(d, 760, t, "LAURA", LAU, ncol=LAU, s=0.85, y=1120, pose=dict(la=1.6))

    def s_bieda(d, t, t0):
        note(d, "Warszawa: bieda w suterenach", 500, 46)
        d.rectangle([140, 900, 800, FLOOR_Y], fill=(45, 42, 55), outline=(90, 90, 110), width=6)
        for x in (260, 420, 580):
            person(d, x, t, "", ROB, s=0.5, y=1220, pose=dict(torso=0.3))
        person(d, 720, t, "CEZARY", CEZ, s=0.7, y=1180)

    def s_marsz(d, t, t0):
        note(d, "demonstracja robotników -> Belweder", 500, 42, (255, 110, 110))
        for i in range(5):
            person(d, 120 + i * 120 + (t * 30) % 40, t, "", ROB, s=0.55, y=1200, walk=True)
        d.rectangle([700, 740, 830, 820], fill=(200, 40, 40))
        d.line([(700, 740), (700, 1150)], fill=(140, 120, 90), width=8)

    def s_sam(d, t, t0):
        note(d, "odłącza się i idzie SAM, na czele", 500, 44, YEL)
        for i in range(3):
            person(d, 140 + i * 110, t, "", ROB, s=0.5, y=1210, walk=True)
        person(d, 640, t, "CEZARY", CEZ, walk=True)

    def s_autor(d, t, t0):
        note(d, "komunizm czy bunt? autor nie mówi", 500, 44)
        person(d, CX, t, "CEZARY", CEZ, walk=True)
        d.text((CX - 220, 760), "?", font=font(120), fill=YEL, anchor="mm")
        d.text((CX + 220, 760), "?", font=font(120), fill=YEL, anchor="mm")

    def s_mat(d, t, t0):
        matura_card(d, t, t0, "NA MATURĘ:", ["zakończenie", "otwarte"], 84)
        d.text((CX, 1060), "tytuł = czas przed przełomem", font=font(40), fill=WHITE, anchor="mm")

    return make_draw(ws, "PRZEDWIOŚNIE cz. 3 · zakończenie", [("", 1, s_hook), ("Cezary", 1, s_milosc), ("Karolina", 1, s_kar),
                     ("Wraca", 1, s_bieda), ("koncu", 1, s_marsz), ("Odlacza", 1, s_sam), ("Autor", 1, s_autor),
                     ("mature", 1, s_mat), ("Zapisz", 1, cta_end)])



# ================================================================ MONTAŻ v2 (od 5.12): pod utrzymanie widza
# Diagnoza z Metricool 5.12: ok. 50% widzów IG przewija w pierwszych 3 s, średnio oglądają 9-11 s z 40 s.
# v2: (1) wejście z przybliżeniem, bez stojącej planszy; (2) obietnica „na końcu: co zapamiętać na maturę”;
# (3) pasek postępu; (4) lekkie przybliżenie cały czas + „pchnięcie” i błysk przy zmianie sceny;
# (5) tempo 1,12x; (6) koniec na planszy maturalnej (bez planszy „Zapisz/Obserwuj”), żeby film się zapętlał.
V2_SPEED = 1.12
V2_HOOKS = {  # rolki ze starym wstępem „X w 40 sekund”: wycinamy wstęp i dajemy mocny napis na pierwszej scenie
    "zbrodnia": (2.80, ["ZABIŁ.", "NIKT GO NIE ZŁAPAŁ.", "SAM SIĘ PRZYZNAŁ."]),
    "wesele": (None, ["SZANSA NA WOLNOŚĆ", "STRACONA", "PRZEZ CZAPKĘ"]),
}
RED = (255, 96, 96)
PROMISE = "NA KOŃCU: CO ZAPAMIĘTAĆ NA MATURĘ"
FILM = os.environ.get("V2_FILM") == "1"  # wersja do filmu YT: bez plakietek i paska (film ma własne)


BOOKMARK = "ZAPISZ PRZED SPRAWDZIANEM"


def v2_render(name, ws, dur, draw):
    import numpy as np
    start, hook = 0.0, None
    if name in V2_HOOKS:
        start, hook = V2_HOOKS[name]
        if start is None:
            start = find(ws, "Rok", 1, 0.0) - 0.08
    zs = [a for w, a, b in ws if w.lower().startswith("zapisz")]
    end = (zs[-1] - 0.12) if zs else dur
    cuts = sorted(a for a in SCENE_TS if start + 0.5 < a < end)
    if not cuts:
        cuts = [start + 4.5 * i for i in range(1, int((end - start) / 4.5))]
    span = end - start
    total = span / V2_SPEED + 0.35
    bookmark_from = cuts[-1] if cuts else end - 5

    def frame(T):
        t = min(start + T * V2_SPEED, end - 0.02)
        img = draw(max(t, start + 0.1) if hook else t, 0).convert("RGB")
        d = ImageDraw.Draw(img)
        rel = t - start
        if hook and rel < 3.4:
            d.rounded_rectangle([50, 372, 870, 372 + 105 * len(hook) + 22], radius=28, fill=(14, 13, 22))
            for i, l in enumerate(hook):
                if rel >= 0.45 * i:
                    f = 84
                    while d.textlength(l, font=font(f)) > 780:
                        f -= 4
                    d.text((CX, 438 + i * 105), l, font=font(f), fill=[YEL, WHITE, RED][i % 3], anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
        if rel < 3.6 and not FILM:  # obietnica: po co zostać do końca
            k = ease(min(1, rel / 0.25))
            y = 1292
            d.rounded_rectangle([CX - 372 * k, y - 38, CX + 372 * k, y + 38], radius=38, fill=RED)
            if k > 0.9:
                pf = 34
                while d.textlength(PROMISE, font=font(pf)) > 700:
                    pf -= 2
                d.text((CX, y), PROMISE, font=font(pf), fill=(16, 14, 24), anchor="mm")
        if t >= bookmark_from + 1.2 and not FILM:  # zamiast planszy „Zapisz”
            y = 1292
            d.rounded_rectangle([CX - 335, y - 38, CX + 335, y + 38], radius=38, fill=YEL)
            d.polygon([(CX - 300, y - 22), (CX - 272, y - 22), (CX - 272, y + 24), (CX - 286, y + 10), (CX - 300, y + 24)], fill=(16, 14, 24))
            d.text((CX + 30, y), BOOKMARK, font=font(32), fill=(16, 14, 24), anchor="mm")
        if not FILM:  # pasek postępu
            d.rounded_rectangle([60, 284, 860, 296], radius=6, fill=(52, 48, 74))
            d.rounded_rectangle([60, 284, 60 + max(12, 800 * rel / span), 296], radius=6, fill=YEL)
        # ruch kamery
        last = max([start] + [c for c in cuts if c <= t])
        nxt = min([c for c in cuts if c > t] + [end])
        z = 1.0 + 0.045 * (t - last) / max(0.5, nxt - last)
        since = t - last
        if last == start:
            z += 0.11 * (1 - ease(min(1, since / 0.45)))
        elif since < 0.3:
            z += 0.07 * (1 - ease(since / 0.3))
        if z > 1.001:
            cx, cy = 480, 880
            w, h = W / z, H / z
            x0 = min(max(cx - w / 2, 0), W - w)
            y0 = min(max(cy - h / 2, 0), H - h)
            img = img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h))
        if last != start and since < 0.1:
            a = 0.35 * (1 - since / 0.1)
            img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), a)
        return img

    if len(sys.argv) > 3 and sys.argv[3] == "still":
        ts = [float(x) for x in sys.argv[4:]]
        sheet = Image.new("RGB", (270 * len(ts), 480))
        for i, T in enumerate(ts):
            sheet.paste(frame(T).resize((270, 480)), (270 * i, 0))
        sheet.save(f"/tmp/claude-0/-home-user-Filmiki/62fa47c8-e52f-5625-8e1f-5cbe8459c56b/scratchpad/v2_{name}.png")
        print("still", name, round(total, 1), "s; ciecia:", [round((c - start) / V2_SPEED, 1) for c in cuts])
        return
    sub = "v2film" if FILM else "v2"
    os.makedirs(f"{OUT}/{sub}", exist_ok=True)
    voice = f"{OUT}/{name}_voice.mp3"
    va = f"{OUT}/{sub}/{name}_v.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{start:.2f}", "-to", f"{end:.2f}", "-i", voice,
                    "-af", f"atempo={V2_SPEED},afade=t=out:st={span / V2_SPEED - 0.08:.2f}:d=0.08,apad=pad_dur=0.35", va], check=True)
    raw = f"{OUT}/{sub}/{name}_raw.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(anim.FPS), "-i", "-", "-i", va, "-t", f"{total:.2f}",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", raw], stdin=subprocess.PIPE)
    for fi in range(int(total * anim.FPS)):
        ff.stdin.write(frame(fi / anim.FPS).tobytes())
    ff.stdin.close()
    ff.wait()
    # to samo co mix_music.sh (-15 dB), ale bez basha, żeby działało też na Windowsie
    D = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", raw]))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-stream_loop", "-1", "-i", f"{ROOT}/rolki/muzyka/phonk_glodsukcesu.mp3", "-filter_complex",
                    f"[1:a]volume=-15dB,afade=t=in:d=0.3,afade=t=out:st={max(0, D - 1.2):.2f}:d=1.2,atrim=0:{D}[m];[0:a]asplit=2[v][sc];"
                    "[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];[v][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/{sub}/LEK_{name}.mp4"], check=True)
    os.remove(raw)
    os.remove(va)
    print("v2", name, round(total, 1), "s")


if __name__ == "__main__":
    name = sys.argv[1]
    voice = f"{OUT}/{name}_voice.mp3"
    ws = words(voice)
    dur = ws[-1][2] + 0.3
    draw = {"lalka": lalka, "zbrodnia": zbrodnia, "wesele": wesele, "pantadeusz": pantadeusz, "pantadeusz2": pantadeusz2, "antygona": antygona, "lalka2": lalka2, "antygona2": antygona2, "lalkakoniec": lalkakoniec, "antygonakoniec": antygonakoniec, "pantadeuszkoniec": pantadeuszkoniec, "zbrodnia2": zbrodnia2, "zbrodnia3": zbrodnia3, "wesele2": wesele2, "wesele3": wesele3, "dziady": dziady, "dziady2": dziady2, "przedwiosnie": przedwiosnie, "przedwiosnie2": przedwiosnie2, "przedwiosnie3": przedwiosnie3}[name](ws, dur)
    if len(sys.argv) > 2 and sys.argv[2] == "v2":
        v2_render(name, ws, dur, draw)
        sys.exit()
    if len(sys.argv) > 2 and sys.argv[2] == "still":
        ts = [float(x) for x in sys.argv[3:]]
        sheet = Image.new("RGB", (270 * len(ts), 480))
        for i, t in enumerate(ts):
            sheet.paste(draw(t, 0).resize((270, 480)), (270 * i, 0))
        sheet.save(f"/tmp/claude-0/-home-user-Filmiki/62fa47c8-e52f-5625-8e1f-5cbe8459c56b/scratchpad/lek_{name}.png")
        print("still", dur, [(w, a) for w, a, b in ws][:3])
        sys.exit()
    raw = f"{OUT}/{name}_raw.mp4"
    anim.render(dur, draw, voice, raw, tail=0.8)
    subprocess.run(["bash", os.path.join(os.path.dirname(__file__), "mix_music.sh"), raw,
                    f"{ROOT}/rolki/muzyka/phonk_glodsukcesu.mp3", f"{OUT}/LEK_{name}.mp4", "-17"], check=True)
    os.remove(raw)
