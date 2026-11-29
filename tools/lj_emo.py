#!/usr/bin/env python3
"""Lepsze jutro: 5 różnych formatów rolek (smutek / zmęczenie / ADHD), każdy z innym wyglądem i animacją.
  maska   - smutek: uśmiechnięta maska spada z twarzy (deszcz, ciemno)
  kolory  - przygnębienie: kolorowy świat szarzeje krok po kroku
  bateria - zmęczenie: bateria społeczna spada przy kolejnych "kartach" dnia
  karty   - ADHD: 1 rzecz do zrobienia -> 47 kart w przeglądarce -> zawieszenie (jasny interfejs)
  lista   - ADHD: 5 często opisywanych sytuacji z mini-animacjami (czarno-żółte)
Użycie: lj_emo.py check|render name...   (check = sprawdza, czy napisy mieszczą się w strefie TikToka)
Treść ADHD/smutku: bez diagnoz i obietnic, na końcu zawsze zastrzeżenie "to nie porada" (+ telefon zaufania 116 123 przy smutku)."""
import math, os, sys, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
from anim import W, H, FPS, ease, font
from vs_reels import render_silent

OUT = "/home/user/Filmiki/rolki/lepszejutro"
MUS = "/home/user/Filmiki/rolki/muzyka"
XMIN, XMAX, YMIN, YMAX = 60, 900, 300, 1440      # bezpieczna strefa TikToka (napisy)
CX = 480
BOX = []                                          # zbiera ramki napisów do sprawdzenia strefy
SR = 44100


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


def lerpc(c1, c2, k):
    k = clamp(k)
    return tuple(int(lerp(a, b, k)) for a, b in zip(c1, c2))


def vis(t, t0, t1, fin=0.3, fout=0.3):
    """alpha 0..1 dla elementu widocznego w [t0,t1]"""
    if t < t0 or t > t1:
        return 0.0
    return min(clamp((t - t0) / fin), clamp((t1 - t) / fout)) if fin and fout else 1.0


_dd = ImageDraw.Draw(Image.new("RGB", (4, 4)))


def wrap(s, size, maxw, heavy=True):
    f = font(size, not heavy)
    out = []
    for para in s.split("\n"):
        cur = ""
        for w in para.split(" "):
            test = (cur + " " + w).strip()
            if _dd.textlength(test, font=f) <= maxw or not cur:
                cur = test
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out


def PT(img, cx, y, s, size, fill=(255, 255, 255), a=1.0, maxw=780, heavy=True, lh=1.22, stroke=0,
       sfill=(0, 0, 0), rise=0, track=True):
    """tekst wyśrodkowany w poziomie, wielolinijkowy, z alpha; zwraca dolną krawędź"""
    if a <= 0.01:
        return y
    f = font(size, not heavy)
    ls = wrap(s, size, maxw, heavy)
    lw = int(max(_dd.textlength(l, font=f) for l in ls)) + 40 + 2 * stroke
    h = int(len(ls) * size * lh) + 20
    layer = Image.new("RGBA", (lw, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i, l in enumerate(ls):
        d.text((lw / 2, 10 + (i + 0.5) * size * lh), l, font=f, fill=fill + (255,), anchor="mm",
               stroke_width=stroke, stroke_fill=sfill + (255,))
    if a < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * a)))
    yy = int(y + rise * (1 - clamp(a)))
    img.paste(layer, (int(cx - lw / 2), yy), layer)
    if track:
        BOX.append((cx - (lw - 40) / 2, yy + 10, cx + (lw - 40) / 2, yy + 10 + len(ls) * size * lh, s))
    return y + h


class SD:
    """rysowanie z antyaliasingiem (supersampling x2) we współrzędnych lokalnych 1x"""
    def __init__(self, w, h, S=2):
        self.w, self.h, self.S = w, h, S
        self.im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    def _s(self, v):
        return [c * self.S for c in v]

    def ellipse(self, box, fill=None, outline=None, width=1):
        self.d.ellipse(self._s(box), fill=fill, outline=outline, width=max(1, int(width * self.S)))

    def circle(self, x, y, r, fill=None, outline=None, width=1):
        self.ellipse([x - r, y - r, x + r, y + r], fill, outline, width)

    def rect(self, box, fill=None, outline=None, width=1):
        self.d.rectangle(self._s(box), fill=fill, outline=outline, width=max(1, int(width * self.S)))

    def rr(self, box, r, fill=None, outline=None, width=1):
        self.d.rounded_rectangle(self._s(box), radius=r * self.S, fill=fill, outline=outline, width=max(1, int(width * self.S)))

    def line(self, pts, fill, width=1, cap=True):
        flat = [c for p in pts for c in p]
        self.d.line(self._s(flat), fill=fill, width=max(1, int(width * self.S)), joint="curve")
        if cap and width > 3:
            for x, y in (pts[0], pts[-1]):
                self.circle(x, y, width / 2, fill=fill)

    def arc(self, box, a0, a1, fill, width=1):
        self.d.arc(self._s(box), a0, a1, fill=fill, width=max(1, int(width * self.S)))

    def poly(self, pts, fill):
        self.d.polygon(self._s([c for p in pts for c in p]), fill=fill)

    def out(self, scale=1.0, alpha=1.0):
        im = self.im.resize((int(self.w * scale), int(self.h * scale)), Image.LANCZOS)
        if alpha < 1:
            im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
        return im


def paste(img, layer, x, y):
    img.paste(layer, (int(x), int(y)), layer)


def vgrad(c1, c2, h=H, w=W):
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.array(c1, float)[None, None, :] * (1 - t) + np.array(c2, float)[None, None, :] * t
    return Image.fromarray(np.broadcast_to(a, (h, w, 3)).astype(np.uint8))


