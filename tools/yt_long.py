#!/usr/bin/env python3
"""VintedTips: długi film na YouTube 16:9 (1920x1080) + miniaturka 1280x720.
Film 0312: „The North Face za 62 zł – nie szukaj po polsku” (słowa po obcemu, ceny z prawdziwych zamówień rolki/zakupy).
Użycie: yt_long.py render | thumb"""
import math, os, subprocess, sys, json, unicodedata
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from anim import load_audio, ease

W, H, FPS = 1920, 1080, 30
XB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
BD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
Z = "/home/user/Filmiki/rolki/zakupy"
D = "/home/user/Filmiki/rolki/yt0312"
AUDIO = f"{D}/voice.mp3"
WHITE, GREY, PINK, TEAL, YEL, DARK = (245, 245, 245), (150, 150, 155), (255, 92, 170), (40, 200, 170), (255, 214, 60), (14, 15, 17)
_f = {}


def F(s, b=False):
    k = (s, b)
    if k not in _f:
        _f[k] = ImageFont.truetype(BD if b else XB, s)
    return _f[k]


def fit(d, s, size, maxw, bold=False):
    while d.textlength(s, font=F(size, bold)) > maxw and size > 20:
        size -= 4
    return size


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower().replace("ł", "l"))
    return "".join(c for c in s if c.isalnum())


WS = []


def T(needle, nth=1, after=-1.0):
    k = 0
    for w, a, b in WS:
        if a >= after and norm(w).startswith(norm(needle)):
            k += 1
            if k == nth:
                return a
    raise KeyError(needle)


# ---------- grafika ----------
def bg():
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H
        d.line([(0, y), (W, y)], fill=(int(24 - 10 * k), int(27 - 11 * k), int(32 - 13 * k)))
    return im


BG = None
_ph = {}


def photo(n, h):
    k = (n, h)
    if k not in _ph:
        im = Image.open(f"{Z}/zam_{n:02d}.png").convert("RGB")
        th = im.crop((48, 47, 192, 205))
        w = int(th.width * h / th.height)
        th = th.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=120, threshold=2))
        m = Image.new("L", th.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=36, fill=255)
        _ph[k] = (th, m)
    return _ph[k]


_cd = {}


def card(n, width):
    k = (n, width)
    if k not in _cd:
        im = Image.open(f"{Z}/zam_{n:02d}.png").convert("RGB")
        im = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=24, fill=255)
        _cd[k] = (im, m)
    return _cd[k]


def put_photo(img, n, cx, cy, h, t, t0, angle=0):
    th, m = photo(n, h)
    p = ease((t - t0) / 0.22)
    z = (0.88 + 0.12 * p) * (1 + 0.04 * min(1, max(0, t - t0) / 4))
    w2, h2 = int(th.width * z), int(th.height * z)
    a, mm = th.resize((w2, h2)), m.resize((w2, h2))
    if angle:
        a = a.rotate(angle, expand=True, resample=Image.BICUBIC)
        mm = mm.rotate(angle, expand=True, resample=Image.BICUBIC)
    x, y = cx - a.width // 2, cy - a.height // 2
    sh = Image.new("RGB", a.size, (4, 4, 5))
    img.paste(sh, (x + 12, y + 16), mm.filter(ImageFilter.GaussianBlur(8)))
    img.paste(a, (x, y), mm)
    return x, y, a.width, a.height


