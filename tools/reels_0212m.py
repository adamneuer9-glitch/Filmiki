#!/usr/bin/env python3
"""2.12: @vint3dziaarzz, film bez lektora z prawdziwego czatu z grupy o Vinted (kupujący wyzywa sprzedawcę, żeby przyjął zwrot).
Loginy i wyzwiska zamazane. Napisy na ekranie prowadzą historię, na końcu słowo-klucz VINTED.
Usage: reels_0212m.py   (SHOTS = katalog ze screenami)"""
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import anim
import reels_2811v as V
import reels_glos as G
import reels_pro as RP
from reels_2811v import P, sticker, font, BLK, WHITE, CX

D = "/home/user/Filmiki/rolki/0212m"
os.makedirs(D, exist_ok=True)
SHOTS = os.environ.get("SHOTS", "/tmp/claude-0/-home-user-Filmiki/ee26e793-17ca-545e-964e-6f6ce45050cc/scratchpad/screeny")
W, H = 1080, 1920
RED, GREEN, YEL = (235, 50, 60), (60, 210, 120), (255, 214, 0)
CW = 860                         # szerokość screena na ekranie
VX0, VY0, VH = CX - CW // 2, 560, 760   # okno czatu


def censor(im, boxes):
    d = ImageDraw.Draw(im)
    for b in boxes:
        reg = im.crop(b).filter(ImageFilter.GaussianBlur(14)); im.paste(reg, b[:2])
        d.rounded_rectangle(b, radius=12, fill=(150, 30, 38))
        d.text(((b[0] + b[2]) // 2, (b[1] + b[3]) // 2), "***", font=font(int((b[3] - b[1]) * 0.8)), fill=WHITE, anchor="mm")
    return im


def load():
    a = Image.open(f"{SHOTS}/s4_audiovin_1.jpg").convert("RGB")
    a = censor(a, [(170, 90, 400, 150), (165, 372, 330, 425), (165, 650, 335, 712), (295, 1012, 455, 1068), (165, 1705, 345, 1762)])
    b = Image.open(f"{SHOTS}/s5_audiovin_2.jpg").convert("RGB")
    b = censor(b, [(170, 0, 400, 60), (520, 360, 640, 420), (520, 640, 640, 700), (165, 485, 370, 545), (165, 765, 370, 825),
                   (575, 1615, 785, 1677)])
    a = a.crop((0, 200, a.width, 1960))
    b = b.crop((0, 100, b.width, 1900))
    s = CW / a.width
    a = a.resize((CW, int(a.height * s)), Image.LANCZOS)
    s2 = CW / b.width
    b = b.resize((CW, int(b.height * s2)), Image.LANCZOS)
    return a, s, 200, b, s2, 100


# (start, koniec, obraz, scroll_od, scroll_do, [podświetlenia w px źródła], napis)
def plan(a, sa, oa, b, sb, ob):
    def ya(y): return (y - oa) * sa
    def yb(y): return (y - ob) * sb
    return [
        (0.0, 3.2, "a", 0, 0, [], None),
        (3.2, 7.2, "a", 0, ya(560), [("a", 230, 560, 690, 760, RED)], "Żąda zwrotu. Uszkodzeń nie pokazuje."),
        (7.2, 11.6, "a", ya(560), ya(780), [("a", 270, 780, 1150, 945, YEL)], "Sprzedawca: anulujesz bezzasadne roszczenie?"),
        (11.6, 16.0, "a", ya(780), ya(1100), [("a", 270, 1200, 1150, 1440, GREEN)], "„Pokażę to supportowi, a nie tobie”"),
        (16.0, 20.4, "b", 0, yb(330), [("b", 150, 330, 1030, 850, RED)], "Zamiast zdjęć uszkodzeń… kolejne wyzwiska"),
        (20.4, 24.6, "b", yb(330), yb(1010), [("b", 270, 1020, 1150, 1200, YEL)], "„Umiesz napisać jedno zdanie bez wyzwisk?”"),
    ]


def make():
    a, sa, oa, b, sb, ob = load()
    PL = plan(a, sa, oa, b, sb, ob)
    T_TIPS, T_CTA, DUR = 24.6, 31.6, 35.5
    tips = [(T_TIPS + 0.2, "Nie akceptuj zwrotu pod presją"), (T_TIPS + 2.0, "Screeny wyzwisk → zgłoś użytkownika"),
            (T_TIPS + 3.8, "Spór tylko przez Vinted")]
    bgsrc = Image.blend(a.resize((W, H)).filter(ImageFilter.GaussianBlur(30)), Image.new("RGB", (W, H), (0, 0, 0)), 0.6)
    imgs = {"a": a, "b": b}
    scl = {"a": (sa, oa), "b": (sb, ob)}
    acc = RED

    def chat_view(img, key, y_off, hls, t, t0):
        src = imgs[key]
        y_off = int(max(0, min(src.height - VH, y_off)))
        view = src.crop((0, y_off, CW, y_off + VH)).copy()
        s, o = scl[key]
        for k, x0, y0, x1, y1, col in hls:
            k2 = P(t, t0 + 0.5, 0.3)
            if k2 <= 0:
                continue
            bx = (x0 * s, (y0 - o) * s - y_off, x1 * s, (y1 - o) * s - y_off)
            ImageDraw.Draw(view).rounded_rectangle(bx, radius=18, outline=col, width=int(8 * k2) + 1)
        sh = Image.new("L", (W, H), 0)
        ImageDraw.Draw(sh).rounded_rectangle([VX0 + 10, VY0 + 18, VX0 + CW + 10, VY0 + VH + 18], radius=36, fill=180)
        img.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
        m = Image.new("L", (CW, VH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, CW - 1, VH - 1], radius=30, fill=255)
        img.paste(view, (VX0, VY0), m)
        ImageDraw.Draw(img).rounded_rectangle([VX0 - 3, VY0 - 3, VX0 + CW + 2, VY0 + VH + 2], radius=32, outline=acc, width=5)

    def caption(img, s, t, t0, y=1430):
        k = P(t, t0 + 0.2, 0.25)
        if k <= 0:
            return
        f = font(48); lines, cur = [], ""
        for w in s.split():
            c = (cur + " " + w).strip()
            if f.getlength(c) <= 820: cur = c
            else: lines.append(cur); cur = w
        lines.append(cur)
        h = len(lines) * 62 + 40
        wmax = max(f.getlength(l) for l in lines) + 60
        V.shade(img, (CX - wmax / 2, y - 20, CX + wmax / 2, y - 20 + h), 0.75)
        d = ImageDraw.Draw(img)
        for i, l in enumerate(lines):
            d.text((CX, y + 20 + i * 62 + int((1 - k) * 20)), l, font=f, fill=WHITE, anchor="mm")

    def draw(t, r):
        img = bgsrc.copy()
        if t < T_TIPS:
            seg = [p for p in PL if p[0] <= t][-1]
            t0, t1, key, y0, y1, hls, cap = seg
            q = min(1, max(0, (t - t0) / max(0.1, (t1 - t0) * 0.6)))
            q = q * q * (3 - 2 * q)
            chat_view(img, key, y0 + (y1 - y0) * q, [(h[0],) + h[1:] for h in hls], t, t0)
            if cap:
                caption(img, cap, t, t0)
            if 0.5 <= t < 3.2:
                sticker(img, t, 0.5, "PRAWDZIWY CZAT Z GRUPY", CX, 1460, 50, YEL, BLK, -3)
            if 11.6 + 1.2 <= t < 16.0:
                sticker(img, t, 12.8, "DOBRZE ROBI", CX, 1300, 70, GREEN, BLK, -4)
        else:
            img = Image.blend(img, Image.new("RGB", (W, H), (0, 0, 0)), 0.25)
            d = ImageDraw.Draw(img)
            d.text((CX, 600), "CO ROBIĆ W TAKIEJ SYTUACJI?", font=font(54), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=BLK)
            for i, (tt, lab) in enumerate(tips):
                RP.chip(img, t, tt, lab, 700 + i * 120, GREEN, ticked=t >= tt + 1.0)
            if t >= T_CTA:
                img = Image.blend(img, Image.new("RGB", (W, H), (0, 0, 0)), 0.45)
                G.comment_card(img, t, T_CTA, "VINTED")
                sticker(img, t, T_CTA + 0.9, "podeślę, jak się bronić", CX, 1000, 56, YEL, BLK, -3)
        d = ImageDraw.Draw(img)
        if t < T_CTA:
            RP.hook_box(d, t, "KUPUJĄCY WYZYWA,", "ŻEBY PRZYJĄĆ ZWROT", acc, y=380)
        else:
            RP.hook_box(d, t - T_CTA, "NAPISZ", "„VINTED”", acc, y=420)
        RP.progress(img, t, DUR, acc)
        return img

    sil = f"{D}/_sil.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", f"{DUR}", sil], check=True)
    tmp = f"{D}/_tmp.mp4"
    anim.render(DUR, draw, sil, tmp, tail=0.0)
    sfx = [("whoosh", 0.0, -6)] + [("pop", p[0] + 0.5, -9) for p in PL[1:]] + [("whoosh", 15.9, -8), ("ding", 12.8, -8)] \
        + [("pop", tt, -9) for tt, _ in tips] + [("pop", T_CTA, -5)]
    ins = ["-i", tmp, "-stream_loop", "-1", "-i", f"{V.ROOT}/rolki/muzyka/bounce_vinted.mp3"]
    fl = [f"[1:a]volume=-9dB,atrim=0:{DUR},afade=t=in:d=0.3,afade=t=out:st={DUR - 1.2}:d=1.2[m]"]
    mix = ["[m]"]
    for k, (f, at, vol) in enumerate(sfx):
        ins += ["-i", f"{V.SFX}/{f}.wav"]
        fl.append(f"[{k + 2}:a]volume={vol}dB,adelay={int(at * 1000)}|{int(at * 1000)}[s{k}]"); mix.append(f"[s{k}]")
    fl.append("".join(mix) + f"amix=inputs={len(mix)}:duration=first:normalize=0,alimiter=limit=0.95[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl), "-map", "0:v", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{DUR}",
                    "-movflags", "+faststart", f"{D}/C1_kupujacy_wyzywa_zwrot.mp4"], check=True)
    os.remove(tmp); os.remove(sil)


if __name__ == "__main__":
    make()
