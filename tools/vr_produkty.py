#!/usr/bin/env python3
"""Karty produktu Vintage Room: elegancka prezentacja rzeczy ze sklepu (zdjecia z vintageroom.pl).
Uzycie: VR_IMG=<folder ze zdjeciami ID_nazwa.webp> python3 tools/vr_produkty.py [id|all|dostawa]
Zdjecia: https://vintageroom.pl/environment/cache/images/productGfx_<gid>_0_0/<nazwa>.webp (lista w galerii produktu).
Bez muzyki (cicha sciezka), napisy w strefie bezpiecznej TikToka (x 90-900, y 250-1480)."""
import os, sys, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.environ.get("VR_IMG", "/tmp/claude-0/s/464229715848/scratchpad/site/img")
OUT = os.path.join(ROOT, "rolki/vintageroom/produkty"); os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 30
GREEN, CREAM, GOLD, INK = (18, 48, 36), (246, 238, 220), (226, 186, 96), (12, 16, 14)
FD = "/usr/share/fonts/opentype/inter/"
F = lambda name, s: ImageFont.truetype(FD + name + ".otf", s)
# id: (marka, nazwa, rozmiar, wymiary, cena, [zdjecia: poglądowe, cale, detal, metka], prefiks pliku)
P = {
 "139": ("COS", "Golf w ażurowe kropki", "S", "", 179, ["golf-1", "golf-2"]),
 "140": ("NIKE", "FC Barcelona · Messi 10", "sezon 2009/10", "koszulka domowa, oryginał", 499, ["messi-1", "messi-2", "messi-3"]),
 "141": ("POLO RALPH LAUREN", "Sweter z flagą USA", "", "flaga wrabiana, nie nadruk", 199, ["flaga-1", "flaga-2", "flaga-3"]),
 "142": ("LACOSTE SPORT", "Bluza z kapturem", "XXL", "pacha–pacha 59 cm · długość 70 cm", 149, ["lac-model", "lac-01", "lac-05", "lac-06"]),
 "143": ("POLO RALPH LAUREN", "Sweter half zip", "S", "pacha–pacha 51 cm · długość 64 cm", 159, ["polo-model", "polo-01", "polo-02"]),
 "144": ("POLO RALPH LAUREN", "Sweter warkocz kremowy", "XL", "pacha–pacha 63 cm · długość 70 cm", 199, ["rlk-00-kostka", "rlk-01", "rlk-02-logo", "rlk-07-metka"]),
 "145": ("CARHARTT WIP", "Milner Shirt Jac", "S", "pacha–pacha 54 cm · długość 75 cm", 189, ["car-00-kostka", "car-01", "car-07", "car-04"]),
 "146": ("POLO RALPH LAUREN", "Sweter warkocz turkusowy", "XS", "pacha–pacha 44 cm · długość 58 cm", 179, ["rlt-00-kostka", "rlt-01", "rlt-04"]),
 "147": ("PEAK PERFORMANCE", "Frost Down Hood", "S", "pacha–pacha 47 cm · długość 61 cm", 249, ["pp-00", "pp-01", "pp-06", "pp-08"]),
 "148": ("POLO RALPH LAUREN", "Sweter warkocz czarny", "M", "pacha–pacha 54 cm · długość 65 cm", 189, ["rlb-00", "rlb-01", "rlb-07"]),
 "149": ("PEAK PERFORMANCE", "Argon Light Hood", "XL", "pacha–pacha 56 cm · długość 69 cm", 229, ["ppr-00", "ppr-01", "ppr-03", "ppr-05"]),
 "150": ("POLO RALPH LAUREN", "Bluza z kapturem szara", "XL", "pacha–pacha 63 cm · długość 67 cm", 169, ["rlh-00", "rlh-01", "rlh-05", "rlh-07"]),
 "151": ("POLO RALPH LAUREN", "Bluza z kapturem granatowa", "M", "pacha–pacha 58 cm · długość 62 cm", 159, ["rln-00", "rln-01", "rln-04", "rln-05"]),
 "152": ("PEAK PERFORMANCE", "Argon Light Jacket", "M", "pacha–pacha 58 cm · długość 69 cm", 239, ["ppb-00", "ppb-01", "ppb-05", "ppb-07"]),
 "153": ("POLO RALPH LAUREN", "Sweter warkocz miętowy", "XL", "pacha–pacha 60 cm · długość 61 cm", 179, ["rlm-00", "rlm-01", "rlm-02", "rlm-03"]),
 "154": ("GANNI", "Sweter w paski", "M", "pacha–pacha 45 cm · długość 56 cm", 189, ["gan-00", "gan-01", "gan-05", "gan-06"]),
}
SLUG = {"139": "cos_golf", "140": "nike_messi", "141": "rl_flaga", "142": "lacoste_bluza", "143": "rl_half_zip", "144": "rl_warkocz_krem", "145": "carhartt_milner",
        "146": "rl_warkocz_turkus", "147": "pp_frost_down", "148": "rl_warkocz_czarny", "149": "pp_argon_bordo", "150": "rl_bluza_szara", "151": "rl_bluza_granat",
        "152": "pp_argon_czarna", "153": "rl_warkocz_mieta", "154": "ganni_paski"}