_rr_cache = {}


def rrl(w, h, r, fill, outline=None, ow=0):
    k = (w, h, r, fill, outline, ow)
    if k not in _rr_cache:
        s = SD(w, h)
        s.rr([0, 0, w - 1, h - 1], r, fill=fill, outline=outline, width=ow or 1)
        _rr_cache[k] = s.out()
    return _rr_cache[k]


# ---------------------------------------------------------------- SFX (synteza, bez praw autorskich)
def _env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(t / max(a, 1e-4), 1) * np.exp(-t / d)


def s_pop(f=650, dur=0.14):
    n = int(SR * dur)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * (f * np.exp(-t * 9)) * t) * _env(n, 0.002, 0.04) * 0.9


def s_tick(f=1800):
    n = int(SR * 0.05)
    return np.sin(2 * np.pi * f * np.arange(n) / SR) * _env(n, 0.001, 0.012) * 0.6


def s_ding(f=1175, dur=0.5):
    n = int(SR * dur)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.01 * t)) * _env(n, 0.003, 0.12) * 0.5


def s_thud(f=70, dur=0.5):
    n = int(SR * dur)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * (f + 60 * np.exp(-t * 18)) * t) * _env(n, 0.004, 0.11) * 1.0


def s_whoosh(dur=0.5, rise=True):
    n = int(SR * dur)
    x = np.random.RandomState(1).randn(n)
    k = np.ones(60) / 60
    x = np.convolve(x, k, mode="same")
    t = np.arange(n) / SR
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return x * env * 3.0


def s_crash(dur=0.9):
    n = int(SR * dur)
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * (500 * np.exp(-t * 2.2)) * t) * _env(n, 0.002, 0.25)
    noise = np.random.RandomState(2).randn(n) * _env(n, 0.001, 0.08) * 0.5
    return (tone + noise) * 0.8


def s_beep(f=880):
    n = int(SR * 0.16)
    t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * f * t)) * 0.25 * _env(n, 0.002, 0.2)


def s_drop():
    n = int(SR * 0.35)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * (900 * np.exp(-t * 7)) * t) * _env(n, 0.002, 0.09) * 0.7


SFX = dict(pop=s_pop, tick=s_tick, ding=s_ding, thud=s_thud, whoosh=s_whoosh, crash=s_crash, beep=s_beep, drop=s_drop)


