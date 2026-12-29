#!/usr/bin/env python3
"""Długie filmy YT 16:9 ze scen i lektora rolek „cała lektura w 1 minutę” + „kartkówka” (29.12.2026).
Rysuje sceny z lektury_nowe.py od nowa w poziomie (bez plakietek, napisy = całe zdania, obok notatka).
  yt_dlugi.py seg <nazwa>...      -> rolki/yt_lektury/dlugie/seg/<nazwa>.mp4   (np. lalka_min lalka_kart)
  yt_dlugi.py still <nazwa> t...  -> podgląd klatek (katalog z env PODGLAD albo bieżący)
  yt_dlugi.py film <film>...      -> rolki/yt_lektury/dlugie/YT_<film>.mp4 + rozdziały .txt + miniatura .jpg
Kordian, Zemsta, Chłopi, Ferdydurke: teksty poprawione 29.12 (lektury_2027.py)."""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import anim
anim.XB = anim.BD = f"{ROOT}/tools/remotion_koc/public/Inter-ExtraBold.otf"
_mk = os.makedirs
os.makedirs = lambda *a, **k: None  # lektury.py zakłada linuksowy katalog przy imporcie
import lektury_d as D
os.makedirs = _mk
from PIL import Image, ImageDraw
from anim import font, ease
from lektury import YEL, WHITE, FLOOR_Y
from lektury_nowe import REELS
from lektury_2027 import INFO

VO = f"{ROOT}/rolki/lektury"
OUT = f"{ROOT}/rolki/yt_lektury/dlugie"
SEG = f"{OUT}/seg"
W, H, FPS = 1920, 1080, 30
BG, PAN, GREY = (18, 16, 28), (34, 30, 52), (165, 160, 195)
POMIN = set()  # lektury z błędem w tekście lektora
TYT = {"lalka": ("LALKA", "Bolesław Prus", "Lalka"), "zbrodnia": ("ZBRODNIA I KARA", "Fiodor Dostojewski", "Zbrodnia i kara"),
       "wesele": ("WESELE", "Stanisław Wyspiański", "Wesele"), "tadeusz": ("PAN TADEUSZ", "Adam Mickiewicz", "Pan Tadeusz"),
       "dziady": ("DZIADY CZ. III", "Adam Mickiewicz", "Dziady cz. III"), "antygona": ("ANTYGONA", "Sofokles", "Antygona"),
       "dzuma": ("DŻUMA", "Albert Camus", "Dżuma"), "przedwiosnie": ("PRZEDWIOŚNIE", "Stefan Żeromski", "Przedwiośnie"),
       "ferdydurke": ("FERDYDURKE", "Witold Gombrowicz", "Ferdydurke"), "tango": ("TANGO", "Sławomir Mrożek", "Tango"),
       "jadro": ("JĄDRO CIEMNOŚCI", "Joseph Conrad", "Jądro ciemności"),
       "kamienie": ("KAMIENIE NA SZANIEC", "Aleksander Kamiński", "Kamienie na szaniec"),
       "ksiaze": ("MAŁY KSIĄŻĘ", "Antoine de Saint-Exupéry", "Mały Książę"), "balladyna": ("BALLADYNA", "Juliusz Słowacki", "Balladyna"),
       "romeo": ("ROMEO I JULIA", "William Szekspir", "Romeo i Julia"), "quovadis": ("QUO VADIS", "Henryk Sienkiewicz", "Quo vadis")}
