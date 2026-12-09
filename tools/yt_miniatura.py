#!/usr/bin/env python3
"""Miniatury YT 1280x720 w stylu „Lalka w 3 minuty”: duży tytuł z obrysem, scena z ludzikami po prawej, plakietka.
Użycie: yt_miniatura.py antygona|pantadeusz"""
import sys, os, math
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from anim import font, stickman
OUT = "/home/user/Filmiki/rolki/yt_lektury"
YEL, WH, DARK = (255, 214, 70), (245, 245, 250), (14, 12, 22)

def grad(w, h, c1, c2, horiz=False):
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    n = w if horiz else h
    for i in range(n):
        k = i / max(1, n - 1)
        c = tuple(int(a + (b - a) * k) for a, b in zip(c1, c2))
        (d.line([(i, 0), (i, h)], fill=c) if horiz else d.line([(0, i), (w, i)], fill=c))
    return im

def tag(d, x, y, s, bg, fg, size):
    f = font(size, True); w = d.textlength(s, font=f)
    d.rounded_rectangle([x, y, x + w + 28, y + size + 18], radius=10, fill=bg)
    d.text((x + 14, y + 7), s, font=f, fill=fg)

def name(d, x, y, s, col):
    f = font(22, True); w = d.textlength(s, font=f)
    d.rounded_rectangle([x - w / 2 - 10, y - 16, x + w / 2 + 10, y + 16], radius=6, fill=(10, 10, 16))
    d.text((x, y), s, font=f, fill=col, anchor="mm")

def crown(d, x, y, s=1.0):
    p = [(-40, 0), (-40, -40), (-20, -15), (0, -50), (20, -15), (40, -40), (40, 0)]
    d.polygon([(x + a * s, y + b * s) for a, b in p], fill=(255, 205, 60), outline=(120, 80, 0))

