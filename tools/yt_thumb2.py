#!/usr/bin/env python3
"""Miniatury YT w stylu starych hitów kanału: zdjęcie/ilustracja w tle, wąski gruby napis (Inter Black ściśnięty w poziomie),
żółto-białe linie z czarnym obrysem, czerwona wstęga „PILNE!”, strzałka. Usage: yt_thumb2.py tlo.png out.jpg"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
BLACK_F = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
ANTON = "/home/user/Filmiki/tools/fonts/Anton-PL.ttf"   # Anton (OFL) z polskimi znakami, scalony z @fontsource
W, H = 1280, 720
YEL, RED, WHITE, BLK = (255, 221, 0), (230, 30, 40), (255, 255, 255), (0, 0, 0)


def cond_text(img, x, y, s, size, fill, squeeze=1.0, stroke=9, anchor="l", maxw=760, fontfile=ANTON):
    """Napis „condensed”: rysuje Inter Black i ściska w poziomie, z grubym obrysem i cieniem."""
    while size > 40:
        f = ImageFont.truetype(fontfile, size)
        bb = f.getbbox(s, stroke_width=stroke)
        if (bb[2] - bb[0] + 20) * squeeze <= maxw:
            break
        size -= 4
    f = ImageFont.truetype(fontfile, size)
    bb = f.getbbox(s, stroke_width=stroke)
    w, h = bb[2] - bb[0] + 20, bb[3] - bb[1] + 20
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(L).text((10 - bb[0], 10 - bb[1]), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=BLK)
    L = L.resize((int(w * squeeze), h), Image.LANCZOS)
    sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 220), (0, 0), L.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    xx = x if anchor == "l" else x - L.width // 2
    img.paste(sh, (xx + 8, y + 10), sh)
    img.paste(L, (xx, y), L)
    return L.width


def ribbon(img, s):
    R = Image.new("RGBA", (420, 80), (0, 0, 0, 0))
    d = ImageDraw.Draw(R)
    d.rectangle([0, 0, 419, 79], fill=RED + (255,))
    f = ImageFont.truetype(ANTON, 54)
    d.text((210, 40), s, font=f, fill=WHITE, anchor="mm")
    R = R.rotate(-35, expand=True, resample=Image.BICUBIC)
    img.paste(R, (W - R.width + 60, -60), R)


def arrow(img, p0, p1, col=YEL, w=26):
    import math
    d = ImageDraw.Draw(img)
    d.line([p0, p1], fill=BLK, width=w + 12); d.line([p0, p1], fill=col, width=w)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    pts = [(p1[0] + 34 * math.cos(a), p1[1] + 34 * math.sin(a)),
           (p1[0] + 46 * math.cos(a + 2.4), p1[1] + 46 * math.sin(a + 2.4)),
           (p1[0] + 46 * math.cos(a - 2.4), p1[1] + 46 * math.sin(a - 2.4))]
    d.polygon(pts, fill=col, outline=BLK, width=6)


def make(bg_path, out, line1, line2, line3, tag="PILNE!"):
    bg = Image.open(bg_path).convert("RGB")
    s = max(W / bg.width, H / bg.height)
    bg = bg.resize((int(bg.width * s), int(bg.height * s)), Image.LANCZOS)
    x0 = (bg.width - W) // 2; y0 = (bg.height - H) // 2
    img = bg.crop((x0, y0, x0 + W, y0 + H))
    g = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(g)
    for i in range(W // 2):
        gd.line([(i, 0), (i, H)], fill=int(190 * (1 - i / (W / 2)) ** 1.3))
    img.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), g)
    img = img.convert("RGBA")
    cond_text(img, 30, 30, line1, 150, WHITE)
    cond_text(img, 30, 200, line2, 170, YEL)
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(ANTON, 110)
    bb = f.getbbox(line3); w = int(bb[2] - bb[0]) + 70
    d.rectangle([24, 455, 24 + w, 620], fill=RED + (255,), outline=BLK, width=8)
    cond_text(img, 54, 462, line3, 110, WHITE, stroke=6)
    ribbon(img, tag)
    img.convert("RGB").save(out, quality=94)


if __name__ == "__main__":
    make(sys.argv[1], sys.argv[2], *sys.argv[3:6])