TYT.update({k: v[:3] for k, v in INFO.items()})
A = ["lalka", "zbrodnia", "wesele", "tadeusz", "dziady", "antygona"]
B = ["przedwiosnie", "ferdydurke", "tango", "dzuma", "jadro"]
C = ["kamienie", "ksiaze", "balladyna", "romeo", "quovadis"]
OBA = ("_min", "_kart")
FILMY = {  # nazwa: (tytuł na planszy, linie miniatury, lektury, części, ludziki na miniaturze)
    "matura_klasyka": ("6 lektur na maturę: streszczenia + kartkówka", ["6 LEKTUR", "NA MATURĘ"], A, OBA, [("WOKULSKI", "w", "sad"), ("IZABELA", "p", "shrug")]),
    "matura_cz2": ("5 lektur na maturę, część 2: streszczenia + kartkówka", ["5 LEKTUR", "MATURA CZ. 2"], B, OBA, [("EDEK", "br", "fight"), ("ARTUR", "b", "up")]),
    "podstawowka": ("5 lektur na sprawdzian: streszczenia + kartkówka", ["5 LEKTUR", "NA SPRAWDZIAN"], C, OBA, [("ROMEO", "b", "hold"), ("JULIA", "p", "hold")]),
    "wszystkie16": ("16 lektur: szybka powtórka", ["16 LEKTUR", "W 1 FILMIE"], A + B + C, ("_min",), [("RASKOLNIKOW", "w", "think"), ("KREON", "r", "point")]),
    "matura_cz3": ("5 lektur na maturę, część 3: streszczenia + kartkówka", ["5 LEKTUR", "MATURA CZ. 3"], ["makbet", "potop", "innyswiat", "rok1984", "zdazyc"], OBA, [("MAKBET", "r", "fight"), ("WINSTON", "b", "think")]),
    "sprawdzian_cz2": ("6 lektur na sprawdzian, część 2: streszczenia + kartkówka", ["6 LEKTUR", "SPRAWDZIAN"], ["zemsta", "wigilijna", "latarnik", "dziady2", "syzyfowe", "starymorze"], OBA, [("SCROOGE", "g", "shrug"), ("PAPKIN", "y", "up")]),
    "klasy46": ("5 lektur do klas 4–6: streszczenia + kartkówka", ["5 LEKTUR", "KLASY 4–6"], ["akademia", "placbroni", "pustynia", "hobbit", "narnia"], OBA, [("STAŚ", "b", "hold"), ("BILBO", "g", "up")]),
    "matura_cz4": ("Chłopi, Kordian, Skąpiec: streszczenia + kartkówka", ["CHŁOPI, KORDIAN", "SKĄPIEC"], ["chlopi", "kordian", "skapiec"], OBA, [("BORYNA", "br", "fight"), ("HARPAGON", "g", "hold")]),
    "pytania_matura": ("50 pytań z lektur na maturę", ["50 PYTAŃ", "NA MATURĘ"], ["lalka", "zbrodnia", "wesele", "tadeusz", "dziady", "makbet", "potop", "chlopi", "kordian", "rok1984"], ("_kart",), [("UCZEŃ", "w", "think"), ("MATURA", "y", "point")]),
    "romantyzm": ("Romantyzm: 5 lektur, streszczenia + kartkówka", ["ROMANTYZM", "5 LEKTUR"], ["tadeusz", "dziady", "kordian", "balladyna", "dziady2"], OBA, [("KORDIAN", "w", "up"), ("BALLADYNA", "p", "fight")]),
    "pytania_podstawowka": ("50 pytań z lektur ze szkoły podstawowej", ["50 PYTAŃ", "Z LEKTUR"], ["kamienie", "ksiaze", "zemsta", "wigilijna", "latarnik", "dziady2", "placbroni", "pustynia", "hobbit", "akademia"], ("_kart",), [("UCZEŃ", "b", "think"), ("KLASÓWKA", "o", "point")]),
    "dramaty": ("8 dramatów: szybka powtórka", ["8 DRAMATÓW", "POWTÓRKA"], ["antygona", "makbet", "romeo", "skapiec", "balladyna", "zemsta", "wesele", "tango"], ("_min",), [("MAKBET", "r", "fight"), ("ANTYGONA", "w", "sad")]),
}