def base(left_c, right_c, panel_c1, panel_c2):
    img = grad(1280, 720, left_c, right_c, horiz=True)
    pan = grad(460, 720, panel_c1, panel_c2)
    img.paste(pan, (820, 0))
    d = ImageDraw.Draw(img)
    # reflektory
    ov = Image.new("RGBA", (1280, 720), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for cx in (930, 1150):
        od.polygon([(cx - 30, 0), (cx + 30, 0), (cx + 110, 640), (cx - 110, 640)], fill=(255, 255, 255, 28))
    img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    return img

def title_block(d, word, sub, pill, pill_bg, chips=("FABUŁA", "3 MOTYWY", "ZAKOŃCZENIE")):
    tag(d, 40, 40, "LEKTURY W MINUTĘ", YEL, DARK, 30)
    f = 190
    while d.textlength(word, font=font(f, True)) > 740 and f > 50: f -= 6
    d.text((36, 120), word, font=font(f, True), fill=YEL, stroke_width=10, stroke_fill=(10, 10, 16))
    d.text((44, 150 + f), sub, font=font(84, True), fill=WH, stroke_width=4, stroke_fill=(10, 10, 16))
    y = 290 + f
    pf = font(44, True); w = d.textlength(pill, font=pf)
    d.rounded_rectangle([40, y, 40 + w + 50, y + 78], radius=14, fill=pill_bg)
    d.text((65, y + 14), pill, font=pf, fill=WH)
    x = 40
    for c in chips:
        cf = font(30, True); w = d.textlength(c, font=cf)
        d.rounded_rectangle([x, 618, x + w + 32, 670], radius=26, outline=YEL, width=3)
        d.text((x + 16, 628), c, font=cf, fill=YEL); x += w + 48

def antygona():
    img = base((28, 22, 46), (40, 26, 52), (120, 24, 34), (60, 10, 18))
    d = ImageDraw.Draw(img)
    title_block(d, "ANTYGONA", "w 2 minuty", "KTO NAPRAWDĘ PRZEGRYWA?", (215, 45, 60))
    # grota + ludziki
    d.rectangle([820, 600, 1280, 720], fill=(40, 30, 30))
    d.line([(820, 600), (1280, 600)], fill=(90, 70, 70), width=4)
    hx, hy, hr = stickman(d, 930, 450, s=0.75, color=(255, 190, 215), pose=dict(la=0.35, ra=-0.35))
    name(d, hx, hy - hr - 30, "ANTYGONA", (255, 190, 215))
    hx, hy, hr = stickman(d, 1160, 450, s=0.75, color=(255, 120, 110), pose=dict(la=2.5, ra=-0.3))
    crown(d, hx, hy - hr + 4, 0.8); name(d, hx, hy - hr - 60, "KREON", (255, 120, 110))
    d.text((1045, 300), "VS", font=font(84, True), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=(10, 10, 16))
    d.rectangle([0, 706, 1280, 720], fill=(215, 45, 60))
    img.save(f"{OUT}/antygona2min_miniatura.jpg", quality=93)

def pantadeusz():
    img = base((22, 30, 26), (30, 40, 30), (34, 92, 60), (14, 40, 26))
    d = ImageDraw.Draw(img)
    title_block(d, "PAN TADEUSZ", "w 2 minuty", "SEKRET KSIĘDZA ROBAKA", (200, 120, 30))
    d.rectangle([820, 600, 1280, 720], fill=(30, 46, 30))
    # dworek w tle
    d.rectangle([1120, 470, 1260, 600], fill=(225, 215, 185)); d.polygon([(1105, 475), (1190, 410), (1275, 475)], fill=(150, 105, 55))
    hx, hy, hr = stickman(d, 920, 450, s=0.75, color=(150, 120, 90), pose=dict(la=1.2, ra=-0.4))
    name(d, hx, hy - hr - 30, "KS. ROBAK", YEL)
    d.text((hx + 70, hy - hr - 100), "?", font=font(120, True), fill=(235, 80, 80), anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
    hx, hy, hr = stickman(d, 1060, 455, s=0.7, color=(255, 190, 120), pose=dict(la=0.5))
    name(d, hx, hy - hr - 30, "TADEUSZ", (255, 190, 120))
    d.rectangle([0, 706, 1280, 720], fill=(200, 120, 30))
    img.save(f"{OUT}/pantadeusz2min_miniatura.jpg", quality=93)


def heart(d, x, y, r, col=(235, 70, 90)):
    d.ellipse([x - r, y - r * 0.8, x + 2, y + r * 0.2], fill=col)
    d.ellipse([x - 2, y - r * 0.8, x + r, y + r * 0.2], fill=col)
    d.polygon([(x - r, y - r * 0.3), (x + r, y - r * 0.3), (x, y + r)], fill=col)

def floor(d, col, line):
    d.rectangle([820, 600, 1280, 720], fill=col); d.line([(820, 600), (1280, 600)], fill=line, width=4)

def zbrodnia():
    img = base((30, 20, 24), (44, 24, 30), (110, 20, 20), (40, 6, 8))
    d = ImageDraw.Draw(img)
    title_block(d, "ZBRODNIA I KARA", "w 2 minuty", "DLACZEGO SIĘ PRZYZNAŁ?", (200, 30, 40))
    floor(d, (36, 26, 28), (90, 60, 60))
    hx, hy, hr = stickman(d, 960, 450, s=0.8, color=(236, 236, 244), pose=dict(la=2.6, ra=-2.6, torso=0.12))
    name(d, hx, hy - hr - 30, "RASKOLNIKOW", YEL)
    # siekiera
    d.line([(1120, 560), (1180, 330)], fill=(140, 100, 60), width=14)
    d.polygon([(1165, 330), (1235, 300), (1240, 390), (1180, 380)], fill=(200, 205, 215), outline=(60, 60, 70))
    for i, (x, y) in enumerate([(860, 380), (1070, 330), (1230, 470)]):
        d.text((x, y), "?", font=font(90, True), fill=(235, 80, 80), anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
    d.rectangle([0, 706, 1280, 720], fill=(200, 30, 40))
    img.save(f"{OUT}/zbrodnia2min_miniatura.jpg", quality=93)

def wesele():
    img = base((26, 24, 40), (34, 30, 50), (90, 60, 140), (30, 20, 60))
    d = ImageDraw.Draw(img)
    title_block(d, "WESELE", "w 2 minuty", "KTO ZGUBIŁ ZŁOTY RÓG?", (190, 130, 20))
    floor(d, (34, 30, 40), (80, 70, 90))
    # chochoł
    d.polygon([(1080, 600), (1240, 600), (1165, 300)], fill=(196, 160, 80))
    for i in range(6):
        yy = 570 - i * 45
        d.line([(1100 + i * 9, yy), (1225 - i * 9, yy - 10)], fill=(150, 116, 50), width=5)
    name(d, 1165, 270, "CHOCHOŁ", (230, 200, 120))
    hx, hy, hr = stickman(d, 930, 450, s=0.75, color=(255, 205, 140), pose=dict(la=0.6, ra=-0.6))
    name(d, hx, hy - hr - 30, "JASIEK", (255, 205, 140))
    # złoty róg spada
    x, y = 1010, 400
    d.polygon([(x - 50, y - 10), (x + 40, y - 34), (x + 50, y + 20), (x - 50, y + 10)], fill=(255, 205, 60))
    d.ellipse([x + 30, y - 40, x + 66, y + 26], fill=(240, 170, 40))
    d.text((1010, 300), "?!", font=font(70, True), fill=(235, 80, 80), anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
    d.rectangle([0, 706, 1280, 720], fill=(190, 130, 20))
    img.save(f"{OUT}/wesele2min_miniatura.jpg", quality=93)

def lalka():
    img = base((30, 22, 34), (44, 28, 44), (150, 40, 90), (60, 14, 40))
    d = ImageDraw.Draw(img)
    title_block(d, "LALKA", "w 3 minuty", "MIŁOŚĆ, KTÓRA GO ZNISZCZYŁA", (215, 45, 100), ("12 ROZDZIAŁÓW", "MOTYWY", "ZAKOŃCZENIE"))
    floor(d, (40, 30, 40), (90, 70, 90))
    hx, hy, hr = stickman(d, 920, 450, s=0.75, color=(236, 236, 244), pose=dict(la=1.3, ra=-1.6))
    name(d, hx, hy - hr - 30, "WOKULSKI", YEL)
    hx, hy, hr = stickman(d, 1170, 450, s=0.75, color=(255, 180, 220), pose=dict(la=0.3, ra=-2.4))
    name(d, hx, hy - hr - 30, "IZABELA", (255, 180, 220))
    heart(d, 1045, 250, 60)
    d.line([(1040, 195), (1058, 250), (1036, 305)], fill=(14, 12, 22), width=8)
    d.rectangle([0, 706, 1280, 720], fill=(215, 45, 100))
    img.save(f"{OUT}/lalka3min_miniatura.jpg", quality=93)

def przedwiosnie():
    img = base((20, 28, 36), (26, 36, 46), (30, 100, 140), (10, 40, 60))
    d = ImageDraw.Draw(img)
    title_block(d, "PRZEDWIOŚNIE", "w 2 minuty", "SZKLANE DOMY = KŁAMSTWO?", (30, 140, 190))
    floor(d, (26, 34, 40), (70, 90, 100))
    x, y, w, h = 1140, 600, 190, 160
    col = (150, 220, 255)
    d.rectangle([x - w / 2, y - h, x + w / 2, y], outline=col, width=7)
    d.polygon([(x - w / 2 - 18, y - h), (x + w / 2 + 18, y - h), (x, y - h - 80)], outline=col, width=7)
    d.line([(x - 30, y - h), (x + 10, y - h / 2), (x - 20, y)], fill=(255, 90, 90), width=7)
    for i in (1, 2):
        d.line([(x - w / 2 + i * w / 3, y - h), (x - w / 2 + i * w / 3, y)], fill=col, width=4)
    hx, hy, hr = stickman(d, 930, 450, s=0.75, color=(236, 236, 244), pose=dict(la=1.0, ra=-1.2))
    name(d, hx, hy - hr - 30, "CEZARY", YEL)
    d.text((1140, 250), "?", font=font(120, True), fill=(235, 80, 80), anchor="mm", stroke_width=5, stroke_fill=(10, 10, 16))
    d.rectangle([0, 706, 1280, 720], fill=(30, 140, 190))
    img.save(f"{OUT}/przedwiosnie2min_miniatura.jpg", quality=93)

if __name__ == "__main__":
    {"antygona": antygona, "pantadeusz": pantadeusz, "zbrodnia": zbrodnia, "wesele": wesele, "lalka": lalka, "przedwiosnie": przedwiosnie}[sys.argv[1]]()
