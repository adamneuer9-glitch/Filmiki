"""'X vs Y' comparison reels: two cute round characters in one night scene,
meters/counters that change, stacking thought bubbles, punchline at the end, loop back.
All content kept inside TikTok safe zone (x 60..860, y 280..1500)."""
import math
from PIL import Image, ImageDraw, ImageFilter
import anim
from anim import W, H, ease, font

NAVY1, NAVY2 = (30, 30, 58), (14, 14, 30)
WALL = (38, 38, 70)
FLOOR = (44, 40, 78)
YEL = (255, 200, 60)
WHITE = (240, 240, 248)
RED = (235, 80, 80)
GREEN = (90, 210, 130)
LX, RX = 235, 665  # character centers (right one stays left of TikTok buttons)


def room(window=True, lamp=False):
    bg = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(bg)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(a * (1 - t) + b * t) for a, b in zip(NAVY1, NAVY2)))
    # floor
    d.ellipse([-200, 1330, W - 120, 1560], fill=FLOOR)
    if window:
        wx, wy, ww, wh = 330, 300, 300, 330
        d.rectangle([wx, wy, wx + ww, wy + wh], fill=(20, 22, 48), outline=(70, 70, 110), width=10)
        d.line([(wx + ww // 2, wy), (wx + ww // 2, wy + wh)], fill=(70, 70, 110), width=8)
        d.line([(wx, wy + wh // 2), (wx + ww, wy + wh // 2)], fill=(70, 70, 110), width=8)
        for k, (sx, sy) in enumerate([(380, 340), (560, 360), (430, 420), (600, 470), (360, 500)]):
            d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(230, 230, 255))
        d.ellipse([520, 350, 580, 410], fill=(245, 240, 210))
        d.ellipse([540, 340, 595, 400], fill=(20, 22, 48))
        for bx, bh in [(345, 90), (395, 140), (450, 70), (505, 160), (565, 110)]:
            d.rectangle([bx, wy + wh - bh, bx + 45, wy + wh - 5], fill=(28, 30, 58))
            for yy in range(wy + wh - bh + 15, wy + wh - 15, 28):
                d.rectangle([bx + 12, yy, bx + 18, yy + 8], fill=(240, 200, 90))
        d.rectangle([wx - 40, wy - 25, wx + ww + 40, wy - 10], fill=(80, 80, 120))
    return bg


def label(d, x, y, s, col=WHITE, size=40):
    f = font(size)
    s2 = " ".join(s)  # letter spacing look
    while d.textlength(s2, font=f) > 360 and size > 24:
        size -= 2
        f = font(size)
    d.text((x, y), s2, font=f, fill=col, anchor="mm")


def blob(img, x, y, face="neutral", body=(150, 150, 205), skin=(225, 225, 245), s=1.0, bob=0.0, tilt=0.0):
    """Round head on a rounded body. y = bottom of body."""
    d = ImageDraw.Draw(img)
    y = y + bob
    bw, bh, hr = 150 * s, 190 * s, 82 * s
    d.rounded_rectangle([x - bw / 2, y - bh, x + bw / 2, y], radius=int(70 * s), fill=body)
    hx, hy = x + tilt * 20, y - bh - hr * 0.8
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=skin)
    e = 26 * s
    ink = (40, 40, 70)
    if face in ("sleep", "chill"):
        for sx in (-1, 1):
            d.arc([hx + sx * e - 16 * s, hy - 12 * s, hx + sx * e + 16 * s, hy + 10 * s], 200, 340, fill=ink, width=int(6 * s))
    else:
        big = face in ("shock", "worried")
        r = (12 if big else 9) * s
        for sx in (-1, 1):
            d.ellipse([hx + sx * e - r, hy - 8 * s - r, hx + sx * e + r, hy - 8 * s + r], fill=ink)
            d.ellipse([hx + sx * e - r * 0.35 + 3, hy - 8 * s - r * 0.7, hx + sx * e + r * 0.25 + 3, hy - 8 * s - r * 0.1], fill=(255, 255, 255))
    if face == "worried":
        for sx in (-1, 1):
            d.line([(hx + sx * (e - 14 * s), hy - 30 * s), (hx + sx * (e + 14 * s), hy - 40 * s)], fill=ink, width=int(5 * s))
        pts = [(hx - 22 * s + k * 11 * s, hy + 30 * s + (6 * s if k % 2 else 0)) for k in range(5)]
        d.line(pts, fill=ink, width=int(5 * s))
    elif face in ("happy", "chill"):
        d.arc([hx - 26 * s, hy + 6 * s, hx + 26 * s, hy + 40 * s], 20, 160, fill=ink, width=int(6 * s))
    elif face == "sad":
        d.arc([hx - 22 * s, hy + 28 * s, hx + 22 * s, hy + 52 * s], 200, 340, fill=ink, width=int(6 * s))
        d.ellipse([hx + e - 6, hy + 4, hx + e + 6, hy + 22], fill=(120, 170, 255))
    elif face == "shock":
        d.ellipse([hx - 12 * s, hy + 22 * s, hx + 12 * s, hy + 46 * s], fill=ink)
    elif face == "smug":
        d.arc([hx - 10 * s, hy + 10 * s, hx + 30 * s, hy + 38 * s], 20, 150, fill=ink, width=int(6 * s))
    else:
        d.line([(hx - 18 * s, hy + 32 * s), (hx + 18 * s, hy + 32 * s)], fill=ink, width=int(6 * s))
    return hx, hy, hr


def bubble_stack(img, x, y_bottom, items, t, t0, every=0.42, size=36, maxw=360):
    """Cloud-like bubbles stacking upwards, one every `every` s from t0."""
    d = ImageDraw.Draw(img)
    f = font(size, bold=True)
    n = int((t - t0) / every) + 1 if t >= t0 else 0
    n = min(n, len(items))
    y = y_bottom
    for k in range(n):
        s = items[k]
        tw = min(maxw, d.textlength(s, font=f))
        p = ease((t - t0 - k * every) / 0.15)
        w2, h2 = (tw / 2 + 30) * p, 34 * p
        cx = x + (12 if k % 2 else -12)
        d.rounded_rectangle([cx - w2, y - h2 * 2, cx + w2, y], radius=int(h2), fill=(250, 250, 252))
        if p > 0.8:
            d.text((cx, y - h2), s, font=f, fill=(25, 25, 40), anchor="mm")
        y -= 76
    if n:
        d.ellipse([x - 10, y_bottom + 10, x + 10, y_bottom + 30], fill=(250, 250, 252))
        d.ellipse([x - 5, y_bottom + 40, x + 5, y_bottom + 50], fill=(250, 250, 252))


def money(d, x, y, val, col=WHITE, size=64):
    s = f"{int(val):,}".replace(",", " ") + " zł"
    d.text((x, y), s, font=font(size), fill=col, anchor="mm")


def float_text(d, x, y, s, t, t0, col=RED, size=44, dur=0.9):
    if t0 <= t < t0 + dur:
        p = (t - t0) / dur
        d.text((x, y - 70 * p), s, font=font(size), fill=col, anchor="mm")


def punchline(img, t, t0, l1, l2, hl, y=360):
    """Two-line punchline; word `hl` in line 2 highlighted yellow."""
    if t < t0:
        return
    d = ImageDraw.Draw(img)
    p = ease((t - t0) / 0.3)
    f = font(int(70 * (0.85 + 0.15 * p)))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, int(110 * p)))
    img.paste(Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB"))
    d = ImageDraw.Draw(img)
    d.text((460, y), l1, font=f, fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=(10, 10, 20))
    # line 2 with highlight
    parts = l2.split(hl)
    total = d.textlength(l2, font=f)
    x = 460 - total / 2
    for i, part in enumerate(parts):
        d.text((x, y + 90), part, font=f, fill=WHITE, anchor="lm", stroke_width=3, stroke_fill=(10, 10, 20))
        x += d.textlength(part, font=f)
        if i < len(parts) - 1:
            d.text((x, y + 90), hl, font=f, fill=YEL, anchor="lm", stroke_width=3, stroke_fill=(10, 10, 20))
            x += d.textlength(hl, font=f)


def phone(d, x, y, glow=True, s=1.0):
    if glow:
        d.ellipse([x - 70 * s, y - 70 * s, x + 70 * s, y + 70 * s], fill=(70, 80, 140))
    d.rounded_rectangle([x - 24 * s, y - 42 * s, x + 24 * s, y + 42 * s], radius=int(10 * s), fill=(20, 20, 30), outline=(230, 230, 240), width=4)
    if glow:
        d.rounded_rectangle([x - 18 * s, y - 34 * s, x + 18 * s, y + 34 * s], radius=int(6 * s), fill=(150, 180, 255))


def watermark(d, s="GŁÓD SUKCESU"):
    d.text((460, 285), "  ".join(s.split(" ")), font=font(24, bold=True), fill=(90, 90, 130), anchor="mm")