def build_sfx(events, dur, path):
    buf = np.zeros(int(SR * dur) + SR)
    for ev in events:
        t, kind = ev[0], ev[1]
        gain = ev[2] if len(ev) > 2 else 1.0
        arg = ev[3] if len(ev) > 3 else None
        snd = SFX[kind](arg) if arg is not None else SFX[kind]()
        i = int(t * SR)
        buf[i:i + len(snd)] += snd[:len(buf) - i] * gain
    buf = np.clip(buf, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((buf * 32000 * 0.55).astype(np.int16).tobytes())


def mux(silent, music, gain_db, sfx_wav, out, dur):
    fo = max(0, dur - 1.0)
    fc = (f"[1:a]volume={gain_db}dB,afade=t=in:d=0.3,afade=t=out:st={fo}:d=1.0,atrim=0:{dur}[m];"
          f"[2:a]atrim=0:{dur}[s];[m][s]amix=inputs=2:normalize=0[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-stream_loop", "-1", "-i", f"{MUS}/{music}",
                    "-i", sfx_wav, "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)


# ================================================================ 1. MASKA (smutek)
def reel_maska():
    DUR = 19.5
    rnd = np.random.RandomState(3)
    drops = [(rnd.randint(0, W), rnd.randint(0, H), rnd.randint(700, 1300), rnd.randint(40, 90)) for _ in range(120)]
    bgA, bgB = vgrad((28, 34, 56), (12, 14, 26)), vgrad((14, 20, 36), (4, 5, 12))

    def face(mask_dx, mask_dy, mask_ang, show_mask, tear, z):
        s = SD(800, 900)
        s.circle(400, 790, 330, fill=(58, 74, 130))                    # ramiona
        s.rect([330, 500, 470, 640], fill=(214, 200, 210))             # szyja
        s.circle(400, 330, 214, fill=(36, 32, 58))                     # włosy
        s.circle(400, 360, 200, fill=(238, 226, 234))                  # głowa
        s.d.pieslice(s._s([196, 150, 604, 330]), 180, 360, fill=(36, 32, 58))   # czapa włosów
        for hx in range(250, 560, 52):                                          # grzywka (zaokrąglona)
            s.circle(hx, 246, 30, fill=(36, 32, 58))
        s.line([(250, 352), (322, 308)], (60, 52, 84), 12)             # smutne brwi (wewnętrzne końce wyżej)
        s.line([(478, 308), (550, 352)], (60, 52, 84), 12)
        s.circle(330, 380, 15, fill=(40, 36, 60))
        s.circle(470, 380, 15, fill=(40, 36, 60))
        s.arc([350, 440, 450, 490], 200, 340, (120, 90, 110), 9)       # kąciki w dół
        if tear > 0:
            y = 400 + tear * 250
            a = 1 - clamp((tear - 0.8) / 0.2)
            s.line([(470, 400), (470, y)], (150, 195, 255), 6)
            s.circle(470, y, 11, fill=(150, 195, 255))
        im = s.im
        if show_mask:
            m = SD(480, 480)
            m.circle(240, 240, 214, fill=(255, 205, 70), outline=(224, 160, 40), width=10)
            m.circle(168, 205, 16, fill=(60, 40, 20))
            m.circle(312, 205, 16, fill=(60, 40, 20))
            m.arc([130, 200, 350, 380], 20, 160, (60, 40, 20), 14)
            m.circle(120, 280, 26, fill=(255, 160, 110))
            m.circle(360, 280, 26, fill=(255, 160, 110))
            ml = m.im.rotate(mask_ang, resample=Image.BICUBIC, center=(480, 480))   # 2x layer
            cx, cy = (400 + mask_dx) * 2, (360 + mask_dy) * 2
            im.alpha_composite(ml, (int(cx - ml.width / 2), int(cy - ml.height / 2)))
        return im.resize((int(800 * z), int(900 * z)), Image.LANCZOS)

    def draw(t):
        BOX.clear()
        p = ease((t - 6.8) / 1.6)
        img = Image.blend(bgA, bgB, p)
        d = ImageDraw.Draw(img)
        rain = lerpc((38, 46, 72), (95, 120, 170), p)
        for x0, y0, sp, ln in drops:
            y = (y0 + sp * t) % (H + 200) - 100
            x = x0 - 0.28 * y
            d.line([(x, y), (x - ln * 0.28, y + ln)], fill=rain, width=2)
        z = 1.0 + 0.05 * clamp(t / DUR)
        # maska: bujanie -> zsuwanie -> upadek
        dx = dy = ang = 0.0
        show = True
        if t < 5.0:
            dy = 4 * math.sin(2 * math.pi * t / 2.2)
        elif t < 6.9:
            u = (t - 5.0) / 1.9
            ang = -9 * ease(u) + 2.5 * math.sin(u * 38)
            dy = 6 + 40 * ease(u)
            dx = 5 * math.sin(u * 30)
        else:
            tf = t - 6.9
            dx, dy, ang = 20 + 160 * tf, 46 + 1500 * tf * tf, -9 - 150 * tf
            show = tf < 0.95
        tear = clamp((t - 8.2) / 3.2)
        alpha = 1 - 0.92 * ease((t - 14.2) / 0.8)
        fl = face(dx, dy, ang, show, tear, z)
        if alpha < 1:
            fl.putalpha(fl.getchannel("A").point(lambda v: int(v * alpha)))
        paste(img, fl, CX - 400 * z, 880 - 360 * z)
        PT(img, CX, 360, "„Co u Ciebie?”", 80, a=vis(t, 0.0, 4.4, 0.2, 0.3), rise=18)
        PT(img, CX, 500, "„Dobrze.”", 80, fill=(255, 205, 70), a=vis(t, 1.7, 4.4, 0.3, 0.3), rise=18)
        PT(img, CX, 360, "A w środku: zmęczenie i cisza.", 64, a=vis(t, 4.6, 9.8), rise=18)
        PT(img, CX, 360, "Uśmiechasz się, żeby nikt nie pytał dalej.", 60, a=vis(t, 10.0, 14.4), rise=18)
        PT(img, CX, 540, "Nie jesteś w tym sam.", 70, maxw=820, a=vis(t, 14.6, DUR + 1, 0.5, 0), rise=18)
        PT(img, CX, 820, "To nie porada ani diagnoza.\nGdy jest ciężko, możesz zadzwonić:\ntelefon zaufania 116 123", 42,
           fill=(190, 200, 225), heavy=False, a=vis(t, 15.4, DUR + 1, 0.5, 0), lh=1.35)
        return img.convert("RGB")
    sfx = [(6.95, "whoosh", 0.5), (7.75, "thud", 0.9), (8.3, "drop", 0.5), (10.0, "drop", 0.4)]
    return DUR, draw, "lofi_vs_1.mp3", -2.5, sfx


# ================================================================ 2. KOLORY (przygnębienie)
def reel_kolory():
    DUR = 20.0
    NAVY = (28, 34, 64)
    sky_c, sky_g = vgrad((118, 196, 255), (255, 228, 176)), vgrad((118, 124, 138), (150, 152, 160))
    ground_c, ground_g = (112, 196, 120), (112, 114, 120)

    def gc(c, g):
        gray = 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]
        return lerpc(c, (gray, gray, gray + 6), g)

    def scene(t):
        gs = ease((t - 3.0) / 1.0), ease((t - 4.0) / 1.0), ease((t - 5.0) / 1.0), ease((t - 6.0) / 1.0)
        gw = ease((t - 8.2) / 2.8)                                   # świat
        gm = ease((t - 8.0) / 3.5)                                   # mina bohatera
        s = SD(840, 900)
        ox, oy = 60, 440
        s.line([(-200, 880), (1040, 880)], gc(ground_c, gw), 5)
        s.circle(420, 1140 - oy, 470, fill=gc((120, 205, 128), gw))   # wzgórze
        # słońce
        sx, sy = 640, 520 - oy + 130
        for k in range(12):
            a = k * math.pi / 6 + t * 0.4
            s.line([(sx + math.cos(a) * 96, sy + math.sin(a) * 96), (sx + math.cos(a) * 128, sy + math.sin(a) * 128)],
                   gc((255, 190, 40), gs[0]), 9)
        s.circle(sx, sy, 76, fill=gc((255, 206, 64), gs[0]))
        # balon
        by = 330 + 12 * math.sin(t * 1.6)
        bx = 130
        s.line([(bx, by + 76), (bx - 8, by + 170), (bx + 10, by + 250)], gc((90, 90, 110), gs[1]), 4)
        s.circle(bx, by, 70, fill=gc((236, 78, 92), gs[1]))
        s.poly([(bx - 12, by + 68), (bx + 12, by + 68), (bx, by + 88)], gc((236, 78, 92), gs[1]))
        s.circle(bx - 24, by - 26, 14, fill=gc((255, 170, 175), gs[1]))
        # nuty
        nx, ny = 630, 420 + 14 * math.sin(t * 3.2)
        col = gc((112, 92, 224), gs[2])
        s.circle(nx, ny + 80, 26, fill=col)
        s.circle(nx + 100, ny + 56, 26, fill=col)
        s.line([(nx + 22, ny + 80), (nx + 22, ny - 40)], col, 9)
        s.line([(nx + 122, ny + 56), (nx + 122, ny - 64)], col, 9)
        s.line([(nx + 22, ny - 40), (nx + 122, ny - 64)], col, 18)
        # tort
        tx, ty = 160, 560
        s.rr([tx - 90, ty, tx + 90, ty + 80], 14, fill=gc((250, 150, 182), gs[3]))
        s.rr([tx - 90, ty - 18, tx + 90, ty + 24], 14, fill=gc((255, 240, 244), gs[3]))
        s.rect([tx - 6, ty - 62, tx + 6, ty - 16], fill=gc((90, 160, 255), gs[3]))
        fl = 5 * math.sin(t * 9)
        s.poly([(tx, ty - 98), (tx - 12, ty - 64 + fl * 0.2), (tx + 12, ty - 64)], gc((255, 170, 40), gs[3]))
        # bohater (stoi na środku wzgórza)
        hx, hy = 440, 640 + 14 * gm
        body = gc((255, 140, 62), gw)
        s.rr([hx - 56, hy + 38, hx + 56, hy + 220], 40, fill=body)
        s.line([(hx - 30, hy + 214), (hx - 30, hy + 262)], gc((60, 60, 90), gw), 14)
        s.line([(hx + 30, hy + 214), (hx + 30, hy + 262)], gc((60, 60, 90), gw), 14)
        s.circle(hx, hy, 62, fill=gc((244, 214, 190), gw))
        s.d.pieslice(s._s([hx - 64, hy - 66, hx + 64, hy + 60]), 195, 345, fill=gc((70, 50, 40), gw))
        if gm < 0.5:
            s.circle(hx - 22, hy + 6, 7, fill=(50, 40, 40))
            s.circle(hx + 22, hy + 6, 7, fill=(50, 40, 40))
            s.arc([hx - 22, hy + 14, hx + 22, hy + 44], 20, 160, (120, 60, 50), 5)
        else:
            s.line([(hx - 30, hy + 8), (hx - 14, hy + 8)], (70, 70, 90), 5)
            s.line([(hx + 14, hy + 8), (hx + 30, hy + 8)], (70, 70, 90), 5)
            s.line([(hx - 16, hy + 36), (hx + 16, hy + 36)], (90, 90, 110), 5)
        return s.out(), ox, oy

    def draw(t):
        BOX.clear()
        gw = ease((t - 8.2) / 2.8)
        img = Image.blend(sky_c, sky_g, gw)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 1300, W, H], fill=lerpc(ground_c, ground_g, gw))
        layer, ox, oy = scene(t)
        paste(img, layer, ox, oy)
        dark = ease((t - 15.2) / 0.8)
        if dark > 0:
            img = Image.blend(img, Image.new("RGB", (W, H), (16, 18, 30)), 0.88 * dark)
        tc = lerpc(NAVY, (240, 240, 250), gw)
        sk = (255, 255, 255) if gw < 0.5 else (20, 22, 36)
        PT(img, CX, 330, "Kiedyś Cię to cieszyło.", 74, fill=tc, stroke=4, sfill=sk, a=vis(t, 0.0, 3.0, 0.25, 0.3), rise=16)
        PT(img, CX, 330, "Muzyka. Spotkania. Ulubione jedzenie.", 62, fill=tc, stroke=4, sfill=sk, a=vis(t, 3.1, 7.4), rise=16)
        PT(img, CX, 330, "Potem wszystko staje się szare.", 70, fill=tc, stroke=4, sfill=sk, a=vis(t, 7.6, 12.0), rise=16)
        PT(img, CX, 330, "Nie ze złości. Po prostu nic nie cieszy.", 62, fill=tc, stroke=4, sfill=sk, a=vis(t, 12.2, 15.4), rise=16)
        PT(img, CX, 520, "Jeśli trwa to tygodniami, warto porozmawiać ze specjalistą.", 62, a=vis(t, 15.8, DUR + 1, 0.5, 0), rise=16)
        PT(img, CX, 960, "To nie porada ani diagnoza.\nTelefon zaufania: 116 123", 44, fill=(190, 200, 225), heavy=False,
           a=vis(t, 16.6, DUR + 1, 0.5, 0), lh=1.35)
        return img.convert("RGB")
    sfx = [(3.0, "drop", 0.5), (4.0, "drop", 0.5), (5.0, "drop", 0.5), (6.0, "drop", 0.5), (8.6, "whoosh", 0.4), (12.0, "thud", 0.6)]
    return DUR, draw, "lofi_vs_1.mp3", -2.5, sfx