ease = lambda t: 1 - (1 - min(max(t, 0), 1)) ** 3
def load(pid, nm): return Image.open(os.path.join(IMG, f"{pid}_{nm}.webp")).convert("RGB")
def cover(im, w, h, zoom=1.0, cx=0.5, cy=0.5):
    s = max(w / im.width, h / im.height) * zoom; nw, nh = int(im.width * s) + 1, int(im.height * s) + 1
    im = im.resize((nw, nh), Image.BICUBIC); x = int((nw - w) * cx); y = int((nh - h) * cy); return im.crop((x, y, x + w, y + h))
def rounded(w, h, r):
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); return m
def spaced(d, xy, text, font, fill, sp=6, anchor="l"):
    wt = sum(d.textlength(c, font=font) + sp for c in text) - sp; x = xy[0] - (wt / 2 if anchor == "m" else 0)
    for c in text: d.text((x, xy[1]), c, font=font, fill=fill); x += d.textlength(c, font=font) + sp
    return wt
CX, CY, CW, CH = 60, 250, 960, 1280     # karta ze zdjeciem
def bg_for(im):
    b = cover(im, W, H, 1.15).filter(ImageFilter.GaussianBlur(40)); b = Image.blend(b, Image.new("RGB", (W, H), GREEN), 0.72)
    return b
def text_layer(prod, labels):
    """statyczna warstwa napisow karty (RGBA)"""
    brand, name, size, dims, price = prod[:5]
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    g = Image.new("L", (1, 520)); g.putdata([int(235 * (y / 519) ** 1.4) for y in range(520)])
    grad = Image.new("RGBA", (CW, 520), INK + (0,)); grad.putalpha(g.resize((CW, 520))); grad.putalpha(Image.composite(grad.getchannel("A"), Image.new("L", (CW, 520), 0), rounded(CW, 520 + 60, 44).crop((0, 60, CW, 580))))
    L.alpha_composite(grad, (CX, CY + CH - 520))
    x = CX + 48; y = CY + CH - 300
    spaced(d, (x, y), brand, F("Inter-Bold", 30), GOLD, 7); y += 50
    fs = 66; fn = F("InterDisplay-Black", fs)
    while d.textlength(name, font=fn) > 740 and fs > 44: fs -= 2; fn = F("InterDisplay-Black", fs)
    d.text((x, y), name, font=fn, fill=CREAM); y += fs + 26
    cx_ = x
    for t in ([f"Rozmiar {size}"] if size and len(size) < 5 else ([size] if size else [])) + ["Stan bardzo dobry", "1 sztuka"]:
        f2 = F("Inter-SemiBold", 30); tw = d.textlength(t, font=f2)
        d.rounded_rectangle((cx_, y, cx_ + tw + 36, y + 54), 27, outline=CREAM + (150,), width=2); d.text((cx_ + 18, y + 27), t, font=f2, fill=CREAM, anchor="lm"); cx_ += tw + 50
    y += 76
    if dims: d.text((x, y), dims, font=F("Inter-Medium", 30), fill=CREAM + (215,))
    # cena
    pt = f"{price} zł"; fp = F("InterDisplay-Black", 58); tw = d.textlength(pt, font=fp); px = CX + CW - 40 - tw - 56
    d.rounded_rectangle((px, CY + 96, px + tw + 56, CY + 96 + 92), 46, fill=GOLD); d.text((px + 28, CY + 96 + 46), pt, font=fp, fill=INK, anchor="lm")
    # marka sklepu
    spaced(d, (W / 2, 168), "VINTAGE ROOM", F("Inter-Bold", 34), CREAM, 12, "m")
    d.line((W / 2 - 60, 222, W / 2 + 60, 222), fill=GOLD, width=3)
    return L
