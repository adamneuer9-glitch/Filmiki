#!/usr/bin/env python3
"""Miniatury YouTube 1280x720 z prawdziwych ekranów (blokada konta, błąd wypłaty, weryfikacja). 3 warianty do testu A/B.
Usage: yt_thumb.py   (SRC_VIDEO = nagranie blokady, KYC_PNG = zanonimizowany screen z grupy)"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
sys.path.insert(0, os.path.dirname(__file__))
from reels_2811v import font

S = "/tmp/claude-0/-home-user-Filmiki/ee26e793-17ca-545e-964e-6f6ce45050cc/scratchpad"
OUT = "/home/user/Filmiki/rolki/yt"
W, H = 1280, 720
YEL, RED, WHITE, BLK = (255, 214, 0), (232, 36, 48), (255, 255, 255), (8, 8, 10)


def load():
    blk = Image.open(f"{S}/th/blok_1.0.png").convert("RGB")
    err = Image.open(f"{S}/th/blok_10.8.png").convert("RGB")
    kyc = Image.open(f"{S}/screeny/s3_fb_kyc_prog_platnosci.png").convert("RGB")
    c_blk = blk.crop((0, 400, 576, 740))                      # „Twoje konto jest zablokowane” + treść
    c_err = err.crop((0, 430, 576, 760))                      # „Dostępne środki 2776,41 zł” + „Błąd… not eligible to payout”
    reg = c_err.crop((0, 0, 576, 60)); c_err.paste(reg.filter(ImageFilter.GaussianBlur(0)), (0, 0))
    c_kyc = kyc.crop((0, 1430, 585, 1820))                    # „Potwierdź swoją tożsamość… wypłata zawieszona”
    return c_blk, c_err, c_kyc


def bg_radial(c_in, c_out):
    img = Image.new("RGB", (W, H), c_out)
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    for i in range(60):
        r = 900 - i * 14
        d.ellipse([880 - r, 360 - r * 0.8, 880 + r, 360 + r * 0.8], fill=int(255 * (i / 60) ** 1.6))
    img.paste(Image.new("RGB", (W, H), c_in), (0, 0), m.filter(ImageFilter.GaussianBlur(40)))
    return img


def card(img, src, cx, cy, w, angle, outline=RED, label=None, label_col=RED):
    h = int(src.height * w / src.width)
    c = src.resize((w, h), Image.LANCZOS).convert("RGBA")
    pad = 14
    L = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(L).rounded_rectangle([0, 0, w + 2 * pad - 1, h + 2 * pad - 1], radius=26, fill=outline + (255,))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=18, fill=255)
    L.paste(c, (pad, pad), m)
    if label:
        f = font(44)
        tw = f.getlength(label)
        tag = Image.new("RGBA", (int(tw + 44), 70), (0, 0, 0, 0))
        ImageDraw.Draw(tag).rounded_rectangle([0, 0, tag.width - 1, 69], radius=16, fill=label_col + (255,))
        ImageDraw.Draw(tag).text((tag.width // 2, 35), label, font=f, fill=WHITE if label_col != YEL else BLK, anchor="mm")
        big = Image.new("RGBA", (L.width + 40, L.height + 50), (0, 0, 0, 0))
        big.paste(L, (20, 40), L)
        big.paste(tag, (0, 0), tag)
        L = big
    L = L.rotate(angle, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", L.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 200), (0, 0), L.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    x, y = int(cx - L.width / 2), int(cy - L.height / 2)
    img.paste(sh, (x + 14, y + 22), sh)
    img.paste(L, (x, y), L)


def text(img, xy, s, size, fill, stroke=10, anchor="lm", glow=None):
    if glow:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).text(xy, s, font=font(size), fill=glow + (255,), anchor=anchor, stroke_width=stroke + 14, stroke_fill=glow + (255,))
        g = g.filter(ImageFilter.GaussianBlur(22))
        img.paste(g, (0, 0), g)
    ImageDraw.Draw(img).text(xy, s, font=font(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=BLK)


def pill(img, x, y, s, size, bg, fg=WHITE, anchor_left=True):
    f = font(size); w = f.getlength(s) + 2 * int(size * 0.55); h = int(size * 1.55)
    d = ImageDraw.Draw(img)
    x0 = x if anchor_left else x - w / 2
    d.rounded_rectangle([x0, y, x0 + w, y + h], radius=h // 2 - 4, fill=bg)
    d.text((x0 + w / 2, y + h / 2), s, font=f, fill=fg, anchor="mm")
    return x0 + w


def vignette(img, a=0.55):
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    for i in range(30):
        d.rectangle([i * 10, i * 7, W - i * 10, H - i * 7], outline=int(255 * a * (1 - i / 30)), width=12)
    m = m.filter(ImageFilter.GaussianBlur(30))
    img.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), m)


# ---------- A: „VINTED CIĘ ZABLOKOWAŁ?” + 3 prawdziwe ekrany ----------
def var_a(c_blk, c_err, c_kyc):
    img = bg_radial((120, 12, 18), (10, 6, 8))
    card(img, c_kyc, 1065, 545, 370, -5, outline=(255, 150, 30), label="WERYFIKACJA", label_col=(255, 150, 30))
    card(img, c_err, 1090, 175, 360, 6, outline=RED, label="KASA", label_col=RED)
    card(img, c_blk, 1000, 365, 420, -2, outline=WHITE, label="BAN", label_col=RED)
    vignette(img, 0.35)
    text(img, (48, 150), "VINTED CIĘ", 92, WHITE)
    text(img, (48, 262), "ZABLOKOWAŁ?", 92, YEL, glow=(120, 70, 0))
    pill(img, 52, 345, "BAN · KASA · SKARBÓWKA", 36, RED)
    text(img, (52, 545), "CO ROBIĆ", 80, WHITE)
    text(img, (52, 635), "KROK PO KROKU", 60, YEL)
    return img


# ---------- B: lista problemów z ptaszkami + duży ekran blokady ----------
def var_b(c_blk, c_err, c_kyc):
    img = bg_radial((26, 30, 46), (6, 6, 10))
    card(img, c_blk, 1000, 400, 470, 4, outline=RED)
    vignette(img, 0.3)
    text(img, (50, 120), "PROBLEMY NA VINTED?", 66, WHITE, stroke=8)
    rows = [("BAN NA KONTO", RED), ("ZABLOKOWANA KASA", RED), ("SKARBÓWKA / DAC7", RED)]
    d = ImageDraw.Draw(img)
    for i, (lab, c) in enumerate(rows):
        y = 205 + i * 112
        d.rounded_rectangle([50, y, 690, y + 92], radius=20, fill=(14, 14, 18), outline=c, width=5)
        d.ellipse([70, y + 16, 130, y + 76], fill=c)
        d.line([(86, y + 32), (114, y + 60)], fill=WHITE, width=9); d.line([(86, y + 60), (114, y + 32)], fill=WHITE, width=9)
        d.text((150, y + 46), lab, font=font(46), fill=WHITE, anchor="lm")
    pill(img, 50, 560, "TAK TO NAPRAWISZ", 50, YEL, BLK)
    return img


# ---------- C: wielki ekran blokady + czerwona pieczęć ----------
def var_c(c_blk, c_err, c_kyc):
    img = bg_radial((90, 10, 14), (8, 4, 6))
    card(img, c_blk, 400, 360, 680, -2, outline=(40, 40, 46))
    st = Image.new("RGBA", (720, 170), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([6, 6, 713, 163], radius=20, outline=RED + (255,), width=14)
    sd.text((360, 86), "ZABLOKOWANE", font=font(80), fill=RED + (255,), anchor="mm")
    st = st.rotate(12, expand=True, resample=Image.BICUBIC)
    img.paste(st, (60, 380), st)
    vignette(img, 0.35)
    text(img, (1240, 190), "I CO", 120, WHITE, anchor="rm")
    text(img, (1240, 320), "TERAZ?", 124, YEL, anchor="rm", glow=(120, 70, 0))
    pill(img, 1230, 440, "BAN · KASA · DAC7", 38, RED, anchor_left=False) if False else None
    d = ImageDraw.Draw(img)
    f = font(38); s = "BAN · KASA · DAC7"; w = f.getlength(s) + 44
    d.rounded_rectangle([1230 - w, 430, 1230, 490], radius=28, fill=RED)
    d.text((1230 - w / 2, 460), s, font=f, fill=WHITE, anchor="mm")
    return img


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    cs = load()
    for n, fn in (("A", var_a), ("B", var_b), ("C", var_c)):
        fn(*cs).save(f"{OUT}/YT1_miniatura_{n}.jpg", quality=93)
    print("ok")