# ================================================================ 3. BATERIA (zmęczenie)
def reel_bateria():
    DUR = 22.0
    bg = vgrad((16, 18, 26), (8, 9, 14))
    cards = [("Udawanie, że się wyspałeś", 10), ("14 wiadomości do odpisania", 15), ("„Co u Ciebie?” — „Dobrze!”", 15),
             ("Spotkanie bez sensu", 20), ("Śmiech, kiedy nie masz siły", 20), ("Udawanie, że nic się nie stało", 17)]
    t_cards = [2.0, 3.7, 5.4, 7.1, 8.8, 10.5]
    levels = [100]
    for _, c in cards:
        levels.append(levels[-1] - c)            # 100,90,75,60,40,20,3

    def pct(t):
        v = 100.0
        for i, tc in enumerate(t_cards):
            k = ease((t - tc - 0.2) / 0.7)
            v = lerp(levels[i], levels[i + 1], k) if t >= tc else v
            if t < tc:
                break
        return v

    def bcol(v):
        return (90, 214, 130) if v > 45 else ((255, 200, 60) if v > 18 else (240, 80, 80))

    def draw(t):
        BOX.clear()
        img = bg.copy()
        v = pct(t)
        low = v < 20
        blink = 0.5 + 0.5 * math.sin(t * 9) if low else 1
        col = bcol(v)
        # bateria
        s = SD(640, 300)
        s.rr([10, 20, 560, 270], 56, outline=(235, 238, 245), width=12)
        s.rr([566, 100, 626, 190], 18, fill=(235, 238, 245))
        fw = max(0, (530 - 12) * v / 100)
        if fw > 8:
            f2 = lerpc((16, 18, 26), col, blink) if low else col
            s.rr([28, 38, 28 + fw, 252], 36, fill=f2)
        paste(img, s.out(1.25), 80, 400)
        d = ImageDraw.Draw(img)
        PT(img, 440, 505, f"{int(round(v))}%", 150, fill=(255, 255, 255), stroke=5, sfill=(10, 10, 16), track=True,
           a=vis(t, 0.0, 99, 0.2, 0))
        PT(img, CX, 336, "Twoja bateria społeczna", 50, fill=(170, 178, 200), a=vis(t, 0.0, 99, 0.25, 0))
        # karty
        n = sum(1 for tc in t_cards if t >= tc)
        slots = 5
        for i, (txt, amt) in enumerate(cards):
            if t < t_cards[i] or t > 11.6 + 0.0:
                continue
            ap = ease((t - t_cards[i]) / 0.35)
            pos = n - 1 - i                     # 0 = najnowsza
            ty = 1420 - 120 * (pos + 1) + 0
            fade = clamp(1 - max(0, pos - (slots - 1)) * 1.0)
            fo = clamp((11.9 - t) / 0.4)
            a = ap * fade * fo
            if a <= 0.02:
                continue
            ty += 40 * (1 - ap)
            card = rrl(820, 100, 26, (30, 33, 46))
            cl = card.copy()
            if a < 1:
                cl.putalpha(cl.getchannel("A").point(lambda q: int(q * a)))
            paste(img, cl, 70, ty)
            ic = (90, 160, 255) if i % 2 else (180, 130, 255)
            dd = ImageDraw.Draw(img)
            ic_col = lerpc((30, 33, 46), ic, a)
            dd.ellipse([96, ty + 23, 148, ty + 75], fill=ic_col)
            # tekst karty (lewy wyrównany)
            f = font(36, True)
            tl = Image.new("RGBA", (640, 60), (0, 0, 0, 0))
            ImageDraw.Draw(tl).text((0, 30), txt, font=f, fill=(235, 238, 248, int(255 * a)), anchor="lm")
            img.paste(tl, (170, int(ty + 20)), tl)
            BOX.append((170, ty + 26, 170 + min(640, _dd.textlength(txt, font=f)), ty + 74, txt))
            al = Image.new("RGBA", (200, 60), (0, 0, 0, 0))
            ImageDraw.Draw(al).text((190, 30), f"−{amt}%", font=font(42), fill=(240, 92, 92, int(255 * a)), anchor="rm")
            img.paste(al, (670, int(ty + 20)), al)
            BOX.append((670 + 190 - 120, ty + 26, 860, ty + 74, "amt"))
        # finał
        PT(img, CX, 700, "To nie lenistwo.", 82, a=vis(t, 12.2, 15.4), rise=18)
        PT(img, CX, 700, "To zmęczenie, którego nie widać.", 74, a=vis(t, 15.6, 19.2), rise=18)
        PT(img, CX, 980, "To nie porada ani diagnoza.\nPrzewlekłe zmęczenie warto omówić z lekarzem.", 44, fill=(190, 200, 225), heavy=False,
           a=vis(t, 19.4, DUR + 1, 0.4, 0), lh=1.35)
        return img.convert("RGB")
    sfx = [(tc + 0.05, "ding", 0.5, f) for tc, f in zip(t_cards, (880, 830, 780, 740, 700, 660))]
    sfx += [(10.9, "beep", 0.8), (11.3, "beep", 0.8), (11.7, "beep", 0.8)]
    return DUR, draw, "lofi_vs_2.mp3", -4.5, sfx


