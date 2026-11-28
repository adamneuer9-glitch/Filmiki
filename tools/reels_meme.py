#!/usr/bin/env python3
"""Krótkie rolki-memy (bez lektora, muzyka + napis w stylu TikToka) na nagraniach ekranu właściciela.
Usage: reels_meme.py sprzedane impreza"""
import math, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import anim
import reels_2811v as V
from reels_2811v import P, BG, build_bg, font

D = "/home/user/Filmiki/rolki/2811m"
os.makedirs(D, exist_ok=True)
V.D = D
W, H, CX = 1080, 1920, 470
WHITE, BLK = (255, 255, 255), (0, 0, 0)


def tt_text(img, xy, s, size=52, maxw=820):
    """Napis jak w aplikacji TikTok: biały, pogrubiony, z cieniem, w razie potrzeby w dwóch liniach."""
    f = font(size, True)
    words, lines, cur = s.split(), [], ""
    for w in words:
        c = (cur + " " + w).strip()
        if f.getlength(c) <= maxw:
            cur = c
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    hh = len(lines) * (size + 12)
    V.shade(img, (60, xy[1] - size, 880, xy[1] - size + hh + size * 0.9), 0.45)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    x, y = xy
    for i, ln in enumerate(lines):
        sd.text((x + 3, y + i * (size + 12) + 4), ln, font=f, fill=(0, 0, 0, 200), anchor="mm")
    sh = sh.filter(ImageFilter.GaussianBlur(4))
    img.paste(sh, (0, 0), sh)
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        d.text((x, y + i * (size + 12)), ln, font=f, fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=(20, 20, 20))


def notif(img, t, t0, title, body):
    k = P(t, t0, 0.35)
    if k <= 0:
        return
    y = int(300 - 260 * (1 - k))
    box = (60, y, 900, y + 150)
    reg = img.crop(box).filter(ImageFilter.GaussianBlur(20))
    m = Image.new("L", reg.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, reg.size[0] - 1, reg.size[1] - 1], radius=36, fill=255)
    reg = Image.blend(reg, Image.new("RGB", reg.size, (245, 245, 247)), 0.82)
    img.paste(reg, box[:2], m)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([90, y + 34, 172, y + 116], radius=20, fill=(0, 150, 160))
    d.text((131, y + 75), "V", font=font(54), fill=WHITE, anchor="mm")
    d.text((196, y + 52), title, font=font(34), fill=(20, 20, 20), anchor="lm")
    d.text((196, y + 100), body, font=font(30, True), fill=(60, 60, 64), anchor="lm")
    d.text((870, y + 52), "teraz", font=font(26, True), fill=(130, 130, 136), anchor="rm")


CONF = [(random.Random(i).randint(60, 1020), random.Random(i * 7).randint(-900, 0), random.Random(i * 3).choice(
    [(255, 214, 0), (0, 200, 190), (255, 92, 170), (60, 210, 120), (255, 255, 255)]), random.Random(i * 5).uniform(0.7, 1.4))
    for i in range(90)]


def confetti(img, t, t0):
    if t < t0:
        return
    d = ImageDraw.Draw(img)
    dt = t - t0
    for x, y0, c, sp in CONF:
        y = y0 + dt * 900 * sp
        if 0 < y < H:
            xx = x + 40 * math.sin(dt * 5 * sp + x)
            a = dt * 8 * sp
            w, h = 22 * abs(math.cos(a)) + 4, 12
            d.rectangle([xx - w / 2, y - h / 2, xx + w / 2, y + h / 2], fill=c)


def zoom_to(img, cx, cy, z):
    w, h = W / z, H / z
    x0 = min(max(0, cx - w / 2), W - w); y0 = min(max(0, cy - h / 2), H - h)
    return img.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BILINEAR)