def render(pid):
    prod = P[pid]; shots = prod[5]
    ims = [load(pid, n) for n in shots]
    durs = [2.4, 2.2] + [1.6] * (len(ims) - 2) + [2.0]; ims.append(ims[1 if len(ims) > 1 else 0])
    labels = ["zdjęcie poglądowe", "ten egzemplarz"] + ["detal", "metka"][:len(shots) - 2] + ["ten egzemplarz"]
    if pid in ("139", "140", "141"): labels[0] = "na sylwetce"
    T = sum(durs); N = int(T * FPS); starts = np.cumsum([0] + durs)
    bgs = [bg_for(i) for i in ims]; TL = text_layer(prod, labels); mask = rounded(CW, CH, 44)
    out = os.path.join(OUT, f"VP{pid}_{SLUG[pid]}.mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                           "-shortest", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    XF = 0.3
    def shot(k, t):          # t: czas w ujeciu
        u = t / durs[k]; z = 1.04 + 0.07 * u if k % 2 == 0 else 1.11 - 0.07 * u
        fr = bgs[k].copy(); fr.paste(cover(ims[k], CW, CH, z, 0.5, 0.45), (CX, CY), mask); return fr
    fl = F("Inter-SemiBold", 28); fe = F("InterDisplay-Black", 54)
    for n in range(N):
        t = n / FPS; k = int(np.searchsorted(starts, t, side="right") - 1); k = min(k, len(durs) - 1); lt = t - starts[k]
        fr = shot(k, lt)
        if k > 0 and lt < XF: fr = Image.blend(shot(k - 1, durs[k - 1] + lt), fr, ease(lt / XF))
        fr = fr.convert("RGBA")
        a = ease(t / 0.7)       # wjazd napisow
        if a < 1:
            tl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); tl.alpha_composite(TL, (0, int(40 * (1 - a)))); tl.putalpha(tl.getchannel("A").point(lambda v: int(v * a))); fr.alpha_composite(tl)
        else: fr.alpha_composite(TL)
        d = ImageDraw.Draw(fr)
        # paski postepu jak w relacjach
        nb = len(durs); bw = (CW - 96 - 12 * (nb - 1)) / nb
        for j in range(nb):
            x0 = CX + 48 + j * (bw + 12); d.rounded_rectangle((x0, CY + 40, x0 + bw, CY + 46), 3, fill=(118, 124, 116))
            p = 1 if j < k else (lt / durs[k] if j == k else 0)
            if p > 0: d.rounded_rectangle((x0, CY + 40, x0 + bw * p, CY + 46), 3, fill=CREAM)
        # etykieta ujecia
        lb = labels[k]; tw = d.textlength(lb, font=fl); d.rounded_rectangle((CX + 48, CY + 110, CX + 48 + tw + 32, CY + 110 + 50), 25, fill=INK + (170,)); d.text((CX + 64, CY + 135), lb, font=fl, fill=CREAM, anchor="lm")
        # zakonczenie
        if k == len(durs) - 1:
            e = ease(lt / 0.5); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
            do.rounded_rectangle((CX + 150, CY + 470, CX + CW - 150, CY + 700), 40, fill=INK + (int(215 * e),))
            do.text((W / 2, CY + 545), "Kto pierwszy, ten lepszy", font=F("Inter-SemiBold", 40), fill=CREAM + (int(255 * e),), anchor="mm")
            do.text((W / 2, CY + 625), "vintageroom.pl", font=fe, fill=GOLD + (int(255 * e),), anchor="mm"); fr.alpha_composite(ov)
        ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print(out, round(T, 1))
