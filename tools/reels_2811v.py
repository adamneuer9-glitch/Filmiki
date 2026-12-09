#!/usr/bin/env python3
"""28.11 wieczór: @vint3dziaarzz, prawdziwe nagrania ekranu właściciela + głos Kapi (eleven_v4).
Pełny ekran nagrania (888x1920, boki rozmyte), haczyk u góry, żółte napisy po 3 słowa, wyróżnienia cen, efekty dźwiękowe.
Usage: reels_2811v.py quiz strona zamowienia   (źródła: SRC=katalog z nagraniami)"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, font

ROOT = "/home/user/Filmiki"
D = f"{ROOT}/rolki/2811v"
SFX = f"{ROOT}/rolki/sfx"
SRC = os.environ.get("SRC", "/tmp/claude-0/-home-user-Filmiki/ee26e793-17ca-545e-964e-6f6ce45050cc/scratchpad/sr")
YEL, BLK, WHITE = (255, 214, 0), (12, 12, 12), (245, 245, 245)
OX = 96          # przesunięcie x nagrania 888 px w kadrze 1080
CX = 470


def P(t, t0, d=0.2):
    return ease((t - t0) / d)


# ---------------- tło: segmenty nagrań ----------------
def build_bg(segs, out):
    """segs: lista (plik, start, koniec, prędkość, zamrożenie_s)."""
    parts = []
    for i, (f, s, e, sp, fr) in enumerate(segs):
        p = f"{D}/_seg{i}.mp4"
        vf = (f"trim=start={s}:end={e},setpts=(PTS-STARTPTS)/{sp},fps=30,split[a][b];"
              f"[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:2,eq=brightness=-0.2[bg];"
              f"[b]scale=-2:1920[fg];[bg][fg]overlay=(W-w)/2:0,tpad=stop_mode=clone:stop_duration={fr},format=yuv420p")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{SRC}/{f}", "-an", "-filter_complex", vf,
                        "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", p], check=True)
        parts.append(p)
    lst = f"{D}/_list.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
    for p in parts:
        os.remove(p)
    os.remove(lst)


class BG:
    def __init__(self, path):
        self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgb24",
                                   "-vf", "tpad=stop_mode=clone:stop_duration=30", "-"], stdout=subprocess.PIPE)

    def next(self):
        return Image.frombytes("RGB", (W, H), self.p.stdout.read(W * H * 3))


# ---------------- elementy graficzne ----------------
def shade(img, box, a=0.6):
    box = tuple(int(v) for v in box)
    reg = img.crop(box)
    m = Image.new("L", reg.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, reg.size[0] - 1, reg.size[1] - 1], radius=26, fill=255)
    img.paste(Image.blend(reg, Image.new("RGB", reg.size, (0, 0, 0)), a), box[:2], m)


def outlined(d, xy, s, size, fill, anchor="mm", stroke=7):
    d.text(xy, s, font=font(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=BLK)


def hook(d, t, a, b, y=360):
    img = d._image
    wa = font(66).getlength(a)
    shade(img, (CX - wa / 2 - 30, y - 50, CX + wa / 2 + 30, y + 48), 0.55)
    d = ImageDraw.Draw(img)
    p = P(t, 0, 0.15)
    outlined(d, (CX, y), a, int(66 * (0.85 + 0.15 * p)), WHITE)
    f = font(70); w = f.getlength(b)
    k = P(t, 0.1, 0.15)
    if k > 0:
        d.rounded_rectangle([CX - w / 2 - 24, y + 50, CX - w / 2 - 24 + (w + 48) * k, y + 150], radius=16, fill=YEL)
        if k > 0.8:
            d.text((CX, y + 100), b, font=f, fill=BLK, anchor="mm")


def captions(d, ws, t, y=1380):
    idx = [k for k, (w, a, b) in enumerate(ws) if a - 0.03 <= t]
    if not idx:
        return
    i = idx[-1]
    if t > ws[i][2] + 0.6:
        return
    s = (i // 3) * 3
    chunk = [w.strip(".,!?").upper() for w, a, b in ws[s:i + 1]]
    size, sp = 60, 18
    while True:
        f = font(size)
        sp = int(size * 0.38) + 14
        tot = sum(f.getlength(c) for c in chunk) + sp * (len(chunk) - 1)
        if tot <= 760 or size <= 36:
            break
        size -= 2
    x = CX - tot / 2
    shade(d._image, (x - 28, y - 52, x + tot + 28, y + 52), 0.6)
    d = ImageDraw.Draw(d._image)
    for j, c in enumerate(chunk):
        d.text((x, y), c, font=f, fill=YEL if s + j == i else WHITE, anchor="lm", stroke_width=7, stroke_fill=BLK)
        x += f.getlength(c) + sp


def sticker(img, t, t0, label, cx, cy, size=120, col=YEL, tcol=BLK, angle=-6):
    k = P(t, t0, 0.18)
    if k <= 0:
        return
    f = font(size); bb = f.getbbox(label)
    w, h = bb[2] - bb[0] + 70, bb[3] - bb[1] + 56
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.rounded_rectangle([0, 0, w - 1, h - 1], radius=22, fill=col + (255,), outline=BLK + (255,), width=6)
    ld.text((w // 2, h // 2 - bb[1] // 2 + 2), label, font=f, fill=tcol + (255,), anchor="mm")
    L = L.rotate(angle, expand=True, resample=Image.BICUBIC)
    sc = 1.5 - 0.5 * k
    L = L.resize((int(L.width * sc), int(L.height * sc)))
    img.paste(L, (int(cx - L.width / 2), int(cy - L.height / 2)), L)


def spotlight(img, box, k):
    """Przyciemnia wszystko poza box (współrzędne kadru) i obrysowuje go na żółto."""
    if k <= 0:
        return
    x0, y0, x1, y1 = box
    dark = Image.new("RGB", img.size, (0, 0, 0))
    mask = Image.new("L", img.size, int(150 * k))
    ImageDraw.Draw(mask).rounded_rectangle(box, radius=24, fill=0)
    img.paste(dark, (0, 0), mask)
    ImageDraw.Draw(img).rounded_rectangle(box, radius=24, outline=YEL, width=int(10 * k) + 1)


def blur_box(img, box, label=None):
    reg = img.crop(box).filter(ImageFilter.GaussianBlur(22))
    img.paste(reg, box[:2])
    if label:
        d = ImageDraw.Draw(img)
        cx, cy = (box[0] + box[2]) // 2, (box[1] + box[3]) // 2
        d.rounded_rectangle([cx - 150, cy - 45, cx + 150, cy + 45], radius=16, fill=YEL)
        d.text((cx, cy), label, font=font(58), fill=BLK, anchor="mm")


def src_box(x0, y0, x1, y1):
    return (x0 + OX, y0, x1 + OX, y1)


# ---------------- miks ----------------
def finish(name, dur, draw, voice, out, sfx):
    bgpath = f"{D}/_bg_{name}.mp4"
    tmp = f"{D}/_tmp_{name}.mp4"
    anim.render(dur, draw, voice, tmp, tail=0.5)
    ins = ["-i", tmp, "-stream_loop", "-1", "-i", f"{ROOT}/rolki/muzyka/bounce_vinted.mp3"]
    fl = ["[1:a]volume=-21dB,atrim=0:%.2f,afade=t=out:st=%.2f:d=1[m]" % (dur + 0.5, dur - 0.7)]
    mix = ["[0:a]", "[m]"]
    for k, (f, at, vol) in enumerate(sfx):
        ins += ["-i", f"{SFX}/{f}.wav"]
        fl.append(f"[{k + 2}:a]volume={vol}dB,adelay={int(at * 1000)}|{int(at * 1000)}[s{k}]")
        mix.append(f"[s{k}]")
    fl.append("".join(mix) + f"amix=inputs={len(mix)}:duration=first:normalize=0,alimiter=limit=0.95[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{D}/{out}"], check=True)
    os.remove(tmp)
    if os.path.exists(bgpath):
        os.remove(bgpath)


def words(path, fix):
    ws = [(w, float(a), float(b)) for w, a, b in anim.words(path)]
    out = [(fix.get(w.strip(".,!?").lower(), w), a, b) for w, a, b in ws]
    return [x for x in out if x[0]]


# =============== 1. QUIZ: za ile kupiłem jeansy JPG ===============
def quiz(v="2"):
    """v1: pierwsza wersja (18 s); v2: krótsza, tekst w stylu właściciela."""
    if v == "1":
        voice, out, sp = f"{D}/a_quiz.mp3", "Q1_zgadnij_cene_JPG.mp4", 0.75
        T3, T2, T1, T72, T78, TQ = 8.48, 9.12, 10.24, 11.08, 12.76, 15.6
    else:
        voice, out, sp = f"{D}/a2_quiz.mp3", "Q1_zgadnij_cene_JPG_v2.mp4", 1.0
        T3, T2, T1, T72, T78, TQ = 6.02, 6.56, 7.36, 8.22, None, 9.80
    ws = words(voice, {"vintage": "Vinted", "jeans": "Jeansy", "piście": "Piszcie", "do": "Dobra", "gra": ""})
    dur = ws[-1][2] + 0.4
    bgp = f"{D}/_bg_quiz.mp4"
    build_bg([("jpg.mp4", 3.5, 9.3, sp, 0.0),        # zdjęcia + metka
              ("jpg.mp4", 3.6, 3.65, 1.0, T72 - 7.75),  # stop-klatka na odliczanie
              ("jpg.mp4", 7.5, 7.6, 1.0, 10.0)], bgp)   # ogłoszenie z ceną po odsłonięciu
    bg = BG(bgp)
    price_area = src_box(0, 1515, 888, 1680)

    def draw(t, r):
        img = bg.next()
        if t < T72:
            blur_box(img, price_area, "??? zł")
        d = ImageDraw.Draw(img)
        if T3 - 0.1 <= t < T72:   # odliczanie
            img.paste(Image.blend(img, Image.new("RGB", img.size, (0, 0, 0)), 0.45))
            d = ImageDraw.Draw(img)
            n = "3" if t < T2 else ("2" if t < T1 else "1")
            t0 = T3 if n == "3" else (T2 if n == "2" else T1)
            outlined(d, (CX, 820), n, int(420 * (1.3 - 0.3 * P(t, t0, 0.15))), YEL, stroke=12)
        if t >= T72:
            spotlight(img, src_box(10, 1525, 640, 1625), P(t, T72, 0.2))
            d = ImageDraw.Draw(img)
            sticker(img, t, T72, "72 zł", CX, 760, 150)
            if T78 and t >= T78:
                sticker(img, t, T78, "z ochroną: 78 zł", CX, 1000, 52, WHITE, BLK, 4)
        d = ImageDraw.Draw(img)
        if t < T3 - 0.1:
            hook(d, t, "ZA ILE TO", "KUPIŁEM?")
        elif t >= TQ:
            hook(d, t - TQ, "DOBRA CENA", "CZY PRZEPŁACIŁEM?")
        if not (T3 - 0.1 <= t < T72):
            captions(d, ws, t)
        return img
    sfx = [("whoosh", 0.0, -4), ("tick", T3, -2), ("tick", T2, -2), ("tick", T1, -2), ("ding", T72, -3), ("whoosh", TQ - 0.15, -8)]
    if T78:
        sfx.append(("pop", T78, -6))
    finish("quiz", dur, draw, voice, out, sfx)
    bg.p.kill()


# =============== 2. STRONA GŁÓWNA: napisz VINTED ===============
def strona(v="2"):
    """v1: pierwsza wersja; v2: krótsza, tekst w stylu właściciela (bez planszy 'to nie przypadek')."""
    if v == "1":
        voice, out, a0 = f"{D}/b_strona.mp3", "Q2_strona_glowna_napisz_VINTED.mp4", 2.5
        TP, TN, TC, TX, TW, TV = 2.46, 5.06, 7.16, 9.14, 10.42, 14.42
    elif v == "2":
        voice, out, a0 = f"{D}/b2_strona.mp3", "Q2_strona_glowna_napisz_VINTED_v2.mp4", 3.0
        TP, TN, TC, TX, TW, TV = 3.18, 5.04, 6.98, 8.78, 8.78, 11.72
    else:   # v3: końcówka "Napisz VINTED, a wyślę ci poradnik"
        voice, out, a0 = f"{D}/b3_strona.mp3", "Q2_strona_glowna_napisz_VINTED_v3.mp4", 3.0
        TP, TN, TC, TX, TW, TV = 3.16, 5.04, 7.00, 8.84, 8.84, 11.84
    TPOR = 13.38 if v == "3" else None
    ws = words(voice, {"vintet": "Vinted", "wintet": "Vinted", "kanada": "Canada", "polaralf": "Polo Ralph", "strona": "stronę" if v == "3" else "strona", "wyśle": "wyślę"})
    dur = ws[-1][2] + 0.5
    bgp = f"{D}/_bg_strona.mp4"
    build_bg([("home1.mp4", 0.0, a0, 1.0, 0.0),             # przewijanie
              ("home1.mp4", 3.0, 3.5, 1.0, TN - a0 - 0.5),   # Polo 25 zł (stop)
              ("home1.mp4", 10.1, 10.6, 1.0, TC - TN - 0.5),  # North Face 45 zł  5.06 - 7.16
              ("portfel_home3.mp4", 6.3, 6.8, 1.0, TX - TC - 0.5),  # Canada Goose 60 zł 7.16 - 9.14
              ("portfel_home3.mp4", 7.0, 10.3, 1.0, 0.0),   # b-roll
              ("home1.mp4", 4.0, 9.8, 1.0, 0.0),
              ("home1.mp4", 11.0, 12.8, 1.0, 5.0)], bgp)
    bg = BG(bgp)
    hl = [(TP + 0.05, src_box(452, 200, 872, 945), "25 zł"),
          (TN + 0.5, src_box(452, 280, 872, 1060), "45 zł"),
          (TC + 0.5, src_box(452, 160, 872, 650), "60 zł")]

    def draw(t, r):
        img = bg.next()
        for k, (t0, box, lab) in enumerate(hl):
            t1 = hl[k + 1][0] - 0.5 if k + 1 < len(hl) else TX
            if t0 <= t < t1:
                spotlight(img, box, P(t, t0, 0.2))
                sticker(img, t, t0 + 0.1, lab, 330, box[3] - 120 if box[3] > 800 else box[3] + 130, 120)
        d = ImageDraw.Draw(img)
        if t < TP:
            hook(d, t, "MOJA STRONA", "GŁÓWNA NA VINTED")
        elif TX <= t < TW:
            hook(d, t - TX, "TO NIE JEST", "PRZYPADEK")
        elif TW <= t < TV:
            hook(d, t - TW, "STRONĘ GŁÓWNĄ", "DA SIĘ WYTRENOWAĆ")
        elif t >= TV:
            img.paste(Image.blend(img, Image.new("RGB", img.size, (0, 0, 0)), 0.35))
            d = ImageDraw.Draw(img)
            k = P(t, TV, 0.2)
            d.rounded_rectangle([CX - 330, 640, CX - 330 + 660 * k, 860], radius=36, fill=WHITE)
            if k > 0.8:
                d.text((CX - 290, 700), "Napisz komentarz", font=font(34, True), fill=(120, 120, 120), anchor="lm")
                d.text((CX - 290, 790), "VINTED", font=font(96), fill=BLK, anchor="lm")
            hook(d, t - TV, "NAPISZ", "„VINTED”", y=420)
            if TPOR and t >= TPOR:
                sticker(img, t, TPOR, "= PORADNIK", CX, 1010, 84)
        captions(d, ws, t)
        return img
    sfx = [("whoosh", 0.0, -4), ("ding", TP + 0.1, -6), ("ding", TN + 0.6, -6), ("ding", TC + 0.6, -6), ("whoosh", TX - 0.1, -8), ("pop", TV, -4)]
    if TPOR:
        sfx.append(("ding", TPOR, -6))
    finish("strona", dur, draw, voice, out, sfx)
    bg.p.kill()


# =============== 3. ZAMÓWIENIA W DRODZE ===============
def zamowienia():
    voice = f"{D}/c_zamowienia.mp3"
    ws = words(voice, {"wintet": "Vinted", "ralf": "Ralph", "loren": "Lauren,", "kurt": "kurtka", "katoun": "Tunn.", "zimmerman": "Zimmermann,"})
    dur = ws[-1][2] + 0.5
    bgp = f"{D}/_bg_zam.mp4"
    build_bg([("kupione.mp4", 0.0, 8.8, 0.8, 0.0),     # lista zamówień (0 - 11 s)
              ("kupione.mp4", 10.8, 12.7, 0.8, 3.0)], bgp)   # Ralph Lauren XXS 20 zł
    bg = BG(bgp)
    chips = [(2.26, "RALPH LAUREN", "44,70 zł"), (3.24, "LACOSTE", "53,75 zł"), (3.98, "JEAN PAUL GAULTIER", "96,59 zł"),
             (4.98, "ZIMMERMANN", "63,56 zł"), (5.78, "KURTKA TUNN", "129,14 zł")]
    TW, TS, TC = 6.94, 8.54, 11.10

    def draw(t, r):
        img = bg.next()
        d = ImageDraw.Draw(img)
        if t < 2.2:
            hook(d, t, "TYLE MAM", "ZAMÓWIEŃ W DRODZE")
        for k, (t0, a, b) in enumerate(chips):
            if t0 <= t < TW + 1.5:
                p = P(t, t0, 0.18)
                y = 300 + k * 118
                x0 = 60 - int((1 - p) * 500)
                f = font(40); w = f.getlength(a) + font(44).getlength(b) + 70
                d.rounded_rectangle([x0, y, x0 + w, y + 96], radius=20, fill=BLK, outline=YEL, width=4)
                d.text((x0 + 24, y + 48), a, font=f, fill=WHITE, anchor="lm")
                d.text((x0 + 24 + f.getlength(a) + 22, y + 48), b, font=font(44), fill=YEL, anchor="lm")
        if TW <= t < TS + 0.3:
            sticker(img, t, TW, "większość < 100 zł", CX, 1000, 66)
        elif TS + 0.3 <= t < TC:
            sticker(img, t, TS + 0.3, "Szwecja + Finlandia", CX, 1000, 62, WHITE, BLK, 4)
        d = ImageDraw.Draw(img)
        if t >= TC:
            hook(d, t - TC, "ZA ILE TO", "SPRZEDAM?")
        captions(d, ws, t)
        return img
    sfx = [("whoosh", 0.0, -4)] + [("pop", c[0], -8) for c in chips] + [("ding", TW, -7), ("whoosh", TC - 0.1, -8)]
    finish("zam", dur, draw, voice, "Q3_zamowienia_w_drodze.mp4", sfx)
    bg.p.kill()


if __name__ == "__main__":
    for n in sys.argv[1:]:
        f, _, v = n.partition(":")
        globals()[f](v) if v else globals()[f]()