def tag(img, s, x, y, t, t0, size=96, col=PINK, angle=-8):
    k = ease((t - t0 - 0.2) / 0.2)
    if k <= 0:
        return
    f = F(int(size * (0.6 + 0.4 * k)))
    d0 = ImageDraw.Draw(img)
    tw = int(d0.textlength(s, font=f))
    pad = 30
    lay = Image.new("RGBA", (tw + 2 * pad, f.size + 2 * pad), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([0, 0, lay.width - 1, lay.height - 1], radius=26, fill=col + (255,))
    dl.text((lay.width // 2, lay.height // 2), s, font=f, fill=WHITE, anchor="mm")
    lay = lay.rotate(angle, expand=True, resample=Image.BICUBIC)
    img.paste(lay, (x - lay.width // 2, y - lay.height // 2), lay)


def flag(img, code, x, y, w=96, h=64):
    fl = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(fl)
    def cross(bgc, cc, inner=None):
        d.rectangle([0, 0, w, h], fill=bgc)
        cxx, t = int(w * 0.36), int(h * 0.22)
        d.rectangle([cxx - t // 2, 0, cxx + t // 2, h], fill=cc)
        d.rectangle([0, h // 2 - t // 2, w, h // 2 + t // 2], fill=cc)
        if inner:
            t2 = t // 2
            d.rectangle([cxx - t2 // 2, 0, cxx + t2 // 2, h], fill=inner)
            d.rectangle([0, h // 2 - t2 // 2, w, h // 2 + t2 // 2], fill=inner)
    if code == "FI": cross((255, 255, 255), (0, 53, 128))
    elif code == "DK": cross((200, 16, 46), (255, 255, 255))
    elif code == "NO": cross((186, 12, 47), (255, 255, 255), (0, 32, 91))
    elif code == "SE": cross((0, 106, 167), (254, 204, 0))
    elif code == "CZ":
        d.rectangle([0, h // 2, w, h], fill=(215, 20, 26)); d.polygon([(0, 0), (w * 0.5, h / 2), (0, h)], fill=(17, 69, 126))
    elif code == "RO":
        for i, c in enumerate([(0, 43, 127), (252, 209, 22), (206, 17, 38)]):
            d.rectangle([i * w / 3, 0, (i + 1) * w / 3, h], fill=c)
    elif code == "LT":
        for i, c in enumerate([(253, 185, 19), (0, 106, 68), (193, 39, 45)]):
            d.rectangle([0, i * h / 3, w, (i + 1) * h / 3], fill=c)
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=10, fill=255)
    img.paste(fl, (x, y), m)


def searchbar(img, x, y, w, s, t, t0, h=96, size=50, typing=True):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=(245, 245, 247))
    cx, cy = x + 52, y + h // 2
    d.ellipse([cx - 18, cy - 20, cx + 14, cy + 12], outline=(90, 90, 95), width=6)
    d.line([cx + 10, cy + 8, cx + 24, cy + 22], fill=(90, 90, 95), width=7)
    n = len(s) if not typing else int(max(0, min(len(s), (t - t0) * 16)))
    sh = s[:n]
    d.text((x + 100, cy), sh, font=F(size), fill=(20, 20, 24), anchor="lm")
    if typing and n < len(s) or int(t * 2) % 2 == 0:
        tx = x + 100 + d.textlength(sh, font=F(size)) + 6
        d.rectangle([tx, cy - size // 2, tx + 4, cy + size // 2], fill=(40, 120, 255))


# ---------- napisy dolne (frazy) ----------
PH = []


def build_phrases():
    cur = []
    for w, a, b in WS:
        cur.append((w, a, b))
        if w[-1:] in ".,:?!" or len(cur) >= 7:
            PH.append(cur); cur = []
    if cur:
        PH.append(cur)


def subtitles(img, t):
    ph = None
    for p in PH:
        if p[0][1] - 0.05 <= t <= p[-1][2] + 0.25:
            ph = p
    if not ph:
        return
    d = ImageDraw.Draw(img)
    words = [w for w, a, b in ph]
    s = " ".join(words)
    size = fit(d, s, 46, W - 240)
    f = F(size)
    tw = d.textlength(s, font=f)
    x = W / 2 - tw / 2
    y = H - 62
    band = Image.new("RGBA", (int(tw) + 60, size + 34), (0, 0, 0, 170))
    img.paste(band, (int(x) - 30, y - (size + 34) // 2), band)
    for w, a, b in ph:
        col = YEL if a - 0.02 <= t <= b + 0.1 else WHITE
        d.text((x, y), w, font=f, fill=col, anchor="lm")
        x += d.textlength(w + " ", font=f)


def chapter(img, s):
    d = ImageDraw.Draw(img)
    f = F(30)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([60, 48, 60 + tw + 44, 102], radius=27, fill=(40, 44, 52))
    d.text((82, 75), s, font=f, fill=TEAL, anchor="lm")


# ---------- sceny ----------
def scenes():
    S = []
    def item(key, n, word, tr, price, flags, chap, nth=1, sub=None):
        S.append(dict(t=T(key, nth), kind="item", n=n, word=word, tr=tr, price=price, flags=flags, chap=chap, sub=sub))
    S.append(dict(t=0, kind="intro"))
    S.append(dict(t=T("Najpierw"), kind="why"))
    S.append(dict(t=T("Zacznijmy"), kind="head", flags=["FI"], title="FINLANDIA", sub="słowa z tytułów moich zamówień"))
    c1 = "TRIK 1 · SŁOWA PO OBCEMU"
    item("Tuulitakki", 47, "tuulitakki", "wiatrówka", "62 zł", ["FI"], c1)
    item("Toppatakki", 14, "toppatakki", "kurtka pikowana", "76 zł", ["FI"], c1)
    item("Untuvatakki", 19, "untuvatakki", "kurtka puchowa", "168 zł", ["FI"], c1)
    item("takki", 37, "takki", "kurtka", "99 zł", ["FI"], c1)
    item("neule", 56, "neule", "sweter", "76 zł", ["FI"], c1)
    S.append(dict(t=T("Teraz"), kind="head", flags=["DK", "NO"], title="DANIA I NORWEGIA", sub="jakke · vinterjakke · dunjakke"))
    item("Jakke", 27, "jakke", "kurtka", "87 zł", ["DK", "NO"], c1)
    item("Vinterjakke", 32, "vinterjakke", "kurtka zimowa", "118 zł", ["DK", "NO"], c1)
    item("Dunjakke", 49, "dunjakke", "kurtka puchowa", "211 zł", ["DK", "NO"], c1)
    item("Dunvest", 20, "dunvest", "kamizelka puchowa", "87 zł", ["DK", "NO"], c1)
    item("Sort", 15, "sort", "czarny (kolor!)", "112 zł", ["DK"], c1)
    item("Szwecji", 36, "tröja", "sweter", "65 zł", ["SE"], c1)
    item("Gröna", 10, "gröna · strl", "zielone · rozmiar", "310 zł", ["SE"], c1)
    item("Dalej", 52, "bunda", "kurtka", "103 zł", ["CZ"], c1)
    S[-1]["word2"] = (T("přechodová"), "přechodová bunda", "kurtka przejściowa")
    item("rumuńsku", 50, "jachetă", "kurtka", "106 zł", ["RO"], c1)
    item("litewsku", 7, "džemperis", "sweter", "109 zł", ["LT"], c1)
    c2 = "TRIK 2 · PISOWNIA MARKI"
    S.append(dict(t=T("Drugi"), kind="head", flags=[], title="TRIK 2", sub="pisownia marki"))
    S.append(dict(t=T("tytule") - 1.8, kind="search", n=53, q="kurtka tnf", price="116 zł", chap=c2))
    S.append(dict(t=T("PeakPerformance"), kind="search", n=50, q="PeakPerformance", price="106 zł", chap=c2))
    S.append(dict(t=T("każdą") - 0.5, kind="variants", chap=c2))
    c3 = "TRIK 3 · ROZMIARY DZIECIĘCE"
    S.append(dict(t=T("Trzeci"), kind="head", flags=[], title="TRIK 3", sub="rozmiary dziecięce"))
    item("dziecięca", 8, "dziecięca", "kurtka zimowa TNF", "68 zł", [], c3)
    S[-1]["t"] -= 1.6
    item("Helium", 57, "junior", "Peak Performance Helium", "96 zł", [], c3)
    S.append(dict(t=T("Duże"), kind="xs", chap=c3))
    S.append(dict(t=T("koniec"), kind="howto", chap="JAK TO USTAWIĆ"))
    S.append(dict(t=T("Napisz"), kind="cta"))
    S.sort(key=lambda s: s["t"])
    return S


def draw_item(img, s, t):
    d = ImageDraw.Draw(img)
    t0 = s["t"]
    put_photo(img, s["n"], 520, 545, 780, t, t0)
    tag(img, s["price"], 760, 900, t, t0, size=92)
    k = ease((t - t0) / 0.25)
    x0 = 980
    fx = x0
    for c in s["flags"]:
        flag(img, c, fx, 200, 84, 56); fx += 100
    word, tr = s["word"], s["tr"]
    if s.get("word2") and t >= s["word2"][0]:
        word, tr = s["word2"][1], s["word2"][2]
    size = fit(d, word, 132, 860)
    d.text((x0 + int(40 * (1 - k)), 380), word, font=F(size), fill=YEL, anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((x0, 500), "= " + tr, font=F(fit(d, "= " + tr, 66, 860)), fill=WHITE, anchor="lm")
    cd, m = card(s["n"], 860)
    if t - t0 > 0.5:
        img.paste(cd, (x0, 600), m)
        d.text((x0, 600 + cd.height + 30), "↑ moje prawdziwe zamówienie", font=F(30, True), fill=GREY, anchor="lm")


def draw_intro(img, t):
    d = ImageDraw.Draw(img)
    put_photo(img, 47, 330, 560, 620, t, 0.0, angle=6)
    put_photo(img, 49, 830, 520, 620, t, 0.6, angle=-5)
    tag(img, "62 zł", 230, 850, t, 0.0, 100)
    tag(img, "211 zł", 1010, 800, t, 0.6, 100, col=TEAL)
    k = ease(t / 0.3)
    d.text((1490, 300), "THE NORTH FACE", font=F(int(78 * (0.85 + 0.15 * k))), fill=WHITE, anchor="mm")
    d.text((1490, 420), "62–211 zł", font=F(int(130 * (0.85 + 0.15 * k))), fill=YEL, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    try:
        t1 = T("Żadnej")
    except KeyError:
        t1 = 3
    if t >= t1:
        d.text((1490, 560), "NIE SZUKAŁEM", font=F(70), fill=WHITE, anchor="mm")
        d.text((1490, 650), "PO POLSKU", font=F(96), fill=PINK, anchor="mm")
    t2 = T("Wszystkie")
    if t >= t2:
        cd, m = card(47, 760)
        img.paste(cd, (1110, 760), m)


def draw_why(img, s, t):
    d = ImageDraw.Draw(img)
    t0 = s["t"]
    chapter(img, "DLACZEGO TO DZIAŁA")
    d.text((W // 2, 200), "Vinted = oferty z całej Europy", font=F(72), fill=WHITE, anchor="mm")
    searchbar(img, 260, 330, 1400, "kurtka north face", t, t0 + 0.3)
    try:
        tm = T("większość", after=t0)
    except KeyError:
        tm = t0 + 4
    if t >= tm:
        d.text((W // 2, 490), "tak szuka prawie każdy  →  ogromna konkurencja", font=F(46, True), fill=(255, 120, 120), anchor="mm")
    try:
        tl = T("widzi", after=t0)
    except KeyError:
        tl = t0 + 7
    if t >= tl:
        qs = ["tuulitakki north face", "jakke north face", "bunda north face"]
        for i, q in enumerate(qs):
            if t >= tl + i * 0.35:
                searchbar(img, 260 + i * 40, 580 + i * 120, 1000, q, t, tl + i * 0.35, h=88, size=44, typing=False)
        if t >= tl + 1.2:
            d.text((1600, 760), "mniej osób", font=F(56), fill=TEAL, anchor="mm")
            d.text((1600, 830), "= lepsza cena", font=F(56), fill=TEAL, anchor="mm")


def draw_head(img, s, t):
    d = ImageDraw.Draw(img)
    k = ease((t - s["t"]) / 0.3)
    fl = s["flags"]
    fx = W // 2 - (len(fl) * 170 - 20) // 2
    for c in fl:
        flag(img, c, fx, 300, 150, 100); fx += 170
    d.text((W // 2, 520), s["title"], font=F(int(140 * (0.8 + 0.2 * k))), fill=YEL, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((W // 2, 650), s["sub"], font=F(56, True), fill=WHITE, anchor="mm")


def draw_search(img, s, t):
    d = ImageDraw.Draw(img)
    t0 = s["t"]
    chapter(img, s["chap"])
    searchbar(img, 980, 230, 860, s["q"], t, t0 + 0.2, h=104, size=54)
    put_photo(img, s["n"], 520, 545, 780, t, t0)
    tag(img, s["price"], 760, 900, t, t0, size=92)
    d.text((980, 420), "tak było w tytule", font=F(54, True), fill=WHITE, anchor="lm")
    cd, m = card(s["n"], 860)
    if t - t0 > 0.6:
        img.paste(cd, (980, 520), m)


def draw_variants(img, s, t):
    d = ImageDraw.Draw(img)
    chapter(img, s["chap"])
    d.text((W // 2, 220), "Wpisuj KAŻDĄ wersję nazwy:", font=F(72), fill=WHITE, anchor="mm")
    vs = ["The North Face", "north face", "tnf", "thenorthface", "Peak Performance", "PeakPerformance"]
    for i, v in enumerate(vs):
        if t >= s["t"] + 0.5 + i * 0.45:
            x = 300 if i % 2 == 0 else 1000
            searchbar(img, x, 360 + (i // 2) * 150, 620, v, t, 0, h=96, size=48, typing=False)


def draw_xs(img, s, t):
    d = ImageDraw.Draw(img)
    chapter(img, s["chap"])
    k = ease((t - s["t"]) / 0.3)
    d.text((W // 2 - 300, 470), "164", font=F(int(240 * (0.8 + 0.2 * k))), fill=YEL, anchor="mm")
    d.text((W // 2, 470), "≈", font=F(160), fill=WHITE, anchor="mm")
    d.text((W // 2 + 300, 470), "XS", font=F(int(240 * (0.8 + 0.2 * k))), fill=TEAL, anchor="mm")
    try:
        ta = T("ale", after=s["t"])
    except KeyError:
        ta = s["t"] + 3
    if t >= ta:
        d.text((W // 2, 720), "zawsze sprawdź wymiary w opisie", font=F(64, True), fill=WHITE, anchor="mm")


def draw_howto(img, s, t):
    d = ImageDraw.Draw(img)
    chapter(img, s["chap"])
    steps = [("Wpisz", "marka + słowo po obcemu"), ("rozmiar", "ustaw rozmiar i maks. cenę"),
             ("posortuj", "sortuj: od najnowszych"), ("zapisz", "zapisz wyszukiwanie 🔔")]
    d.text((W // 2, 190), "Ustaw raz, a okazje przyjdą same", font=F(70), fill=WHITE, anchor="mm")
    for i, (key, lab) in enumerate(steps):
        try:
            ts = T(key, after=s["t"])
        except KeyError:
            ts = s["t"] + 1 + i
        if t >= ts:
            y = 330 + i * 150
            k = ease((t - ts) / 0.25)
            d.rounded_rectangle([420, y, 1500, y + 116], radius=30, fill=(36, 40, 48))
            d.ellipse([450, y + 20, 526, y + 96], fill=TEAL)
            d.text((488, y + 58), str(i + 1), font=F(48), fill=DARK, anchor="mm")
            d.text((570 + int(30 * (1 - k)), y + 58), lab, font=F(56, True), fill=WHITE, anchor="lm")


def draw_cta(img, s, t):
    d = ImageDraw.Draw(img)
    k = ease((t - s["t"]) / 0.3)
    d.text((W // 2, 300), "NAPISZ W KOMENTARZU", font=F(70), fill=WHITE, anchor="mm")
    d.text((W // 2, 470), "„SŁOWA”", font=F(int(200 * (0.8 + 0.2 * k))), fill=YEL, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    d.text((W // 2, 620), "wyślę Ci listę 40 słów z różnych krajów", font=F(54, True), fill=WHITE, anchor="mm")
    try:
        ts = T("subskrybuj", after=s["t"])
    except KeyError:
        ts = s["t"] + 4
    if t >= ts:
        k2 = ease((t - ts) / 0.25)
        bw = int(520 * (0.8 + 0.2 * k2))
        d.rounded_rectangle([W // 2 - bw // 2, 740, W // 2 + bw // 2, 860], radius=24, fill=(230, 33, 23))
        d.text((W // 2, 800), "SUBSKRYBUJ", font=F(int(64 * (0.8 + 0.2 * k2))), fill=WHITE, anchor="mm")


def render():
    global BG
    BG = bg()
    S = scenes()
    build_phrases()
    dur = WS[-1][2] + 1.6
    out = f"{D}/yt_raw.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", AUDIO, "-af", "apad", "-t", f"{dur:.2f}",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    nf = int(dur * FPS)
    for fi in range(nf):
        t = fi / FPS
        img = BG.copy()
        cur = S[0]
        for s in S:
            if s["t"] <= t:
                cur = s
        k = cur["kind"]
        if k == "intro": draw_intro(img, t)
        elif k == "why": draw_why(img, cur, t)
        elif k == "head": draw_head(img, cur, t)
        elif k == "item":
            chapter(img, cur["chap"]); draw_item(img, cur, t)
        elif k == "search": draw_search(img, cur, t)
        elif k == "variants": draw_variants(img, cur, t)
        elif k == "xs": draw_xs(img, cur, t)
        elif k == "howto": draw_howto(img, cur, t)
        elif k == "cta": draw_cta(img, cur, t)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, int(W * t / dur), 8], fill=PINK)
        subtitles(img, t)
        ff.stdin.write(img.tobytes())
    ff.stdin.close(); ff.wait()
    chaps = [(0, "Intro: The North Face za 62–211 zł")]
    names = {"why": "Dlaczego to działa", "FINLANDIA": "Finlandia: tuulitakki, toppatakki, untuvatakki, neule",
             "DANIA I NORWEGIA": "Dania i Norwegia: jakke, vinterjakke, dunjakke, dunvest, sort",
             "TRIK 2": "Trik 2: pisownia marki (tnf, PeakPerformance)", "TRIK 3": "Trik 3: rozmiary dziecięce",
             "howto": "Jak ustawić wyszukiwanie", "cta": "Lista 40 słów"}
    for s in S:
        key = s.get("title") or s["kind"]
        if key in names:
            chaps.append((s["t"], names[key]))
    i = [n for _, n in chaps].index("Dania i Norwegia: jakke, vinterjakke, dunjakke, dunvest, sort")
    chaps.insert(i + 1, (T("Szwecji"), "Szwecja: tröja, gröna, strl"))
    chaps.insert(i + 2, (T("Dalej"), "Czechy, Rumunia, Litwa: bunda, jachetă, džemperis"))
    json.dump(chaps, open(f"{D}/chapters.json", "w"), ensure_ascii=False)
    print(out, dur)


def thumb():
    im = Image.new("RGB", (1280, 720))
    d = ImageDraw.Draw(im)
    for y in range(720):
        k = y / 720
        d.line([(0, y), (1280, y)], fill=(int(30 - 14 * k), int(34 - 16 * k), int(42 - 20 * k)))
    global W, H
    for n, cx, cy, h, ang in [(49, 470, 400, 520, -6), (47, 230, 380, 470, 7)]:
        th, m = photo(n, h)
        a = th.rotate(ang, expand=True, resample=Image.BICUBIC)
        mm = m.rotate(ang, expand=True, resample=Image.BICUBIC)
        sh = Image.new("RGB", a.size, (0, 0, 0))
        im.paste(sh, (cx - a.width // 2 + 14, cy - a.height // 2 + 18), mm.filter(ImageFilter.GaussianBlur(10)))
        im.paste(a, (cx - a.width // 2, cy - a.height // 2), mm)
    tag(im, "62 zł", 250, 600, 9, 0, size=96, col=PINK, angle=8)
    tag(im, "211 zł", 560, 640, 9, 0, size=80, col=TEAL, angle=-6)
    x = 1000
    d.text((x, 120), "NIE SZUKAJ", font=F(fit(d, "NIE SZUKAJ", 104, 500)), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    d.text((x, 245), "PO POLSKU", font=F(fit(d, "PO POLSKU", 112, 500)), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    flag(im, "FI", 760, 340, 96, 64); flag(im, "DK", 872, 340, 96, 64); flag(im, "SE", 984, 340, 96, 64); flag(im, "CZ", 1096, 340, 96, 64)
    searchbar(im, 740, 440, 520, "tuulitakki", 9, 0, h=92, size=50, typing=False)
    d.text((x, 600), "THE NORTH FACE", font=F(58), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    d.text((x, 665), "na Vinted", font=F(46, True), fill=GREY, anchor="mm")
    im.save(f"{D}/miniaturka.jpg", quality=92)
    print(f"{D}/miniaturka.jpg")


if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    if sys.argv[1] == "render":
        WS[:] = json.load(open(os.path.splitext(AUDIO)[0] + "_words.json"))
        render()
    else:
        thumb()
