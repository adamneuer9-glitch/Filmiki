"""Shared helpers for programmatic 2D TikTok reels (1080x1920, 30 fps).

- stickman(): thick grey stick figures (GłódSukcesu style)
- flat_boy(): flat-vector narrator bust with audio-driven mouth (VintedTips style)
- words(): word-level timestamps via faster-whisper (cached to *_words.json)
- render(): frame loop piped to ffmpeg with the voiceover
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
XB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
BD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
if not os.path.exists(XB):  # Windows: czcionka z repo
    XB = BD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "remotion_koc", "public", "Inter-ExtraBold.otf")
_fonts = {}


def font(size, bold=False):
    k = (size, bold)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(BD if bold else XB, size)
    return _fonts[k]


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def load_audio(path):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(raw, np.float32)


def rms_track(audio):
    hop = SR // FPS
    r = np.array([np.sqrt(np.mean(audio[i:i + hop] ** 2)) for i in range(0, len(audio), hop)])
    return np.convolve(r / (r.max() + 1e-9), np.ones(3) / 3, "same")


def words(audio_path):
    cache = os.path.splitext(audio_path)[0] + "_words.json"
    if os.path.exists(cache):
        return json.load(open(cache))
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(_pcm16k(audio_path), language="pl", word_timestamps=True)
    ws = [(w.word.strip(), round(w.start, 2), round(w.end, 2)) for s in segs for w in s.words]
    json.dump(ws, open(cache, "w"), ensure_ascii=False)
    return ws


def _pcm16k(path):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"])
    return np.frombuffer(raw, np.float32)


def find(ws, needle, nth=1, default=None):
    """Start time of the nth word whose normalized text starts with needle."""
    import unicodedata
    def n(s):
        s = unicodedata.normalize("NFKD", s.lower().replace("ł", "l"))
        return "".join(c for c in s if c.isalnum())
    k = 0
    for w, a, b in ws:
        if n(w).startswith(n(needle)):
            k += 1
            if k == nth:
                return a
    return default


def text(d, xy, s, size, fill, anchor="mm", stroke=0, stroke_fill=(0, 0, 0), bold=False):
    d.text(xy, s, font=font(size, bold), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill)


def word_pop(img, ws, t, y, color, stroke_fill=(20, 20, 20), size=118, upper=True):
    """Big single-word caption that pops on each spoken word."""
    cur = None
    for w, a, b in ws:
        if a - 0.02 <= t <= b + 0.12:
            cur = (w, a)
    if not cur:
        return
    w, a = cur
    w = w.strip(".,!?…:;\"„”")
    if not w:
        return
    if upper:
        w = w.upper()
    s = 0.7 + 0.3 * ease((t - a) / 0.09)
    sz = int(size * s)
    f = font(sz)
    d = ImageDraw.Draw(img)
    while d.textlength(w, font=f) > W - 100 and sz > 40:
        sz -= 6
        f = font(sz)
    d.text((W // 2, y), w, font=f, fill=color, anchor="mm", stroke_width=max(4, sz // 14), stroke_fill=stroke_fill)


# ---------------- stick figures ----------------
def _pt(x, y, ang, ln):
    return x + ln * math.sin(ang), y + ln * math.cos(ang)


def stickman(d, x, y, s=1.0, color=(205, 205, 205), pose=None, width=None):
    """x,y = hip point. Angles in radians from straight down (0 = down, pi = up).
    pose keys: torso (lean), la, ra (upper arm), lae, rae (elbow add), ll, rl, lle, rle"""
    p = dict(torso=0, la=0.35, ra=-0.35, lae=0, rae=0, ll=0.18, rl=-0.18, lle=0, rle=0)
    if pose:
        p.update(pose)
    lw = int((width or 22) * s)
    tl, al, ll, hr = 150 * s, 82 * s, 98 * s, 46 * s
    sx, sy = _pt(x, y, math.pi + p["torso"], tl)  # shoulder
    hx, hy = _pt(sx, sy, math.pi + p["torso"], hr + 10 * s)
    d.line([(x, y), (sx, sy)], fill=color, width=lw)
    for a, e in ((p["la"], p["lae"]), (p["ra"], p["rae"])):
        ex, ey = _pt(sx, sy, a, al)
        wx, wy = _pt(ex, ey, a + e, al)
        d.line([(sx, sy), (ex, ey), (wx, wy)], fill=color, width=lw, joint="curve")
        d.ellipse([wx - lw / 2, wy - lw / 2, wx + lw / 2, wy + lw / 2], fill=color)
    for a, e in ((p["ll"], p["lle"]), (p["rl"], p["rle"])):
        kx, ky = _pt(x, y, a, ll)
        fx, fy = _pt(kx, ky, a + e, ll)
        d.line([(x, y), (kx, ky), (fx, fy)], fill=color, width=lw, joint="curve")
        d.ellipse([fx - lw / 2, fy - lw / 2, fx + lw / 2, fy + lw / 2], fill=color)
    for px, py in ((x, y), (sx, sy)):
        d.ellipse([px - lw / 2, py - lw / 2, px + lw / 2, py + lw / 2], fill=color)
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=color)
    return (hx, hy, hr)


# ---------------- flat narrator ----------------
def flat_boy(img, cx, cy, s, mouth, blink=False, hoodie=(28, 64, 58), hair=(30, 26, 24)):
    d = ImageDraw.Draw(img)
    skin, skin_d = (236, 196, 168), (214, 168, 140)
    # body / hoodie
    d.rounded_rectangle([cx - 250 * s, cy + 170 * s, cx + 250 * s, cy + 520 * s], radius=int(150 * s), fill=hoodie)
    d.ellipse([cx - 150 * s, cy + 120 * s, cx + 150 * s, cy + 260 * s], fill=tuple(int(c * 0.75) for c in hoodie))
    d.line([(cx - 40 * s, cy + 220 * s), (cx - 48 * s, cy + 330 * s)], fill=(235, 235, 235), width=int(8 * s))
    d.line([(cx + 40 * s, cy + 220 * s), (cx + 48 * s, cy + 330 * s)], fill=(235, 235, 235), width=int(8 * s))
    # neck + head
    d.rectangle([cx - 45 * s, cy + 90 * s, cx + 45 * s, cy + 190 * s], fill=skin_d)
    d.ellipse([cx - 135 * s, cy - 160 * s, cx + 135 * s, cy + 165 * s], fill=skin)
    d.ellipse([cx - 160 * s, cy - 10 * s, cx - 110 * s, cy + 60 * s], fill=skin)
    d.ellipse([cx + 110 * s, cy - 10 * s, cx + 160 * s, cy + 60 * s], fill=skin)
    # hair (spiky fringe)
    pts = [(cx - 145 * s, cy - 20 * s), (cx - 150 * s, cy - 120 * s), (cx - 60 * s, cy - 200 * s), (cx + 70 * s, cy - 195 * s),
           (cx + 150 * s, cy - 110 * s), (cx + 142 * s, cy - 20 * s), (cx + 110 * s, cy - 80 * s), (cx + 60 * s, cy - 60 * s),
           (cx + 20 * s, cy - 95 * s), (cx - 30 * s, cy - 60 * s), (cx - 70 * s, cy - 95 * s), (cx - 115 * s, cy - 60 * s)]
    d.polygon(pts, fill=hair)
    # brows, eyes
    for sx in (-1, 1):
        ex = cx + sx * 55 * s
        d.line([(ex - 32 * s, cy - 38 * s), (ex + 30 * s, cy - 44 * s)], fill=hair, width=int(11 * s))
        if blink:
            d.line([(ex - 20 * s, cy + 2 * s), (ex + 20 * s, cy + 2 * s)], fill=(40, 30, 30), width=int(6 * s))
        else:
            d.ellipse([ex - 22 * s, cy - 18 * s, ex + 22 * s, cy + 20 * s], fill=(255, 255, 255))
            d.ellipse([ex - 11 * s, cy - 8 * s, ex + 11 * s, cy + 14 * s], fill=(55, 40, 35))
    d.line([(cx, cy + 10 * s), (cx - 12 * s, cy + 50 * s), (cx + 6 * s, cy + 55 * s)], fill=skin_d, width=int(6 * s))
    # mouth
    mo = max(0.0, min(1.0, mouth))
    mw, mh = 46 * s, 6 * s + 44 * s * mo
    d.rounded_rectangle([cx - mw, cy + 82 * s - mh / 2, cx + mw, cy + 82 * s + mh / 2], radius=int(min(mw, mh) / 2 + 1),
                        fill=(120, 40, 45))
    if mo > 0.35:
        d.rectangle([cx - mw * 0.7, cy + 82 * s - mh / 2 + 2, cx + mw * 0.7, cy + 82 * s - mh / 2 + 10 * s], fill=(250, 250, 250))
    # cheeks
    for sx in (-1, 1):
        d.ellipse([cx + sx * 90 * s - 22 * s, cy + 40 * s, cx + sx * 90 * s + 22 * s, cy + 62 * s], fill=(242, 160, 150))


def render(duration, draw, audio_path, out, tail=0.6):
    audio = load_audio(audio_path)
    rms = rms_track(audio)
    total = duration + tail
    nf = int(total * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", audio_path, "-af", "apad", "-t", f"{total:.2f}",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for fi in range(nf):
        t = fi / FPS
        r = float(rms[fi]) if fi < len(rms) else 0.0
        img = draw(t, r)
        ff.stdin.write(img.convert("RGB").tobytes())
    ff.stdin.close()
    ff.wait()
    print(out, f"{total:.1f}s")
