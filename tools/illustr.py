#!/usr/bin/env python3
"""Silnik ilustrowanych rolek w stylu „odręczny explainer” (pastelowe tła, okrągła postać, napisy u góry, lektor).
Rysowanie: aggdraw (antyaliasing) + PIL (tekst, font Patrick Hand, OFL). 1080x1920, 30 fps.
Scena = funkcja scene(g, tl, ctx); g = Canvas, tl = czas lokalny sceny (s)."""
import difflib, math, os, subprocess, unicodedata
import aggdraw
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
ZOOM = 1.14
ZC = (540, 1080)
HERE = os.path.dirname(__file__)
FONT = os.path.join(HERE, "fonts", "PatrickHand-Regular.ttf")
INK = (48, 40, 52)
PEACH, MINT, SKY, LILAC, BUTTER, ROSE = (250, 228, 210), (214, 236, 224), (208, 228, 242), (228, 218, 242), (249, 238, 200), (247, 216, 220)
SKIN, HOOD, HAIR = (253, 226, 198), (241, 192, 72), (112, 72, 52)
RED, BLUE, GREEN, GRAY, WHITE, TEAL, PINK = (222, 86, 72), (96, 152, 212), (112, 190, 142), (196, 196, 202), (253, 251, 247), (80, 170, 170), (244, 150, 160)
_fonts = {}


def font(sz):
    if sz not in _fonts:
        _fonts[sz] = ImageFont.truetype(FONT, sz)
    return _fonts[sz]


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def pop(t, delay=0.0, dur=0.35):
    """0 -> 1 z lekkim przeskokiem (overshoot); przed delay = 0."""
    x = (t - delay) / dur
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    c1 = 1.9
    return 1 + (c1 + 1) * (x - 1) ** 3 + c1 * (x - 1) ** 2


_bg_cache = {}
_noise = None


def paper(color):
    global _noise
    if color in _bg_cache:
        return _bg_cache[color].copy()
    if _noise is None:
        rng = np.random.default_rng(5)
        n = rng.normal(0, 3.2, (H, W)).astype(np.float32)
        _noise = n
    yy = np.linspace(-1, 1, H)[:, None]
    xx = np.linspace(-1, 1, W)[None, :]
    vig = 1 - 0.07 * (xx ** 2 + yy ** 2)
    base = np.array(color, dtype=np.float32)[None, None, :] * vig[:, :, None] + _noise[:, :, None]
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")
    _bg_cache[color] = im
    return im.copy()


