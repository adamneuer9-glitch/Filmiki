#!/usr/bin/env python3
"""Rolki z inspiracji 13.12 na prawdziwych zrzutach właściciela:
I1 „Mężczyźni tej zimy:” (kolaż 2x2, wzór @resellsuite), I2 „Idź do pracy / Ucz się / Zacznij sprzedawać na Vinted” (wzór @thearnoldresells)."""
import os, sys, subprocess, math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(__file__)); from anim import font
R = "/home/user/Filmiki/rolki"; E = f"{R}/ekrany_wlasne"; OUT = f"{R}/1312_insp"; FPS = 30
TMP = "/tmp/claude-0/-home-user-Filmiki/4823958a-0f90-53ee-a2d2-a09c5f598f73/scratchpad/insp_frames"
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def stroke_text(d, xy, t, f, fill="white", sw=8, anchor="mm"):
    d.text(xy, t, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0))
def boxcap(im, cy, txt, size=78, hl=None):
    d = ImageDraw.Draw(im); F = font(size, True)
    tw = d.textlength(txt, font=F); w = tw + 70; h = size + 50; x0 = 540 - w / 2; y0 = cy - h / 2
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 8, x0 + w, y0 + h + 8], 26, fill=(0, 0, 0, 120))
    im.paste(sh.filter(ImageFilter.GaussianBlur(10)), (0, 0), sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 26, fill="white")
    x = x0 + 35
    parts = txt.split(hl) if hl else [txt]
    for j, part in enumerate(parts):
        d.text((x, cy), part, font=F, fill="black", anchor="lm"); x += d.textlength(part, font=F)
        if j < len(parts) - 1:
            d.text((x, cy), hl, font=F, fill=(254, 44, 85), anchor="lm"); x += d.textlength(hl, font=F)
def tile(path, box, w=540, h=960):
    im = Image.open(path).convert("RGB"); W = im.width
    x0, y0, x1, y1 = [int(v * W / 1080) for v in box]
    c = im.crop((x0, y0, x1, y1)); s = max(w / c.width, h / c.height)
    c = c.resize((round(c.width * s), round(c.height * s)), Image.LANCZOS)
    l = (c.width - w) // 2; t = (c.height - h) // 2
    return c.crop((l, t, l + w, t + h))
def render(name, frames_fn, dur, music, vol=-20, mstart=0):
    d = f"{TMP}/{name}"; os.makedirs(d, exist_ok=True)
    for i in range(int(dur * FPS)): frames_fn(i / FPS).save(f"{d}/{i:05d}.jpg", quality=93)
    out = f"{OUT}/{name}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-framerate",str(FPS),"-i",f"{d}/%05d.jpg","-ss",str(mstart),"-i",music,
        "-filter_complex",f"[1:a]volume={vol}dB,afade=t=in:d=0.2,afade=t=out:st={dur-0.6}:d=0.6[a]","-map","0:v","-map","[a]",
        "-t",str(dur),"-c:v","libx264","-crf","17","-preset","slow","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",out],check=True)
    print(out)

# ---------- I1: Mężczyźni tej zimy ----------
A = f"{E}/0612_android_zakupy_sprzedaze"
T = [tile(f"{A}/22_sprzedane_zakonczone_rl_475_northface_200_mis_400_applewatch_399zl.jpg", (0, 330, 1080, 2250)),
     tile(f"{A}/19_portfel_553zl_oczekujace_2758zl.jpg", (0, 180, 1080, 2100)),
     tile(f"{A}/04_kupione_w_toku_moncler_loro_piana_266_516zl.jpg", (0, 330, 1080, 2250)),
     tile(f"{A}/21_sprzedane_zakonczone_780_stone_island_310_prada_225zl.jpg", (0, 330, 1080, 2250))]
