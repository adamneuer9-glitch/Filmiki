#!/usr/bin/env python3
"""Karuzele IG/FB 1080x1350 (5 slajdów) z danych rolek (lektury_dane).
Użycie: ig_karuzela.py <lektura> [...]  -> rolki/karuzele/<lektura>_1..5.jpg"""
import sys, os
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from anim import font
from lektury_d import scene_fn
from lektury_dane import REELS, PRIMARY

OUT = "/home/user/Filmiki/rolki/karuzele"
YEL, WH, GR, RED, DARK = (255, 214, 70), (240, 240, 248), (170, 166, 200), (255, 100, 100), (14, 12, 22)
W, H = 1080, 1350


def bg():
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H
        d.line([(0, y), (W, y)], fill=(int(26 + 10 * k), int(22 + 8 * k), int(40 + 14 * k)))
    return im


def wrap(d, s, f, maxw):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw or not cur:
            cur = t
        else:
            out.append(cur)
            cur = w
    return out + [cur]


def frame(d, i, n, title):
    d.rounded_rectangle([60, 56, 60 + d.textlength("LEKTURY W MINUTĘ", font=font(30, True)) + 30, 104], radius=10, fill=YEL)
    d.text((75, 62), "LEKTURY W MINUTĘ", font=font(30, True), fill=DARK)
    d.text((W - 60, 80), f"{i}/{n}", font=font(34, True), fill=GR, anchor="rm")
    d.text((W / 2, H - 60), title + "  ·  @lekturywminute_", font=font(28), fill=GR, anchor="mm")
    if i < n:
        d.text((W - 60, H - 60), "→", font=font(56, True), fill=YEL, anchor="rm")


def cap(s):
    s = s.strip()
    return s[:1].upper() + s[1:]


def notes(keys):
    return [cap(sc["n"]) for w, n, sc in keys if sc.get("n")]


def scene_img(sc, box=(40, 560, 920, 1290), size=(760, 628)):
    lay = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    sc = {k: v for k, v in sc.items() if k in ("p", "o", "o2")}
    scene_fn(sc)(ImageDraw.Draw(lay), 1.0, 0.0)
    return lay.crop(box).resize(size)


def list_slide(i, n, title, head, items, numbered=True):
    im = bg()
    d = ImageDraw.Draw(im)
    frame(d, i, n, title)
    d.text((60, 170), head, font=font(76, True), fill=YEL)
    y = 300
    f = font(46)
    for k, it in enumerate(items):
        ls = wrap(d, it, f, 820)
        if y + 62 * len(ls) > H - 140:
            break
        d.rounded_rectangle([60, y + 2, 120, y + 62], radius=14, fill=YEL if numbered else (52, 48, 74))
        d.text((90, y + 32), str(k + 1) if numbered else "•", font=font(38, True), fill=DARK if numbered else YEL, anchor="mm")
        for j, l in enumerate(ls):
            d.text((150, y + 8 + j * 60), l, font=f, fill=WH)
        y += 62 * len(ls) + 42
    return im


def make(base):
    os.makedirs(OUT, exist_ok=True)
    r1, r2, r3 = REELS[base], REELS[base + "2"], REELS[base + "3"]
    title = r1[0].split(" · ")[0]
    exam = "SPRAWDZIAN" if base in PRIMARY else "MATURĘ"
    N = 5
    sl = []
    # 1: okładka
    im = bg()
    d = ImageDraw.Draw(im)
    frame(d, 1, N, title)
    f = 120
    while d.textlength(title, font=font(f, True)) > 960 and f > 50:
        f -= 6
    d.text((W / 2, 230), title, font=font(f, True), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=(10, 10, 16))
    d.text((W / 2, 230 + f * 0.85), "streszczenie w 5 slajdach", font=font(48), fill=WH, anchor="mm")
    hook = " ".join(r1[1][0][2]["h"])
    for j, l in enumerate(wrap(d, hook, font(64, True), 940)):
        d.text((W / 2, 470 + j * 78), l, font=font(64, True), fill=RED if j else WH, anchor="mm", stroke_width=4, stroke_fill=(10, 10, 16))
    sc = scene_img(r1[1][0][2], size=(700, 580))
    im.paste(sc, (190, 650), sc)
    d.rounded_rectangle([W / 2 - 300, 1180, W / 2 + 300, 1250], radius=35, fill=YEL)
    d.text((W / 2, 1215), "ZAPISZ NA " + exam + "  →", font=font(36, True), fill=DARK, anchor="mm")
    sl.append(im)
    # 2: fabuła
    sl.append(list_slide(2, N, title, "FABUŁA", notes(r1[1])))
    # 3: motywy
    items, keys = [], r2[1]
    for k, (w, n, sc) in enumerate(keys):
        if "num" in sc:
            nx = keys[k + 1][2].get("n") if k + 1 < len(keys) and "num" not in keys[k + 1][2] and "mat" not in keys[k + 1][2] else None
            items.append(sc["num"][1].capitalize() + (": " + nx if nx else ""))
    if len(items) < 2:
        items = notes(r2[1])
        head = r2[0].split(" · ")[1].upper()
    else:
        head = "3 MOTYWY"
    sl.append(list_slide(3, N, title, head, items))
    # 4: zakończenie
    sl.append(list_slide(4, N, title, "ZAKOŃCZENIE", notes(r3[1])))
    # 5: zapamiętaj
    im = bg()
    d = ImageDraw.Draw(im)
    frame(d, 5, N, title)
    d.text((W / 2, 220), "NA " + exam + " ZAPAMIĘTAJ", font=font(64, True), fill=YEL, anchor="mm")
    y = 340
    for r in (r1, r2, r3):
        m = [sc for w, n, sc in r[1] if "mat" in sc][0]["mat"][1]
        txt = " ".join(m).upper()
        d.rounded_rectangle([80, y, W - 80, y + 190], radius=30, fill=(34, 30, 52), outline=YEL, width=5)
        ff = 64
        while d.textlength(txt, font=font(ff, True)) > 840 and ff > 34:
            ff -= 2
        d.text((W / 2, y + 95), txt, font=font(ff, True), fill=WH, anchor="mm")
        y += 230
    d.text((W / 2, 1090), "Zapisz post, żeby mieć go przed " + ("sprawdzianem" if base in PRIMARY else "maturą"), font=font(40), fill=WH, anchor="mm")
    d.text((W / 2, 1160), "Pełne streszczenie: YouTube @LekturyWminute", font=font(36), fill=GR, anchor="mm")
    sl.append(im)
    for i, s in enumerate(sl):
        s.save(f"{OUT}/{base}_{i + 1}.jpg", quality=92)


if __name__ == "__main__":
    for b in sys.argv[1:]:
        make(b)