def cut(ws, name):
    """Początek po „… w minutę.”, koniec przed „Obserwuj / Zapisz / Ile miałeś”."""
    low = [w[0].lower().strip(".,:!?") for w in ws]
    a = 0
    if name.endswith("_min") and "minutę" in low[:12]:
        a = low.index("minutę") + 1
    if name.endswith("_kart"):
        a = low.index("pytanie")
    b = next(i for i in range(len(low) * 6 // 10, len(low)) if low[i] in ("obserwuj", "zapisz") or low[i:i + 2] == ["ile", "miałeś"])
    return a, b


def chunks(ws):
    out, cur = [], []
    for w in ws:
        cur.append(w)
        n = sum(len(x[0]) + 1 for x in cur)
        if w[0][-1] in ".?!:" or n > 58 or (n > 34 and w[0][-1] == ","):
            out.append(cur)
            cur = []
    return out + ([cur] if cur else [])


def setup(name):
    ws = anim.words(f"{VO}/{name}_voice.mp3")
    i, j = cut(ws, name)
    start, end = max(0, ws[i][1] - 0.12), min(ws[j - 1][2] + 0.45, ws[j][1] - 0.03)
    keys = REELS[name][1]
    pick = D.L.scenes(ws, [(w, n, k) for k, (w, n, _) in enumerate(keys)])
    scs = [dict(k[2]) for k in keys]
    ch = chunks(ws[i:j])
    base = name.rsplit("_", 1)[0]
    kart = name.endswith("_kart")
    bg = Image.new("RGB", (1080, 1920), BG)
    bgf = bg.copy()
    d = ImageDraw.Draw(bgf)
    d.rectangle([0, FLOOR_Y, 1080, 1920], fill=(13, 11, 21))
    d.line([(0, FLOOR_Y), (1080, FLOOR_Y)], fill=(70, 64, 98), width=4)
    cache = {}

    def panel(k):
        if k in cache:
            return cache[k]
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([1150, 40, 1880, 900], radius=36, fill=PAN)
        t = TYT.get(base, (base, "", ""))
        _, sz = D.fit(d, t[0], 60, 650, 1, 34)
        d.text((1190, 100), t[0], font=font(sz), fill=YEL, anchor="lm")
        d.text((1190, 158), t[1] + (" · kartkówka" if kart else " · streszczenie"), font=font(28), fill=GREY, anchor="lm")
        y = 215
        if kart:
            seen = {}
            for s in scs[:k + 1]:
                if "q" in s:
                    seen[s["q"][0]] = (s["q"][1], s.get("a"))
            for nr, (q, a) in seen.items():
                ql, qs = D.fit(d, f"{nr}. {q}", 32, 650, 2, 24)
                for l in ql:
                    d.text((1190, y), l, font=font(qs), fill=WHITE, anchor="lt")
                    y += qs * 1.22
                if a:
                    al, s_ = D.fit(d, a, 30, 630, 2, 22)
                    for l in al:
                        d.text((1210, y + 2), l, font=font(s_), fill=D.GREEN, anchor="lt")
                        y += s_ * 1.22
                y += 18
        else:
            ns = [s["n"] for s in scs[:k + 1] if "n" in s]
            if "mat" in scs[k]:
                ns.append("ZAPAMIĘTAJ: " + " ".join(scs[k]["mat"][1]))
            rows = [D.fit(d, x, 38, 610, 3, 28) for x in ns]
            hs = [len(l) * s * 1.22 + 24 for l, s in rows]
            f = len(rows)
            while f > 0 and sum(hs[f - 1:]) < 670:
                f -= 1
            for i in range(f, len(rows)):
                now = i == len(rows) - 1
                ls, s = rows[i]
                if now:
                    d.rounded_rectangle([1172, y - 12, 1858, y + hs[i] - 14], radius=18, fill=(66, 57, 102))
                d.ellipse([1192, y + s * .3, 1208, y + s * .3 + 16], fill=YEL if now else GREY)
                for l in ls:
                    d.text((1226, y), l, font=font(s), fill=WHITE if now else (190, 186, 212), anchor="lt")
                    y += s * 1.22
                y += 24
        cache[k] = im
        return im

    def frame(T):
        t = start + T
        k, t0 = pick(t)
        sc = scs[k]
        full = any(x in sc for x in ("h", "q", "mat", "card", "v", "tab"))
        im = panel(k).copy()
        src = (bg if "q" in sc or "mat" in sc else bgf).copy()
        D.scene_fn({a: b for a, b in sc.items() if a != "n"})(ImageDraw.Draw(src), t, t0)
        z = 1 + 0.03 * min(1, max(0, t - t0) / 5) + 0.05 * (1 - ease(min(1, max(0, t - t0) / 0.3)))
        x0, y0, w, h, ow, ox = (0, 395, 920, 880, 920, 110) if full else (0, 590, 940, 766, 1080, 40)
        if "h" in sc:  # wielki napis startowy sięga wyżej niż karty
            y0, w, h = 340, 972, 930
        cx, cy, w2, h2 = x0 + w / 2, y0 + h / 2, w / z, h / z
        im.paste(src.resize((ow, 880), Image.BILINEAR, box=(cx - w2 / 2, cy - h2 / 2, cx + w2 / 2, cy + h2 / 2)), (ox, 30))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 925, W, H], fill=(12, 10, 20))
        cur = [c for c in ch if c[0][1] - 0.05 <= t]
        if cur:
            c = cur[-1]
            s = " ".join(x[0] for x in c)
            sz = 56
            while d.textlength(s, font=font(sz)) > 1780:
                sz -= 2
            f = font(sz)
            x = W / 2 - d.textlength(s, font=f) / 2
            for w_, a, b in c:
                d.text((x, 1000), w_, font=f, fill=YEL if a - 0.03 <= t else (150, 146, 172), anchor="lm")
                x += d.textlength(w_ + " ", font=f)
        return im
    return start, end, frame


ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", str(FPS), "-video_track_timescale", "15360",
       "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2"]


def enc(path, frames, n, audio):
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          *audio, *ENC, "-threads", "2", "-t", f"{n / FPS:.3f}", path], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg: " + path)