POS = [(0, 0), (540, 0), (0, 960), (540, 960)]
def f1(t):
    im = Image.new("RGB", (1080, 1920), (8, 8, 10))
    for k, (tl, p) in enumerate(zip(T, POS)):
        a = ease((t - 0.25 - k * 0.3) / 0.35)
        if a <= 0: continue
        z = 1.12 - 0.12 * a + 0.03 * max(0, t - 1.6) / 6        # wejście + powolny zoom
        w, h = round(540 * z), round(960 * z); c = tl.resize((w, h), Image.LANCZOS)
        c = c.crop(((w - 540) // 2, (h - 960) // 2, (w - 540) // 2 + 540, (h - 960) // 2 + 960))
        if a < 1: c = Image.blend(Image.new("RGB", c.size, (8, 8, 10)), c, a)
        im.paste(c, p)
    d = ImageDraw.Draw(im)
    d.line([(540, 0), (540, 1920)], fill=(8, 8, 10), width=6); d.line([(0, 960), (1080, 960)], fill=(8, 8, 10), width=6)
    boxcap(im, 960, "Mężczyźni tej zimy:", 84, hl="Mężczyźni")
    return im
render("I1_mezczyzni_tej_zimy", f1, 9.0, f"{R}/muzyka/phonk_glodsukcesu.mp3", -14)

# ---------- I2: Idź do pracy / Ucz się / Zacznij sprzedawać ----------
P = Image.open(f"{E}/0512_portfel_zakupy/02_profil_portfel_4995zl.png").convert("RGB")
P = P.resize((1080, round(1080 * P.height / P.width)), Image.LANCZOS)
def f2(t):
    if t < 4.4:
        k = 0 if t < 2.2 else 1; lt = t - 2.2 * k
        txt = ["„Idź do pracy.”", "„Ucz się.”"][k]
        im = Image.new("RGB", (1080, 1920), (14, 14, 16)); d = ImageDraw.Draw(im)
        g = int(150 + 60 * ease(lt / 0.4)); s = 1 + 0.04 * lt / 2.2
        F = font(round(96 * s), True)
        d.text((540, 900), txt, font=F, fill=(g, g, g), anchor="mm")
        d.text((540, 1050), "🙄" if False else "", font=font(40), fill=(120, 120, 120), anchor="mm")
        return im
    lt = t - 4.4
    # błysk, potem portfel
    z = 1.35 - 0.2 * ease(lt / 1.2)
    w, h = round(1080 * z), round(P.height * z); c = P.resize((w, h), Image.LANCZOS)
    cy = round(470 * z)                                          # linia „Portfel 4995,88 zł”
    top = max(0, min(h - 1920, cy - 900)); left = (w - 1080) // 2
    im = Image.new("RGB", (1080, 1920), (255, 255, 255))
    im.paste(c.crop((left, top, left + 1080, top + min(1920, h - top))), (0, 0))
    im = ImageEnhance.Brightness(im).enhance(0.55)
    d = ImageDraw.Draw(im)
    boxcap(im, 560, "„Zacznij sprzedawać", 80); boxcap(im, 690, "na Vinted.”", 80, hl="Vinted")
    a = ease((lt - 0.9) / 0.3)
    if a > 0:
        F = font(round(120 * (0.85 + 0.15 * a)), True); txt = "4 995,88 zł"
        tw = d.textlength(txt, font=F); x0 = 540 - tw / 2 - 40; y0 = 1180
        d.rounded_rectangle([x0, y0, 540 + tw / 2 + 40, y0 + 175], radius=40, fill=(232, 33, 52))
        d.text((540, y0 + 88), txt, font=F, fill="white", anchor="mm")
        boxcap(im, 1440, "w portfelu 💸".replace(" 💸", ""), 60)
    if lt < 0.25:
        im = Image.blend(im, Image.new("RGB", im.size, (255, 255, 255)), 1 - lt / 0.25)
    return im
render("I2_idz_do_pracy_vinted", f2, 9.0, f"{R}/muzyka/phonk_glodsukcesu.mp3", -14, mstart=0)
