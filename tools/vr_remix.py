#!/usr/bin/env python3
"""Przeróbki muzyczne Vintage Room (styl szybkich montaży do piosenki).

Prawdziwe wypowiedzi z klipów dostrojone do melodii (WORLD) + bit z Mixkit („Stock Music Free License”),
wielkie słowa 3D w rytm, przybliżenia i wstrząsy na uderzeniach. Bez generowanych głosów i cudzych piosenek.
Użycie: python3 tools/vr_remix.py <katalog z mp3 i nagraniami stock> NAZWA
Wymaga: pip install pyworld soundfile; Mixkit 370 („Sparta”) jako 370.mp3
"""
import os, subprocess, sys
import numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = R + "/rolki/vintageroom/klipy/"; OUT = R + "/rolki/vintageroom/"
S = sys.argv[1] if len(sys.argv) > 1 else "."
W, H, FPS, SR, BEAT = 1080, 1920, 30, 44100, 0.5
CX, CY = 485, 1235   # środek słów: strefa bezpieczna TikToka, zakrywa stare napisy w klipach
WI, GO, PR, SK = "wieniawa_bizuteria_ubrania_torebki", "goralka_torebka_za_7_i_pol_tysiaca", "przybysz_ile_kosztowal_dom_o_kurde", "skolim_taka_ktorej_nie_posiadam"
ZA, DD, BU = "zakup_w_ciemno_a_kazalam_ci_to_kupowac", "ddtvn_kto_to_bedzie_sprzatal", "burnat_psy_louis_vuitton"
PC = dict(A=9, C=0, D=2, E=4, G=7)
wF, sF = (.545, .53, 1.12), (.39, .63, 1.35)   # stary napis wypada dokładnie pod nowym słowem
# (takt-ćwierćnuta, długość, klip, od, do, melodia, [(ułamek, słowo)], kadr (cx, cy, zoom), obraz zastępczy (plik, od, do) lub None)
J = {
 "VR420_lista_zakupow": (["ona na zakupach", "vs moje konto:"], [
  (0, 2, WI, 3.4, 4.28, "ACED", [(0, "BIŻUTERIA")], wF, None),
  (2, 1, WI, 6.48, 7.0, "EDC", [(0, "UBRANIA")], wF, None),
  (3, 1, WI, 6.98, 7.38, "CDE", [(0, "TOREBKI")], (.55, .54, 1.2), None),
  (4, 2, WI, 3.4, 4.28, "EGED", [(0, "BIŻUTERIA")], (.55, .54, 1.2), None),
  (6, 1, WI, 6.48, 7.0, "GED", [(0, "UBRANIA")], wF, None),
  (7, 1, WI, 6.98, 7.38, "DEG", [(0, "TOREBKI")], (.55, .32, 1.62), None),
  (8, 4, GO, 1.92, 3.85, "AACDEDC", [(0, "TOREBKI"), (.55, "NIE SĄ"), (.77, "ZŁE")], (.52, .759, 1.5, 1), None),
  (12, 3.5, GO, 7.68, 9.25, "ACDEEGG", [(0, "ZA SIEDEM"), (.4, "I PÓŁ"), (.6, "TYSIĄCA?!")], (.52, .759, 1.5, 1), (GO, 7.95, 9.1)),
  (16, 2, PR, 4.88, 5.95, "AED", [(0, "O"), (.35, "KURDE")], (.5, .33, 1.5), None),
  (18, 2, PR, 4.88, 5.95, "CGE", [(0, "O"), (.35, "KURDE")], (.42, .27, 1.7), (PR, 5.5, 5.9)),
  (20, 3.5, SK, 2.38, 3.78, "ACDEDCA", [(0, "TAKA,"), (.33, "KTÓREJ"), (.45, "NIE"), (.6, "POSIADAM")], sF, None),
  (24, 2, SK, 7.48, 8.33, "EDCA", [(0, "NIE MA"), (.55, "TAKIEJ")], (.39, .64, 1.5), (SK, 3.0, 3.7)),
  (26, 2, SK, 7.48, 8.33, "GEDC", [(0, "NIE MA"), (.55, "TAKIEJ")], (.39, .64, 1.8), (SK, 2.5, 3.2)),
  (28, 2, WI, 3.4, 4.28, "ACED", [(0, "BIŻUTERIA")], wF, None),
  (30, 2, PR, 4.88, 5.95, "ECA", [(0, "O"), (.35, "KURDE")], (.42, .27, 1.9), (PR, 5.5, 5.9))]),
 "VR421_piec_workow": (["gdy wracasz z lumpa", "z pięcioma workami:"], [
  (0, 3, ZA, 6.74, 7.92, "AACCDEED", [(0, "A KAZAŁAM"), (.45, "CI TO"), (.62, "KUPOWAĆ?!")], (.54, .759, 1.5, 1), None),
  (3, 1, ZA, 7.38, 7.92, "EDC", [(0, "KUPOWAĆ")], (.54, .759, 1.65, 1), None),
  (4, 3, DD, 5.35, 6.52, "ACDEEDC", [(0, "I KTO TO"), (.45, "BĘDZIE"), (.62, "SPRZĄTAŁ?")], (.5, .5, 1), ("s42134", 0, 1.5)),
  (7, 1, DD, 6.0, 6.52, "GE", [(0, "SPRZĄTAŁ?")], (.5, .5, 1.3), ("s42134", 1.5, 2)),
  (8, 2, BU, 1.5, 2.55, "ACDED", [(0, "LUBIĄ"), (.48, "UBRANIA")], (.55, .63, 1.35), None),
  (10, 2, BU, 1.5, 2.55, "CDEGE", [(0, "LUBIĄ"), (.48, "UBRANIA")], (.55, .6, 1.6), None),
  (12, 4, BU, 3.3, 5.98, "AACDEEDC", [(0, "MUSZĄ"), (.33, "MIEĆ"), (.46, "LOUIS"), (.75, "VUITTON")], (.55, .63, 1.35), None),
  (16, 2, DD, 8.4, 9.32, "ACDEDC", [(0, "KTO TO"), (.4, "SPRZĄTAŁ?")], (.5, .5, 1), ("s42134", 4.6, 5.6)),
  (18, 2, DD, 8.4, 9.32, "CDEGED", [(0, "KTO TO"), (.4, "SPRZĄTAŁ?")], (.5, .5, 1.25), ("s42134", 5.6, 6.6)),
  (20, 2, DD, 7.5, 8.42, "EDCDCA", [(0, "NO NIE WIEM"), (.6, "TERAZ")], (.5, .5, 1), ("s42130", 1, 2)),
  (22, 1.8, DD, 7.5, 8.42, "GEDEDC", [(0, "NO NIE WIEM"), (.6, "TERAZ")], (.5, .5, 1.25), ("s42130", 2, 3)),
  (24, 4, DD, 9.68, 11.05, "ACDEEDCDCA", [(0, "PRZEPRASZAM"), (.42, "PAŃSTWA"), (.63, "NAJMOCNIEJ")], (.5, .5, 1), ("s42134", 2.5, 4.5)),
  (28, 3, ZA, 6.74, 7.92, "CCEEGGED", [(0, "A KAZAŁAM"), (.45, "CI TO"), (.62, "KUPOWAĆ?!")], (.54, .759, 1.55, 1), None),
  (31, 1, ZA, 7.38, 7.92, "EDA", [(0, "KUPOWAĆ")], (.54, .759, 1.75, 1), None)]),
}
CIEN = Image.fromarray((np.clip((np.arange(H) - 1430) / 260, 0, 1)[:, None] * 205 * np.ones((1, W))).astype(np.uint8))
KOL = [((255, 235, 60), (190, 60, 0)), ((90, 240, 255), (0, 70, 170)), ((255, 95, 190), (110, 0, 110)), ((150, 255, 90), (0, 100, 40))]
src = lambda c: K + c + ".mp4" if os.path.exists(K + c + ".mp4") else f"{S}/{c}.mp4"

