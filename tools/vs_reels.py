#!/usr/bin/env python3
"""VS-format reels (no voiceover, music only). Usage: vs_reels.py name [music.mp3]"""
import math, os, sys, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, FPS, ease, font
from vs_engine import *

OUT = "/home/user/Filmiki/rolki/vs"
os.makedirs(OUT, exist_ok=True)


def lerp(pts, t):
    if t <= pts[0][0]:
        return pts[0][1]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if t <= b:
            return va + (vb - va) * (t - a) / (b - a)
    return pts[-1][1]


def render_silent(dur, draw, out):
    nf = int(dur * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                           "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for fi in range(nf):
        ff.stdin.write(draw(fi / FPS).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()


def add_music(video, music, out, dur):
    fo = max(0, dur - 1.0)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-stream_loop", "-1", "-i", music,
                    "-filter_complex", f"[1:a]volume=-6dB,afade=t=in:d=0.2,afade=t=out:st={fo}:d=1.0,atrim=0:{dur}[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", out], check=True)


# ---------------- 1: wypłata ----------------
def wyplata():
    bg = room()
    DUR = 15.5
    left_buys = [("-70%!!!", 899), ("zasłużyłem", 49), ("tylko 49 zł", 1299), ("raty 0%", 389), ("jeszcze to…", 1200), ("dostawa jutro", 900)]
    tb = [1.9 + k * 0.95 for k in range(len(left_buys))]
    t_end_days, t_punch, t_reset = 9.4, 11.2, 14.6

    def lmoney(t):
        v = 4800
        for (s, c), tt in zip(left_buys, tb):
            if t >= tt:
                v -= c
        return v

    def draw(t):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        reset = t >= t_reset
        tt = 0 if reset else t
        day = int(lerp([(0, 1), (1.6, 1), (t_end_days, 30)], tt))
        # nightstand + calendar
        d.rounded_rectangle([385, 1170, 515, 1330], radius=10, fill=(60, 56, 100))
        d.rounded_rectangle([395, 1095, 505, 1180], radius=12, fill=(240, 240, 248))
        d.rectangle([395, 1095, 505, 1122], fill=RED)
        d.text((450, 1108), "DZIEŃ", font=font(20), fill=WHITE, anchor="mm")
        d.text((450, 1150), str(day), font=font(48), fill=(30, 30, 50), anchor="mm")
        bf = 6.0 <= tt < 7.6
        if bf and int(t * 6) % 2 == 0:
            d.rounded_rectangle([330, 1010, 570, 1070], radius=14, fill=RED)
            d.text((450, 1040), "BLACK FRIDAY", font=font(34), fill=WHITE, anchor="mm")
        # left character
        lm = 4800 if reset else lmoney(tt)
        lface = "happy" if tt < 6.8 else ("worried" if tt < t_end_days else "sad")
        if tt < 1.6:
            lface = "happy"
        bob = 6 * math.sin(t * 5) if 1.8 < tt < 7.5 else 0
        blob(img, LX, 1330, lface, body=(120, 130, 210), bob=bob, s=1.45)
        if 1.9 <= tt < t_end_days + 0.3:
            phone(d, LX + 75, 1190, glow=True, s=1.2)
        if not reset and tt < t_end_days:
            bubble_stack(img, LX - 10, 790, [s for s, c in left_buys], tt, 1.9, every=0.95)
            for (s, c), tb_ in zip(left_buys, tb):
                anim.text(d, (LX, 1300), "", 10, WHITE)
                float_text(d, LX + 150, 1080, f"-{c}", tt, tb_, RED, 46)
        if tt >= t_end_days and not reset:
            d.chord([LX - 80, 1150, LX + 80, 1290], 0, 180, fill=(240, 240, 248))
            d.text((LX, 1245), "ZUPKA 1,99", font=font(22), fill=(200, 60, 60), anchor="mm")
            for k in range(3):
                z = (t * 0.8 + k * 0.3) % 1
                d.arc([LX - 40 + 30 * k, 1120 - 60 * z, LX - 20 + 30 * k, 1160 - 60 * z], 90, 270, fill=(200, 200, 220), width=4)
            pp = ease((tt - t_end_days) / 0.25)
            d.rounded_rectangle([LX - 175, 640, LX + 175, 760], radius=26, fill=(250, 250, 252))
            d.text((LX, 682), "Rata: 389 zł", font=font(int(38 * pp) + 1), fill=RED, anchor="mm")
            d.text((LX, 728), "termin: jutro", font=font(28, bold=True), fill=(60, 60, 80), anchor="mm")
        # right character
        saved = 0 if (reset or tt < 2.2) else 480
        rm = 4800 if reset else lerp([(0, 4800), (2.2, 4800), (2.3, 4320), (t_end_days, 1120)], tt)
        blob(img, RX, 1330, "chill" if tt > 3 else "happy", body=(170, 120, 190), s=1.45)
        if not reset:
            bubble_stack(img, RX, 790, ["10% na bok"], tt, 2.0, every=1)
            float_text(d, RX + 150, 1080, "+480", tt, 2.25, YEL, 46)
        if saved:
            d.ellipse([RX + 90, 1235, RX + 200, 1325], fill=(240, 150, 180))
            d.text((RX + 145, 1280), "480", font=font(26), fill=(60, 30, 50), anchor="mm")
        if tt >= t_end_days and not reset:
            for k in range(3):
                z = (t * 1.2 + k * 0.33) % 1
                d.text((RX + 110 + 22 * k, 860 - 90 * z), "z", font=font(40 + 10 * k), fill=WHITE, anchor="mm")
        # labels + money
        label(d, LX, 1395, "WYDAJĄCY")
        label(d, RX, 1395, "OSZCZĘDNY")
        money(d, LX, 1455, lm, RED if lm < 500 else WHITE, 52)
        money(d, RX, 1455, rm, GREEN if tt > 4 else WHITE, 52)
        watermark(d)
        if not reset:
            punchline(img, t, t_punch, "TA SAMA WYPŁATA.", "INNY KONIEC MIESIĄCA.", "KONIEC MIESIĄCA")
        return img
    return DUR, draw


REELS = {"wyplata": wyplata}

if __name__ == "__main__":
    name = sys.argv[1]
    music = sys.argv[2] if len(sys.argv) > 2 else None
    dur, draw = REELS[name]()
    silent = f"{OUT}/{name}_silent.mp4"
    render_silent(dur, draw, silent)
    if music:
        add_music(silent, music, f"{OUT}/VS_{name}.mp4", dur)
    print("ok", name)