def seg(name):
    start, end, frame = setup(name)
    n = round((end - start) * FPS)
    enc(f"{SEG}/{name}.mp4", (frame(i / FPS) for i in range(n)), n,
        ["-ss", f"{start:.3f}", "-t", f"{n / FPS:.3f}", "-i", f"{VO}/{name}_voice.mp3", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11,apad"])
    print(name, round(n / FPS, 1), flush=True)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


def karta(path, gora, duzy, dol, sek):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((W / 2, 300), gora, font=font(46), fill=GREY, anchor="mm")
    _, sz = D.fit(d, duzy, 170, 1700, 1, 60)
    d.text((W / 2, 500), duzy, font=font(sz), fill=YEL, anchor="mm")
    d.text((W / 2, 690), dol, font=font(58), fill=WHITE, anchor="mm")
    n = int(sek * FPS)
    enc(path, (im for _ in range(n)), n, ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"])


def miniatura(path, linie, ile, ludzie):
    im = Image.new("RGB", (1280, 720), (22, 18, 38))
    d = ImageDraw.Draw(im)
    d.rectangle([790, 0, 1280, 720], fill=(150, 32, 48))
    d.rectangle([790, 610, 1280, 720], fill=(70, 14, 26))
    big = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    bd = ImageDraw.Draw(big)
    for x, (n, c, p) in zip((250, 680), ludzie):
        D.person(bd, x, 0.4, n, D.COL[c], pose=D.POSE[p], s=1.15, y=FLOOR_Y - 230, walk=False, ncol=YEL)
    cr = big.crop((0, 600, 940, 1290)).resize((560, 411), Image.LANCZOS)
    im.paste(cr, (755, 215), cr)
    for i, l in enumerate(linie):
        _, s = D.fit(d, l, 170, 720, 1, 60)
        d.text((40, 170 + i * 185), l, font=font(s), fill=(YEL, WHITE)[i], anchor="lm", stroke_width=8, stroke_fill=(8, 6, 14))
    d.rounded_rectangle([40, 530, 740, 640], radius=22, fill=(255, 80, 90))
    _, s = D.fit(d, ile, 58, 650, 1, 30)
    d.text((390, 585), ile, font=font(s), fill=WHITE, anchor="mm")
    im.save(path, quality=93)


def film(nm):
    tyt, linie, lek, czesci, ludzie = FILMY[nm]
    assert not POMIN & set(lek)
    lst, roz, t = [], [], 0.0
    for i, l in enumerate(lek):
        k = f"{SEG}/k_{nm}_{i}.mp4"
        karta(k, tyt, TYT[l][0], f"{i + 1} z {len(lek)} · {TYT[l][1]}", 2.0)
        roz.append((t, TYT[l][2]))
        for p in [k] + [f"{SEG}/{l}{c}.mp4" for c in czesci]:
            if p.endswith("_kart.mp4") and len(czesci) > 1:
                roz.append((t, TYT[l][2] + " – kartkówka"))
            lst.append(p)
            t += dur(p)
    k = f"{SEG}/k_{nm}_koniec.mp4"
    karta(k, "Którą lekturę zrobić następną? Napisz w komentarzu", "SUBSKRYBUJ", "Lektury w minutę", 6)
    lst.append(k)
    with open(f"{SEG}/{nm}.txt", "w", encoding="utf8") as f:
        f.write("".join(f"file '{os.path.basename(p)}'\n" for p in lst))
    o = f"{OUT}/YT_{nm}.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", f"{SEG}/{nm}.txt", "-c", "copy", "-movflags", "+faststart", o])
    with open(f"{OUT}/YT_{nm}_rozdzialy.txt", "w", encoding="utf8") as f:
        f.write("\n".join(f"{int(a) // 60}:{int(a) % 60:02d} {b}" for a, b in roz))
    miniatura(f"{OUT}/YT_{nm}_miniatura.jpg", linie, "STRESZCZENIA + KARTKÓWKA" if len(czesci) > 1 else "PYTANIA I ODPOWIEDZI" if czesci == ("_kart",) else "SZYBKA POWTÓRKA", ludzie)
    print(nm, round(dur(o), 1), round(os.path.getsize(o) / 1e6), "MB")


if __name__ == "__main__":
    os.makedirs(SEG, exist_ok=True)
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == "still":
        s, e, fr = setup(args[0])
        for x in args[1:]:
            fr(float(x)).save(f"{os.environ.get('PODGLAD', '.')}/{args[0]}_{x}.png")
        print(args[0], round(s, 2), round(e, 2))
    else:
        for a in args:
            {"seg": seg, "film": film}[cmd](a)