def render(name, dur, draw, music, out, sfx, start=0.0):
    sil = f"{D}/_sil.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"anullsrc=r=44100:cl=mono", "-t", f"{dur}", sil], check=True)
    tmp = f"{D}/_tmp_{name}.mp4"
    anim.render(dur, draw, sil, tmp, tail=0.0)
    ins = ["-i", tmp, "-ss", f"{start}", "-i", f"{V.ROOT}/rolki/muzyka/{music}"]
    fl = [f"[1:a]volume=-6dB,atrim=0:{dur:.2f},afade=t=out:st={dur - 0.6:.2f}:d=0.6[m]"]
    mix = ["[m]"]
    for k, (f, at, vol) in enumerate(sfx):
        ins += ["-i", f"{V.SFX}/{f}.wav"]
        fl.append(f"[{k + 2}:a]volume={vol}dB,adelay={int(at * 1000)}|{int(at * 1000)}[s{k}]")
        mix.append(f"[s{k}]")
    fl.append("".join(mix) + f"amix=inputs={len(mix)}:duration=first:normalize=0,alimiter=limit=0.95[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl), "-map", "0:v", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur}",
                    "-movflags", "+faststart", f"{D}/{out}"], check=True)
    os.remove(tmp); os.remove(sil)


# ---------- 1. Vinted: sprzedane! / ja: ----------
def sprzedane():
    bgp = f"{D}/_bg_sp.mp4"
    build_bg([("home1.mp4", 1.0, 3.6, 1, 0), ("portfel_home3.mp4", 4.0, 4.3, 1, 6.0)], bgp)
    bg = BG(bgp)
    T1, T2 = 1.0, 2.6     # powiadomienie, "ja:"
    dur = 8.6

    def draw(t, r):
        img = bg.next()
        if t >= T2:
            beat = (t - T2) * 2.2                          # ~132 BPM
            pulse = 1 + 0.06 * max(0, 1 - (beat % 1) * 4)
            z = (1.0 + 0.9 * P(t, T2, 0.5)) * pulse
            img = zoom_to(img, 96 + 444, 557, z)          # najazd na saldo portfela
            sh = int(10 * max(0, 1 - (beat % 1) * 5))
            if sh:
                img = img.transform(img.size, Image.AFFINE, (1, 0, random.randint(-sh, sh), 0, 1, random.randint(-sh, sh)))
            confetti(img, t, T2)
            tt_text(img, (CX, 1360), "Ja o 3 w nocy:", 64)
        else:
            notif(img, t, T1, "Vinted", "Sprzedane! Czas wysłać paczkę 📦".replace(" 📦", ""))
            tt_text(img, (CX, 1150), "Vinted: „Twój przedmiot został sprzedany”", 52)
        return img
    render("sp", dur, draw, "bounce_vinted.mp3", "M1_vinted_sprzedane.mp4",
           [("pop", T1, -6), ("ding", T1 + 0.05, -4), ("whoosh", T2 - 0.12, -3), ("ding", T2 + 0.5, -8)])
    bg.p.kill(); os.remove(bgp)


# ---------- 2. znajomi na imprezie / ja: ----------
def impreza():
    bgp = f"{D}/_bg_imp.mp4"
    build_bg([("home1.mp4", 0.0, 6.0, 1.3, 0), ("kupione.mp4", 0.0, 6.0, 1.3, 0)], bgp)
    bg = BG(bgp)
    dur = 9.2

    def draw(t, r):
        img = bg.next()
        img = zoom_to(img, 540, 960, 1.0 + 0.04 * (t % 4.6) / 4.6)
        tt_text(img, (CX, 470), "Znajomi w sobotę: „idziemy na imprezę”", 50)
        if t >= 1.4:
            tt_text(img, (CX, 1150), "Ja, który szuka okazji na Vinted o 2 w nocy:" if t < 4.6 else "…i wszystko już w drodze", 50)
        return img
    render("imp", dur, draw, "phonk_glodsukcesu.mp3", "M2_impreza_vs_vinted.mp4", [("whoosh", 1.3, -6), ("whoosh", 4.5, -6)])
    bg.p.kill(); os.remove(bgp)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