# ================================================================ 4. KARTY (ADHD, jasny interfejs)
def reel_karty():
    named = ["Umyć kubek (plan na dziś)", "Czemu koty mruczą?", "Kupić ładowarkę", "Historia Rzymu (cz. 4)", "Jak zacząć rysować",
             "Gitara dla początkujących", "Odpisać Ani!!!", "Jak się skupić", "Czy to ADHD? (test)", "Najlepsze plecaki 2026"]
    times = [0.0, 1.5, 2.6, 3.5, 4.3, 5.0, 5.6, 6.1, 6.5, 6.85]
    tt, st = 6.85, 0.30
    while len(times) < 47:
        tt += st
        times.append(tt)
        st = max(0.07, st * 0.9)
    crash = times[-1] + 0.6
    DUR = 24.0
    pal = [(66, 133, 244), (234, 67, 53), (251, 188, 5), (52, 168, 83), (171, 71, 188), (255, 112, 67), (0, 172, 193)]
    bg = (226, 230, 240)
    rnd = np.random.RandomState(7)

    extra = ["Przepis na naleśniki", "Tanie loty w maju", "Kurs hiszpańskiego", "Czy kaktusy piją?", "Jak zacząć biegać", "Mem z psem",
             "Ile śpią koty", "Książki do przeczytania", "Co to jest entropia", "Nowy telefon — opinie"]

    def tabname(i):
        return named[i] if i < len(named) else extra[(i * 7) % len(extra)]

    def nt(t):
        return sum(1 for x in times if t >= x)

    def draw(t):
        BOX.clear()
        img = Image.new("RGB", (W, H), bg)
        n = nt(t)
        crashed = t >= crash
        # nagłówek / licznik
        if t < 3.4:
            PT(img, CX, 322, "POV: ADHD i jedna rzecz do zrobienia", 38, maxw=840, fill=(30, 36, 60), a=vis(t, 0, 3.4, 0.2, 0.3))
        else:
            mem = min(99, 20 + n * 1.7)
            colc = (30, 36, 60) if mem < 70 else (220, 50, 50)
            txt = f"Karty: {min(n, 47)}   ·   pamięć {int(mem)}%"
            PT(img, CX, 322, txt, 46, fill=colc, a=vis(t, 3.2, crash + 0.05, 0.2, 0.05))
        shake = (rnd.randint(-7, 8), rnd.randint(-5, 6)) if (n >= 24 and not crashed) else (0, 0)
        # okno
        ui = Image.new("RGB", (840, 780), (255, 255, 255))
        d = ImageDraw.Draw(ui)
        d.rectangle([0, 0, 840, 86], fill=(222, 225, 234))
        if not crashed:
            tabw = max(20, min(200, 780 / max(1, n)))
            for i in range(n):
                x = 14 + i * tabw
                act = i == n - 1
                d.rounded_rectangle([x, 16, x + tabw - 3, 86], radius=14, fill=(255, 255, 255) if act else (203, 207, 220))
                c = pal[i % len(pal)]
                if tabw >= 40:
                    d.ellipse([x + 10, 40, x + 28, 58], fill=c)
                else:
                    d.ellipse([x + tabw / 2 - 5, 44, x + tabw / 2 + 5, 54], fill=c)
                if tabw >= 120:
                    name = tabname(i)
                    f = font(23, True)
                    while _dd.textlength(name, font=f) > tabw - 54 and len(name) > 4:
                        name = name[:-2]
                    d.text((x + 36, 49), name + ("…" if name != tabname(i) else ""),
                           font=f, fill=(40, 44, 60), anchor="lm")
            d.rounded_rectangle([14, 100, 826, 158], radius=29, fill=(238, 240, 247))
            d.text((44, 129), "szukaj w sieci…", font=font(26, True), fill=(120, 126, 150), anchor="lm")
            ai = n - 1
            c = pal[ai % len(pal)]
            title = tabname(ai)
            PTui = ui
            # strona
            d.rectangle([0, 180, 840, 780], fill=(255, 255, 255))
            d.rounded_rectangle([60, 230, 780, 330], radius=24, fill=c)
            PT(PTui, 420, 420, title, 60, fill=(30, 36, 60), maxw=700, track=False, lh=1.2)
            for k in range(4):
                w = 640 - k * 90 + 30 * math.sin(t * 2 + k)
                d.rounded_rectangle([100, 600 + k * 44, 100 + w, 622 + k * 44], radius=11, fill=(228, 231, 240))
            # kursor
            cxp, cyp = 420 + 300 * math.sin(t * 3.1), 520 + 170 * math.sin(t * 2.3)
            d.polygon([(cxp, cyp), (cxp, cyp + 44), (cxp + 12, cyp + 33), (cxp + 28, cyp + 33)], fill=(20, 20, 30), outline=(255, 255, 255))
        else:
            u = t - crash
            d.rectangle([0, 0, 840, 780], fill=(34, 36, 48))
            PT(ui, 420, 120, ":(", 220, fill=(255, 255, 255), track=False)
            PT(ui, 420, 470, "Ups… zawiesiło się.", 58, fill=(255, 255, 255), track=False)
            PT(ui, 420, 570, "Za dużo kart (47). Kubek nadal brudny.", 34, fill=(170, 176, 200), heavy=False, track=False, maxw=700)
        # zanik okna na końcu
        wa = 1 - ease((t - 14.2) / 0.5)
        if wa > 0:
            uil = ui.convert("RGBA")
            m = rrl(840, 780, 30, (255, 255, 255, 255))
            uil.putalpha(m.getchannel("A"))
            if wa < 1:
                uil.putalpha(uil.getchannel("A").point(lambda v: int(v * wa)))
            shadow = rrl(840, 780, 30, (0, 0, 0, 40))
            img.paste(shadow, (60 + shake[0] + 6, 400 + shake[1] + 10), shadow)
            img.paste(uil, (60 + shake[0], 400 + shake[1]), uil)
        if crashed and t < crash + 0.12:
            img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), 0.6)
        # podpisy pod oknem
        tc = (30, 36, 60)
        PT(img, CX, 1226, "Plan: umyć kubek.", 62, fill=tc, a=vis(t, 0.2, 3.5), rise=14)
        PT(img, CX, 1226, "Mózg: „A może jeszcze…”", 58, fill=tc, a=vis(t, 3.7, crash - 0.1), rise=14)
        PT(img, CX, 1226, "Kubek nadal brudny.", 66, fill=tc, a=vis(t, crash + 0.5, 14.4), rise=14)
        PT(img, CX, 500, "Znasz to?", 84, fill=tc, a=vis(t, 14.7, DUR + 1, 0.4, 0), rise=18)
        PT(img, CX, 760, "To nie diagnoza ani porada.\nWiele osób tak ma — ADHD stwierdza tylko specjalista.", 46, fill=(64, 70, 96), heavy=False,
           a=vis(t, 15.3, DUR + 1, 0.4, 0), lh=1.35)
        return img
    sfx = [(x + 0.01, "pop", 0.55, 520 + 40 * (i % 7)) for i, x in enumerate(times[1:])]
    sfx += [(crash, "crash", 0.9), (crash + 0.9, "thud", 0.5)]
    return DUR, draw, "bounce_vinted.mp3", -5.5, sfx