def wav(path, a=0, b=None):
    c = ["ffmpeg", "-v", "error", "-ss", str(a)] + (["-t", str(b - a)] if b else []) + ["-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(c, stdin=subprocess.DEVNULL, capture_output=True).stdout, np.float32).astype(np.float64)

def spiew(e):
    import pyworld as pw
    _, n, c, a, b, mel, *_ = e
    x = wav(src(c), a, b); f0, t = pw.harvest(x, SR, f0_floor=75, f0_ceil=500); f0 = pw.stonemask(x, f0, t, SR)
    sp, ap = pw.cheaptrick(x, f0, t, SR), pw.d4c(x, f0, t, SR)
    v = f0 > 0; med = np.median(f0[v]) if v.any() else 180
    L = int(min(n * BEAT - .03, (b - a) * 1.7) / .005); idx = np.linspace(0, len(f0) - 1, L).round().astype(int)
    cel = np.empty(L)
    for i in range(L):
        p = PC[mel[min(int(i / L * len(mel)), len(mel) - 1)]]; m = 69 + 12 * np.log2(med / 440); k = p + 12 * round((m - p) / 12)
        cel[i] = 440 * 2 ** ((k - 69) / 12)
    cel = np.exp(np.convolve(np.pad(np.log(cel), 4, "edge"), np.ones(9) / 9, "valid"))
    y = pw.synthesize(np.where(v[idx], cel, 0.), sp[idx].copy(order="C"), ap[idx].copy(order="C"), SR)
    y *= .17 / (np.sqrt(np.mean(y ** 2)) + 1e-9); f = int(.012 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    return np.tanh(y * 1.6) / 1.6

def dzwiek(ev, out):
    import soundfile as sf
    N = int(32 * BEAT * SR); g = np.zeros(N)
    for e in ev:
        y = spiew(e); s = int(e[0] * BEAT * SR); y = y[:N - s]; g[s:s + len(y)] += y
    m = wav(f"{S}/370.mp3", 32.04, 32.04 + N / SR)[:N]; m = np.pad(m, (0, N - len(m))); m *= .15 / np.sqrt(np.mean(m ** 2))
    k = SR // 20; env = np.convolve(np.abs(g), np.ones(k) / k, "same"); m *= 1 - .5 * np.clip(env / .08, 0, 1)
    sf.write(out, np.tanh((g * 1.15 + m) * 1.1), SR)

def fnt(s, big=True):
    return ImageFont.truetype(R + "/tools/fonts/Anton-PL.ttf" if big else "/usr/share/fonts/opentype/inter/Inter-Bold.otf", s)

def slowo(txt, kol):
    s = 420
    while fnt(s).getbbox(txt)[2] > 690 or fnt(s).getbbox("X")[3] - fnt(s).getbbox("X")[1] > 235: s -= 6
    f = fnt(s); x0, y0, x1, y1 = f.getbbox(txt); w, h, g = x1 - x0, y1 - y0, 26
    im = Image.new("RGBA", (w + 90, h + 90)); d = ImageDraw.Draw(im); o = (30 - x0, 25 - y0); jas, cie = kol
    for i in range(g, 0, -1): d.text((o[0] + i, o[1] + i), txt, font=f, fill=cie, stroke_width=5, stroke_fill=(10, 10, 14))
    d.text(o, txt, font=f, fill=cie, stroke_width=9, stroke_fill=(10, 10, 14))
    ma = Image.new("L", im.size); ImageDraw.Draw(ma).text(o, txt, font=f, fill=255)
    gr = np.linspace(0, 1, im.size[1])[:, None, None]; g2 = (np.array([255, 255, 255]) * (1 - gr) + np.array(jas) * gr)
    im.paste(Image.fromarray(np.broadcast_to(np.where(gr < .35, g2, np.array(jas)), (im.size[1], im.size[0], 3)).astype(np.uint8)), (0, 0), ma)
    return im

def klatki(c, a, b, n):
    p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", src(c)], capture_output=True, text=True).stdout.strip().split(",")
    w, h = int(p[0]), int(p[1]); r = max(n / (b - a), 1)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", src(c), "-vf", f"fps={r:.4f}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout
    q = np.frombuffer(raw, np.uint8); m = len(q) // (w * h * 3); q = q[:m * w * h * 3].reshape(m, h, w, 3)
    return [q[min(i, m - 1)] for i in range(n)]

def scena(arg):
    nr, e, temat, nast, tmp = arg
    b0, n, c, a, b, mel, slowa, (cx, cy, zo, *kot), zast = e
    f0, f1 = round(b0 * BEAT * FPS), round(nast * BEAT * FPS); N = f1 - f0; nm = round(n * BEAT * FPS)
    q = klatki(*(zast or (c, a, b)), N if zast else min(N, nm)); rng = np.random.default_rng(nr)
    nap = [(round(u * nm), slowo(t, KOL[(nr + i) % 4])) for i, (u, t) in enumerate(slowa)]
    for i in range(N):
        im = Image.fromarray(q[min(i, len(q) - 1)]); w, h = im.size
        st = max(s for s, _ in nap if s <= i); j = i - st
        z = zo * (1 + .16 * np.exp(-j / 3.2) + .0035 * i)            # uderzenie przybliżenia na każdym słowie
        ch = min(h, w * 16 / 9) / z; cw = ch * 9 / 16
        dx, dy = (rng.uniform(-.018, .018, 2) * np.exp(-j / 3)) if j < 8 else (0, 0)
        x = min(max((cx + dx) * w - cw / 2, 0), w - cw); y = min(max((cy + dy) * h - ch * (CY / H if kot else .5), 0), h - ch)   # kot: cy = wysokość starego napisu
        im = im.resize((W, H), Image.BICUBIC, (x, y, x + cw, y + ch))
        im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.45)).enhance(1.12)
        im.paste("black", (0, 0), CIEN)                               # przyciemniony dół chowa stare napisy
        if j < 3:                                                     # rozjazd kolorów
            r_, g_, b_ = im.split(); s = 16 - 5 * j; im = Image.merge("RGB", (r_.transform(im.size, Image.AFFINE, (1, 0, s, 0, 1, 0)), g_, b_.transform(im.size, Image.AFFINE, (1, 0, -s, 0, 1, 0))))
        if i < 2 and b0 % 4 == 0: im = Image.blend(im, Image.new("RGB", im.size, "white"), .45 - .25 * i)
        t = [p for s, p in nap if s == st][0]; k = 1 + .55 * np.exp(-j / 1.6) - .06 * np.exp(-((j - 5) / 2) ** 2)
        k = min(k, 1.25); t = t.resize((int(t.size[0] * k), int(t.size[1] * k)), Image.BICUBIC).rotate((-1) ** (nr + st) * 4 * np.exp(-j / 4), Image.BICUBIC, expand=True)
        im.paste(t, (int(CX - t.size[0] / 2), int(CY - t.size[1] / 2)), t)
        d = ImageDraw.Draw(im)
        for l, tx in enumerate(temat): d.text((CX, 330 + 72 * l), tx, font=fnt(58, False), fill="white", stroke_width=5, stroke_fill="black", anchor="mm")
        d.text((CX, 1425), "vintageroom.pl", font=fnt(30, False), fill="white", stroke_width=3, stroke_fill="black", anchor="mm")
        im.save(f"{tmp}/{f0 + i:04d}.jpg", quality=93)

if __name__ == "__main__":
    for n in [k for k in J if sys.argv[2] in k]:
        temat, ev = J[n]; tmp = f"{S}/tmp_{n}"; os.makedirs(tmp, exist_ok=True)
        dzwiek(ev, f"{tmp}/a.wav")
        with Pool(4) as p: p.map(scena, [(i, e, temat, ev[i + 1][0] if i + 1 < len(ev) else 32, tmp) for i, e in enumerate(ev)], 1)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{tmp}/%04d.jpg", "-i", f"{tmp}/a.wav", "-af", "loudnorm=I=-14:TP=-1.5,aresample=44100", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"{OUT}{n}.mp4"], stdin=subprocess.DEVNULL)
        print(n)