def dostawa():
    """Nowa dostawa: szybki przeglad wszystkich rzeczy (2 kolumny przewijane w gore) + cena."""
    ids = ["147", "141", "145", "144", "140", "154", "152", "151", "149", "146", "142", "148"]
    cw, ch, gap = 440, 587, 30; cards = []
    for pid in ids:
        pr = P[pid]; c = Image.new("RGB", (cw, ch + 150), GREEN); c.paste(cover(load(pid, pr[5][0]), cw, ch), (0, 0)); d = ImageDraw.Draw(c)
        spaced(d, (24, ch + 18), pr[0], F("Inter-Bold", 20), GOLD, 3); fs = 32; fn = F("InterDisplay-Black", fs)
        while d.textlength(pr[1], font=fn) > cw - 48: fs -= 1; fn = F("InterDisplay-Black", fs)
        d.text((24, ch + 50), pr[1], font=fn, fill=CREAM); d.text((24, ch + 98), f"{pr[4]} zł" + (f"  ·  {pr[2]}" if len(pr[2]) < 5 and pr[2] else ""), font=F("Inter-SemiBold", 30), fill=CREAM)
        cards.append((c, rounded(cw, ch + 150, 28)))
    rows = len(ids) // 2; colh = rows * (ch + 150 + gap); T = 13.0; N = int(T * FPS)
    hd = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(hd)
    g = Image.new("L", (1, 460)); g.putdata([int(255 * (1 - y / 459) ** 1.2) for y in range(460)]); top = Image.new("RGBA", (W, 460), INK + (0,)); top.putalpha(g.resize((W, 460))); hd.alpha_composite(top, (0, 0))
    spaced(d, (W / 2, 250), "VINTAGE ROOM", F("Inter-Bold", 34), GOLD, 12, "m")
    d.text((W / 2, 345), "Nowa dostawa", font=F("InterDisplay-Black", 92), fill=CREAM, anchor="mm")
    out = os.path.join(OUT, "VP_nowa_dostawa.mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                           "-shortest", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    base = Image.new("RGB", (W, H), GREEN); x0 = (W - 2 * cw - gap) // 2
    for n in range(N):
        t = n / FPS; fr = base.copy(); travel = colh - 900
        for col in range(2):
            off = 470 - travel * ease(t / (T - 2.5)) * (1.0 if col == 0 else 0.86) + (0 if col == 0 else 110)
            for r in range(rows):
                y = int(off + r * (ch + 150 + gap))
                if -ch - 150 < y < H: c, m = cards[r * 2 + col]; fr.paste(c, (x0 + col * (cw + gap), y), m)
        fr = fr.convert("RGBA"); fr.alpha_composite(hd)
        if t > T - 2.6:
            e = ease((t - (T - 2.6)) / 0.5); ov = Image.new("RGBA", (W, H), INK + (int(190 * e),)); do = ImageDraw.Draw(ov)
            do.text((W / 2, 860), "Każda rzecz to 1 sztuka", font=F("Inter-SemiBold", 46), fill=CREAM + (int(255 * e),), anchor="mm")
            do.text((W / 2, 960), "vintageroom.pl", font=F("InterDisplay-Black", 96), fill=GOLD + (int(255 * e),), anchor="mm")
            do.text((W / 2, 1060), "Zwrot 14 dni  ·  Paczkomat InPost", font=F("Inter-Medium", 34), fill=CREAM + (int(230 * e),), anchor="mm"); fr.alpha_composite(ov)
        ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print(out, T)
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "all"
    if a == "dostawa": dostawa()
    else:
        for pid in (P if a == "all" else a.split(",")): render(pid)