# ================================================================ 5. LISTA (ADHD, czarno-żółte)
def reel_lista():
    DUR = 29.0
    Y = (255, 214, 10)
    BG = (12, 12, 14)
    GR = (48, 48, 54)
    items = [
        ("Wchodzisz do pokoju.\nZapominasz po co.", "pokoj"),
        ("Szukasz kluczy.\nMasz je w ręku.", "klucze"),
        ("Zaczynasz 10 projektów.\nSkończonych: 0.", "projekty"),
        ("6 godzin na jeden temat.\nNa ważną sprawę: 0 minut.", "hiperfokus"),
        ("Przerywasz, bo zaraz\nzapomnisz, co chciałeś\npowiedzieć.", "przerywanie"),
    ]
    T0 = 2.4
    L = 4.4
    rb = np.random.RandomState(5)
    targets = [0.12 + 0.3 * rb.rand() for _ in range(10)]

    def person(s, x, y, step, col=(255, 255, 255), look=0.0):
        s.circle(x, y - 70, 34, fill=col)
        s.line([(x, y - 36), (x, y + 40)], col, 12)
        sw = math.sin(step) * 28
        s.line([(x, y + 40), (x - sw, y + 110)], col, 12)
        s.line([(x, y + 40), (x + sw, y + 110)], col, 12)
        s.line([(x, y - 20), (x - 36, y + 20 + sw * 0.4)], col, 10)
        s.line([(x, y - 20), (x + 36, y + 20 - sw * 0.4)], col, 10)
        s.circle(x + 10 + look * 10, y - 74, 5, fill=BG)
        s.circle(x - 8 + look * 10, y - 74, 5, fill=BG)

    def illus(kind, u):
        s = SD(640, 480)
        if kind == "pokoj":
            s.rr([440, 50, 590, 440], 10, outline=Y, width=9)
            s.rect([450, 60, 580, 430], fill=(26, 26, 30))
            s.circle(560, 250, 8, fill=Y)
            k = ease(u / 1.7)
            x = lerp(70, 360, k)
            person(s, x, 290, u * 7 if u < 1.7 else 0)
            if u > 1.7:
                q = ease((u - 1.7) / 0.35)
                s.d.text((x * 2 - 4, 120 * 2), "?", font=font(int(150 * q) + 1), fill=Y, anchor="mm")
                for j in range(3):
                    a = u * 3.5 + j * 2.09
                    s.d.text(((x + math.cos(a) * 75) * 2, (190 + math.sin(a) * 40) * 2), "?", font=font(48), fill=(255, 255, 255), anchor="mm")
        elif kind == "klucze":
            person(s, 190, 290, 0, look=math.sin(u * 6))
            s.line([(190, 290 - 20), (190 + 80, 290 + 20)], (255, 255, 255), 10)
            kx, ky = 290, 318
            s.circle(kx, ky, 22, outline=Y, width=8)
            s.line([(kx + 22, ky), (kx + 90, ky)], Y, 8)
            s.line([(kx + 70, ky), (kx + 70, ky + 18)], Y, 8)
            s.line([(kx + 90, ky), (kx + 90, ky + 18)], Y, 8)
            s.rr([20, 20, 380, 90], 24, fill=(255, 255, 255))
            if u > 2.1:
                q = ease((u - 2.1) / 0.3)
                s.line([(440, 190), (kx + 100, ky - 10)], Y, 6)
                s.rr([430, 150, 620, 210], 18, fill=Y)
        elif kind == "projekty":
            for i in range(10):
                y = 20 + i * 44
                s.rr([20, y, 560, y + 28], 14, fill=GR)
                f = targets[i] * ease((u - i * 0.13) / 0.5)
                if f > 0.01:
                    s.rr([20, y, 20 + 540 * f, y + 28], 14, fill=Y)
                if u - i * 0.13 > 0.6:
                    s.line([(584, y + 4), (604, y + 24)], (230, 70, 70), 5)
                    s.line([(604, y + 4), (584, y + 24)], (230, 70, 70), 5)
        elif kind == "hiperfokus":
            s.rr([20, 100, 600, 160], 30, fill=GR)
            s.rr([20, 100, 20 + 580 * ease((u - 0.2) / 1.5), 160], 30, fill=Y)
            s.rr([20, 290, 600, 350], 30, fill=GR)
            s.rr([20, 290, 600, 350], 30, outline=(120, 120, 130), width=4)
        elif kind == "przerywanie":
            s.rr([20, 30, 420, 190], 36, fill=(70, 70, 78))
            s.poly([(70, 188), (50, 238), (120, 188)], (70, 70, 78))
            if u > 0.8:
                sh = 6 * math.sin(u * 40) * (1 if u < 1.5 else 0.3)
                s.rr([230 + sh, 250, 620 + sh, 410], 36, fill=Y)
                s.poly([(560, 408), (590, 458), (500, 408)], Y)
        return s.out()

    def draw(t):
        BOX.clear()
        img = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(img)
        # intro
        PT(img, CX, 470, "5 sytuacji,\nktóre często opisują\nosoby z ADHD", 76, a=vis(t, 0.0, T0, 0.2, 0.3), rise=20)
        d.rectangle([260, 900, 700, 912], fill=Y) if t < T0 else None
        for i, (title, kind) in enumerate(items):
            t0 = T0 + i * L
            t1 = t0 + L
            if not (t0 <= t < t1 + 0.0):
                continue
            u = t - t0
            a = clamp(u / 0.25) * clamp((t1 - t) / 0.2)
            pill = rrl(300, 70, 35, Y)
            pl = pill.copy()
            pl.putalpha(pl.getchannel("A").point(lambda v: int(v * a)))
            paste(img, pl, CX - 150, 330)
            PT(img, CX, 342, f"ADHD · {i + 1}/5", 38, fill=(12, 12, 14), a=a)
            PT(img, CX, 450, title, 60, a=a, maxw=800, rise=20, lh=1.2)
            ill = illus(kind, u)
            if a < 1:
                ill.putalpha(ill.getchannel("A").point(lambda v: int(v * a)))
            paste(img, ill, 160, 830)
            if kind == "projekty" and u > 2.4:
                PT(img, CX, 1330, "ukończonych: 0", 44, fill=Y, a=clamp((u - 2.4) / 0.3) * a)
            if kind == "hiperfokus":
                PT(img, 330, 872, "gra / serial / wątek", 36, fill=(255, 255, 255), a=a, heavy=False, track=True)
                PT(img, 270, 1062, "ważna sprawa", 36, fill=(255, 255, 255), a=a, heavy=False)
                PT(img, 690, 872, f"{int(6 * ease((u - 0.2) / 1.5))}:00 h", 38, fill=Y, a=a)
                PT(img, 690, 1062, "0:00 h", 38, fill=(150, 150, 160), a=a)
            if kind == "klucze" and u > 2.1:
                PT(img, 685, 990, "w ręku!", 38, fill=(12, 12, 14), a=clamp((u - 2.1) / 0.3) * a)
            if kind == "klucze":
                PT(img, 350, 866, "Gdzie klucze??", 34, fill=(12, 12, 14), a=a)
            if kind == "przerywanie":
                PT(img, 380, 922, "…a wczoraj w sklepie…", 32, fill=(255, 255, 255), a=a, heavy=False)
                if u > 0.8:
                    PT(img, 585, 1132, "NO WŁAŚNIE!", 46, fill=(12, 12, 14), a=a)
        t_out = T0 + 5 * L
        PT(img, CX, 470, "Wiele osób zna\nczęść z tego.", 72, fill=Y, a=vis(t, t_out, DUR + 1, 0.3, 0), rise=20)
        PT(img, CX, 780, "To jeszcze nie ADHD.", 68, a=vis(t, t_out + 0.6, DUR + 1, 0.3, 0), rise=20)
        PT(img, CX, 1000, "To nie porada ani diagnoza.\nDiagnozę stawia specjalista.", 44, fill=(190, 190, 200), heavy=False,
           a=vis(t, t_out + 1.2, DUR + 1, 0.3, 0), lh=1.35)
        PT(img, CX, 1260, "Wyślij osobie, która tak ma", 46, fill=Y, a=vis(t, t_out + 2.0, DUR + 1, 0.3, 0))
        return img
    sfx = [(T0 + i * L + 0.02, "pop", 0.7, 700) for i in range(5)] + [(T0 + 0.3 + 4 * L, "tick", 0.5)]
    sfx += [(T0 + 1.7, "ding", 0.5, 1046), (T0 + L + 2.1, "ding", 0.5, 1175), (T0 + 2 * L + 2.4, "thud", 0.5),
            (T0 + 4 * L + 0.8, "pop", 0.8, 420), (T0 + 5 * L, "whoosh", 0.4)]
    return DUR, draw, "bounce_vinted.mp3", -5.5, sfx