class Canvas:
    def __init__(self, img, boil):
        self.img = img
        self.d = aggdraw.Draw(img)
        self.d.setantialias(True)
        self.boil = boil
        self.texts = []
        self.sc = ZOOM

    # --- niskopoziomowe ---
    def _jit(self, pts, amp, seed):
        out = []
        for i, (x, y) in enumerate(pts):
            out.append((x + amp * math.sin(1.7 * i + seed * 1.37 + self.boil * 2.1), y + amp * math.cos(1.3 * i + seed * 2.11 + self.boil * 1.7)))
        return out

    def T(self, x, y):
        return (ZC[0] + (x - ZC[0]) * self.sc, ZC[1] + (y - ZC[1]) * self.sc)

    def _flat(self, pts):
        return [c for p in pts for c in p]

    def poly(self, pts, fill=None, w=7, ink=INK, amp=1.6, seed=0, alpha=255, closed=True):
        pts = self._jit([self.T(*p) for p in pts], amp, seed)
        w = w * self.sc
        pen = aggdraw.Pen(ink, w, alpha) if w else None
        brush = aggdraw.Brush(fill, alpha) if fill else None
        path = aggdraw.Path()
        path.moveto(*pts[0])
        for p in pts[1:]:
            path.lineto(*p)
        if closed:
            path.close()
        if pen and brush:
            self.d.path(path, pen, brush)
        elif pen:
            self.d.path(path, pen)
        elif brush:
            self.d.path(path, brush)

    def line(self, pts, w=8, ink=INK, amp=1.2, seed=0, alpha=255):
        self.poly(pts, None, w, ink, amp, seed, alpha, closed=False)

    def ellipse(self, cx, cy, rx, ry, fill=None, w=7, ink=INK, amp=1.6, seed=0, alpha=255):
        n = 30
        pts = [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]
        self.poly(pts, fill, w, ink, amp, seed, alpha)

    def rect(self, x0, y0, x1, y1, fill=None, w=7, ink=INK, r=14, amp=1.6, seed=0, alpha=255):
        r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
        pts = []
        for (cx, cy, a0) in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
            for k in range(6):
                a = math.radians(a0 + 90 * k / 5)
                pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        self.poly(pts, fill, w, ink, amp, seed, alpha)

    def arc(self, cx, cy, rx, ry, a0, a1, w=7, ink=INK, seed=0, alpha=255):
        n = 14
        pts = [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        self.line(pts, w, ink, 0.8, seed, alpha)

    def text(self, x, y, s, size, fill=INK, anchor="mm", stroke=0, stroke_fill=WHITE):
        if size < 8:
            return
        x, y = self.T(x, y)
        self.texts.append((x, y, s, int(size * self.sc), fill, anchor, stroke, stroke_fill))

    def done(self):
        self.d.flush()
        dr = ImageDraw.Draw(self.img)
        for x, y, s, size, fill, anchor, stroke, sf in self.texts:
            dr.text((x, y), s, font=font(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sf)


# ========================= postać =========================
def mouth(g, x, y, s, mood, talk=0.0):
    if mood == "happy":
        pts = [(x - 24 * s + 48 * s * i / 10, y + 4 * s + 14 * s * math.sin(math.pi * i / 10)) for i in range(11)]
        g.poly(pts + [pts[0]], WHITE, 5 * s, amp=0.4)
    elif mood == "o":
        g.ellipse(x, y + 8 * s, 12 * s, 15 * s + 4 * s * talk, (150, 70, 70), 5 * s, amp=0.4)
    elif mood in ("sad", "worry"):
        g.arc(x, y + 22 * s, 24 * s, 14 * s, 200, 340, 5 * s)
    elif mood == "flat":
        g.line([(x - 20 * s, y + 10 * s), (x + 20 * s, y + 10 * s)], 5 * s)
    else:  # ok
        g.arc(x, y - 4 * s, 24 * s, 18 * s, 25, 155, 5 * s)


def character(g, x, y, s=1.0, mood="ok", look=(0, 0), arm_l=0.35, arm_r=-0.35, talk=0.0, t=0.0, hood=HOOD, hair=HAIR, legs=0.0, brows=0.0, sweat=False, blink=True, closed=False):
    """x,y = środek stóp. s=1 -> ok. 400 px wysokości."""
    bob = 3 * s * math.sin(t * 4)
    y = y + bob
    hipy = y - 112 * s
    # nogi
    for sx in (-1, 1):
        k = legs * sx
        fx = x + sx * 28 * s + 18 * s * k
        g.line([(x + sx * 18 * s, hipy), (fx, y)], 9 * s)
        g.ellipse(fx + sx * 6 * s, y - 2 * s, 17 * s, 9 * s, INK, 0)
    # ręce
    sh_y = y - 225 * s
    for sx, ang in ((-1, arm_l), (1, arm_r)):
        a = ang
        hx = x + sx * (52 * s) + sx * 80 * s * math.sin(abs(a)) * (1 if a >= 0 else -1) * (1 if sx > 0 else 1)
        # kąt: dodatni = na zewnątrz i w dół, ujemny/duży = w górę
        ex = x + sx * 52 * s + sx * 88 * s * math.sin(a)
        ey = sh_y + 88 * s * math.cos(a)
        g.line([(x + sx * 50 * s, sh_y), (ex, ey)], 9 * s)
        g.ellipse(ex, ey, 11 * s, 11 * s, SKIN, 5 * s, amp=0.6)
    # tułów (bluza)
    g.rect(x - 55 * s, y - 252 * s, x + 55 * s, y - 100 * s, hood, 7 * s, r=36 * s)
    for k in (0.35, 0.62):
        yy = y - 252 * s + (152 * s) * k
        g.line([(x - 50 * s, yy), (x + 50 * s, yy)], 4 * s, (255, 255, 255), 0.6)
    # głowa
    hy = y - 345 * s
    g.ellipse(x, hy, 86 * s, 82 * s, SKIN, 7 * s)
    g.poly([(x - 60 * s, hy - 52 * s), (x - 38 * s, hy - 98 * s), (x - 14 * s, hy - 70 * s), (x + 8 * s, hy - 104 * s), (x + 30 * s, hy - 72 * s), (x + 60 * s, hy - 92 * s), (x + 66 * s, hy - 46 * s),
            (x + 20 * s, hy - 70 * s), (x - 20 * s, hy - 62 * s)], hair, 6 * s, amp=1.0)
    for sx in (-1, 1):
        g.ellipse(x + sx * 86 * s, hy + 4 * s, 11 * s, 16 * s, SKIN, 5 * s, amp=0.6)
    closed = closed or (blink and (int(t * 2.3) % 7 == 0) and (t * 2.3 % 1) < 0.12)
    for sx in (-1, 1):
        ex, ey = x + sx * 33 * s, hy - 2 * s
        if closed:
            g.line([(ex - 14 * s, ey), (ex + 14 * s, ey)], 5 * s)
        else:
            g.ellipse(ex, ey, 17 * s, 19 * s, WHITE, 5 * s, amp=0.6)
            g.ellipse(ex + look[0] * 7 * s, ey + look[1] * 7 * s, 7.5 * s, 8.5 * s, INK, 0)
        by = ey - 30 * s + brows * 6 * s
        tilt = -(brows * 8 * s) * sx
        g.line([(ex - 15 * s, by + tilt), (ex + 15 * s, by - tilt)], 5 * s, INK, 0.5)
        g.ellipse(x + sx * 56 * s, hy + 26 * s, 12 * s, 7 * s, PINK, 0, alpha=150)
    mouth(g, x, hy + 34 * s, s, mood, talk)
    if sweat:
        g.poly([(x + 98 * s, hy - 40 * s), (x + 108 * s, hy - 16 * s), (x + 98 * s, hy - 8 * s), (x + 88 * s, hy - 16 * s)], SKY, 4 * s, amp=0.3)


# ========================= rekwizyty =========================
def clock(g, cx, cy, r, minute_ang=0.0, hour_ang=0.5, red=False, face=WHITE):
    g.ellipse(cx, cy, r, r, face, 8)
    for j in range(12):
        a = j * math.pi / 6
        g.line([(cx + (r - 18) * math.sin(a), cy - (r - 18) * math.cos(a)), (cx + (r - 6) * math.sin(a), cy - (r - 6) * math.cos(a))], 4)
    g.line([(cx, cy), (cx + (r - 24) * math.sin(minute_ang), cy - (r - 24) * math.cos(minute_ang))], 7, RED if red else INK)
    g.line([(cx, cy), (cx + (r * 0.55) * math.sin(hour_ang), cy - (r * 0.55) * math.cos(hour_ang))], 9)
    g.ellipse(cx, cy, 7, 7, INK, 0)


def phone(g, cx, cy, s=1.0, glow=False, badge=None, screen=(246, 246, 250)):
    g.rect(cx - 62 * s, cy - 110 * s, cx + 62 * s, cy + 110 * s, (88, 86, 98), 7 * s, r=22 * s)
    g.rect(cx - 50 * s, cy - 92 * s, cx + 50 * s, cy + 90 * s, (255, 232, 140) if glow else screen, 4 * s, r=10 * s, amp=0.6)
    g.ellipse(cx, cy + 100 * s, 6 * s, 6 * s, INK, 0)
    if badge:
        g.ellipse(cx + 54 * s, cy - 98 * s, 24 * s, 24 * s, RED, 5 * s)
        g.text(cx + 54 * s, cy - 98 * s, str(badge), int(30 * s), WHITE)


def cup(g, cx, cy, s=1.0, steam_t=None, fill=(190, 140, 110)):
    g.poly([(cx - 50 * s, cy - 50 * s), (cx + 50 * s, cy - 50 * s), (cx + 40 * s, cy + 50 * s), (cx - 40 * s, cy + 50 * s)], WHITE, 7 * s)
    g.ellipse(cx, cy - 50 * s, 50 * s, 12 * s, fill, 5 * s, amp=0.8)
    g.arc(cx + 52 * s, cy - 6 * s, 26 * s, 26 * s, -80, 90, 7 * s)
    if steam_t is not None:
        for k in (-1, 0, 1):
            ph = steam_t * 3 + k
            pts = [(cx + k * 22 * s + 8 * s * math.sin(ph + i * 0.9), cy - 70 * s - i * 14 * s) for i in range(5)]
            g.line(pts, 4 * s, (150, 140, 150))


def star(g, cx, cy, r, fill=(250, 210, 80), rot=0.0, w=5):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.45
        a = rot + i * math.pi / 5 - math.pi / 2
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    g.poly(pts, fill, w, amp=0.8)


def heart(g, cx, cy, r, fill=PINK, w=6):
    pts = []
    for i in range(40):
        a = 2 * math.pi * i / 40
        x = 16 * math.sin(a) ** 3
        y = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
        pts.append((cx + x * r / 16, cy + y * r / 16))
    g.poly(pts, fill, w, amp=0.8)


def bubble(g, x, y, w, h, tail=(0, 1), fill=WHITE, think=False):
    """dymek o środku (x,y); tail=(dx,dy) kierunek ogonka (kropki dla myśli)."""
    g.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, fill, 6, r=min(h / 2, 50), amp=1.2)
    tx, ty = x + tail[0] * (w / 2 - 50), y + tail[1] * h / 2
    if think:
        for k, rr in enumerate((16, 11, 7)):
            g.ellipse(tx + tail[0] * 4 * k, ty + 26 * k * tail[1] + 10 * tail[1], rr, rr, fill, 5, amp=0.4)
    else:
        g.poly([(tx - 26, ty - 3 * tail[1]), (tx + tail[0] * 18, ty + 44 * tail[1]), (tx + 26, ty - 3 * tail[1])], fill, 6, amp=0.6)
        g.line([(tx - 20, ty - 3 * tail[1]), (tx + 20, ty - 3 * tail[1])], 8, fill, 0)


def check(g, cx, cy, s=1.0, col=GREEN):
    g.line([(cx - 26 * s, cy), (cx - 6 * s, cy + 24 * s), (cx + 30 * s, cy - 26 * s)], 11 * s, col, 1.0)


def cross(g, cx, cy, s=1.0, col=RED):
    g.line([(cx - 22 * s, cy - 22 * s), (cx + 22 * s, cy + 22 * s)], 10 * s, col, 0.6)
    g.line([(cx - 22 * s, cy + 22 * s), (cx + 22 * s, cy - 22 * s)], 10 * s, col, 0.6)


def qmark(g, x, y, size=90, col=RED):
    g.text(x, y, "?", size, col, stroke=0)


def wall(g, x, y, w, h, shake=0.0):
    g.rect(x + shake, y, x + w + shake, y + h, (226, 170, 140), 7, r=8)
    rows = int(h // 60)
    for r_ in range(1, rows):
        yy = y + r_ * 60
        g.line([(x + shake, yy), (x + w + shake, yy)], 4, (150, 100, 90), 0.8)
        off = 0 if r_ % 2 else w / 2
        k = x + off
        while k < x + w:
            if k > x + 10:
                g.line([(k + shake, yy - 60), (k + shake, yy)], 4, (150, 100, 90), 0.8)
            k += w
    g.line([(x + w / 2 + shake, y), (x + w / 2 + shake, y + 60)], 4, (150, 100, 90), 0.8)


def tag(g, x, y, s, fill=(255, 224, 140), size=40):
    w = max(120, int(size * 0.5 * len(s)) + 56)
    g.rect(x - w / 2, y - 32, x + w / 2, y + 32, fill, 5, r=10, amp=0.8)
    g.text(x, y - 2, s, size, INK)


def spark(g, cx, cy, r, t, col=(250, 210, 80)):
    for k in range(6):
        a = k * math.pi / 3 + t * 2
        g.line([(cx + r * 0.6 * math.cos(a), cy + r * 0.6 * math.sin(a)), (cx + r * math.cos(a), cy + r * math.sin(a))], 5, col, 0.4)


def bolt(g, cx, cy, s, col=(250, 210, 80)):
    g.poly([(cx + 10 * s, cy - 60 * s), (cx - 34 * s, cy + 6 * s), (cx - 2 * s, cy + 6 * s), (cx - 14 * s, cy + 60 * s), (cx + 36 * s, cy - 14 * s), (cx + 4 * s, cy - 14 * s)], col, 6 * s, amp=0.6)


# ========================= napisy =========================
def norm(s):
    s = unicodedata.normalize("NFKD", s.lower().replace("ł", "l"))
    return "".join(c for c in s if c.isalnum())


def parse_beats(beats):
    """beats: lista napisów z *wyróżnieniami*. Zwraca listę (tokens[(text, hl)], ...)."""
    out = []
    for b in beats:
        toks, hl = [], False
        for w in b.split():
            st = w.startswith("*")
            en = w.endswith("*")
            if st:
                hl = True
            clean = w.strip("*")
            toks.append((clean, hl))
            if en:
                hl = False
        out.append(toks)
    return out


def align(beats_tokens, words, total):
    """Przypisuje każdemu tokenowi czas wypowiedzenia (difflib), luki interpolowane."""
    flat = [t for b in beats_tokens for t in b]
    a = [norm(t[0]) for t in flat]
    b = [norm(w[0]) for w in words]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    times = [None] * len(a)
    for tag_, i1, i2, j1, j2 in sm.get_opcodes():
        if tag_ == "equal":
            for k in range(i2 - i1):
                times[i1 + k] = words[j1 + k][1]
    known = [(i, t) for i, t in enumerate(times) if t is not None]
    if not known:
        return [total * i / len(a) for i in range(len(a))]
    for i in range(len(a)):
        if times[i] is None:
            prev = [(k, t) for k, t in known if k < i]
            nxt = [(k, t) for k, t in known if k > i]
            if prev and nxt:
                (k0, t0), (k1, t1) = prev[-1], nxt[0]
                times[i] = t0 + (t1 - t0) * (i - k0) / (k1 - k0)
            elif prev:
                times[i] = prev[-1][1] + 0.3 * (i - prev[-1][0])
            else:
                times[i] = max(0.0, nxt[0][1] - 0.3 * (nxt[0][0] - i))
    return times


def draw_caption(img, tokens, ttimes, t, color_hl=(205, 70, 60)):
    """tokens: [(text, hl)] jednego beatu; ttimes: czasy; pokazuje słowa 'wypowiedziane' ciemno, resztę blado."""
    dr = ImageDraw.Draw(img)
    size = 70
    f = font(size)
    maxw = 900
    lines, cur, curw = [], [], 0
    sp = f.getlength(" ")
    for i, (w, hl) in enumerate(tokens):
        wl = f.getlength(w)
        if cur and curw + sp + wl > maxw:
            lines.append(cur)
            cur, curw = [], 0
        cur.append(i)
        curw += (sp if len(cur) > 1 else 0) + wl
    lines.append(cur)
    y = 250 - (len(lines) - 1) * 40
    for ln in lines:
        wtot = sum(f.getlength(tokens[i][0]) for i in ln) + sp * (len(ln) - 1)
        x = 540 - wtot / 2
        for i in ln:
            w, hl = tokens[i]
            spoken = t >= ttimes[i] - 0.03
            if hl:
                col = color_hl if spoken else (232, 188, 180)
            else:
                col = INK if spoken else (176, 168, 172)
            dr.text((x, y), w, font=f, fill=col, anchor="lm")
            x += f.getlength(w) + sp
        y += 84


# ========================= render =========================
def render(out, audio, scenes, beats, words, total, bg_cycle, ctx=None, fade=0.14):
    """scenes: lista (scene_fn, [indeksy beatów]) w kolejności; beats: lista napisów; words: [(w,start,end)] z whisper."""
    bt = parse_beats(beats)
    times = align(bt, words, total)
    # czasy start beatów
    starts, idx = [], 0
    for b in bt:
        starts.append(times[idx])
        idx += len(b)
    ends = starts[1:] + [total + 0.6]
    tok_times, idx = [], 0
    for b in bt:
        tok_times.append(times[idx:idx + len(b)])
        idx += len(b)
    sc_start = [starts[bi[0]] for fn, bi in scenes]
    sc_start[0] = 0.0
    sc_end = sc_start[1:] + [total + 0.6]
    nf = int((total + 0.6) * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", audio, "-af", "apad", "-t", f"{total + 0.6:.2f}", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    ctx = ctx or {}
    for fi in range(nf):
        t = fi / FPS
        si = max(i for i in range(len(scenes)) if t >= sc_start[i] - 1e-6)
        tl = t - sc_start[si]
        bgc = bg_cycle[si % len(bg_cycle)]
        img = paper(bgc)
        if tl < fade and si > 0:
            prev = paper(bg_cycle[(si - 1) % len(bg_cycle)])
            img = Image.blend(prev, img, ease(tl / fade))
        g = Canvas(img, int(t * 7))
        scenes[si][0](g, tl, dict(ctx, t=t, tl=tl, dur=sc_end[si] - sc_start[si]))
        g.done()
        # napis aktualnego beatu
        bi = max(i for i in range(len(starts)) if t >= starts[i] - 1e-6) if t >= starts[0] else 0
        if t < ends[bi] + 0.3:
            draw_caption(img, bt[bi], tok_times[bi], t)
        ff.stdin.write(img.tobytes())
    ff.stdin.close()
    ff.wait()
    print(out, round(total + 0.6, 1), "s")
