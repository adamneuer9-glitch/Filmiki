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

OUT = "/home/user/Filmiki/rolki/lektury"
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


if __name__ == "__main__":
    name = sys.argv[1]
    voice = f"{OUT}/{name}_voice.mp3"
    ws = words(voice)
    dur = ws[-1][2] + 0.3
    draw = {"lalka": lalka}[name](ws, dur)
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
                    "/home/user/Filmiki/rolki/muzyka/phonk_glodsukcesu.mp3", f"{OUT}/LEK_{name}.mp4", "-17"], check=True)
    os.remove(raw)