REELS = dict(maska=reel_maska, kolory=reel_kolory, bateria=reel_bateria, karty=reel_karty, lista=reel_lista)


def check(name, step=0.25):
    dur, draw, *_ = REELS[name]()
    bad = []
    t = 0.0
    while t < dur:
        draw(t)
        for b in BOX:
            if b[0] < XMIN or b[2] > XMAX or b[1] < YMIN or b[3] > YMAX:
                bad.append((round(t, 2), [int(x) for x in b[:4]], b[4][:24]))
        t += step
    print(f"{name:8s} napisy poza strefą: {len(bad)}  {bad[:4]}")
    return not bad


def render(name):
    dur, draw, music, gain, sfx = REELS[name]()
    silent = f"{OUT}/emo_{name}_silent.mp4"
    wav = f"{OUT}/emo_{name}_sfx.wav"
    render_silent(dur, draw, silent)
    build_sfx(sfx, dur, wav)
    mux(silent, music, gain, wav, f"{OUT}/LJ_{name}.mp4", dur)
    os.remove(silent)
    os.remove(wav)
    print("ok", name)


def still(name, ts, path):
    dur, draw, *_ = REELS[name]()
    ims = [draw(t).resize((270, 480)) for t in ts]
    sheet = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims):
        sheet.paste(im, (270 * i, 0))
    sheet.save(path)


if __name__ == "__main__":
    cmd, names = sys.argv[1], sys.argv[2:]
    if cmd == "check":
        sys.exit(0 if all([check(n) for n in names]) else 1)
    if cmd == "render":
        for n in names:
            render(n)
    if cmd == "still":
        still(names[0], [float(x) for x in names[2:]], names[1])
