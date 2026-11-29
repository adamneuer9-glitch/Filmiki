#!/usr/bin/env python3
"""'Lepsze jutro' night VS reels: two beds, clock, overthinking bubbles, twist, punchline, loop.
Usage: night_vs.py ok|lozko|robocze"""
import math, os, subprocess, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, font
from vs_engine import room, label, blob, bubble_stack, punchline, phone, WHITE, YEL, RED, GREEN
from vs_reels import render_silent, add_music

OUT = "/home/user/Filmiki/rolki/lepszejutro"
os.makedirs(OUT, exist_ok=True)
LX, RX = 235, 665


def pillow(d, x):
    d.rounded_rectangle([x - 175, 1330, x + 175, 1360], radius=10, fill=(70, 60, 110))  # frame
    d.rounded_rectangle([x - 130, 1010, x + 130, 1100], radius=40, fill=(225, 225, 240))


def blanket(d, x, col):
    d.rounded_rectangle([x - 165, 1140, x + 165, 1340], radius=30, fill=col)
    d.line([(x - 150, 1175), (x + 150, 1175)], fill=tuple(min(255, c + 30) for c in col), width=10)


def head(img, x, face, glow=False, col=(60, 80, 170)):
    d = ImageDraw.Draw(img)
    if glow:
        d.ellipse([x - 160, 880, x + 160, 1180], fill=(60, 70, 130))
    blob(img, x, 1330, face, body=col, s=1.05)
    blanket(d, x, col)


def clock(d, s):
    d.rounded_rectangle([395, 1200, 505, 1360], radius=10, fill=(60, 56, 100))
    d.rounded_rectangle([370, 1130, 530, 1200], radius=14, fill=(25, 22, 40))
    d.text((450, 1166), s, font=font(48), fill=(255, 120, 80), anchor="mm")


def notif(d, t, t0, who, msg, x=460, y=820, w=330):
    if t < t0:
        return
    p = ease((t - t0) / 0.3)
    d.rounded_rectangle([x - w * p, y, x + w * p, y + 130], radius=26, fill=(250, 250, 252))
    if p > 0.9:
        d.ellipse([x - w + 25, y + 35, x - w + 85, y + 95], fill=GREEN)
        d.text((x - w + 105, y + 42), who, font=font(32), fill=(30, 30, 40), anchor="lm")
        d.text((x - w + 105, y + 90), msg, font=font(30, True), fill=(60, 60, 80), anchor="lm")


def top_hook(d, t, s, until):
    """Hak w pierwszych sekundach: duży napis (dopasowany do szerokości 760 px) na ciemnej "pigułce", żeby nie ginął na tle okna."""
    if t < until:
        p = ease(t / 0.25)
        size = 76
        while size > 40 and d.textlength(s, font=font(size)) > 760:
            size -= 2
        f = font(int(size * (0.85 + 0.15 * p)))
        w = d.textlength(s, font=f)
        d.rounded_rectangle([460 - w / 2 - 34, 360 - size * 0.75, 460 + w / 2 + 34, 360 + size * 0.75], radius=36, fill=(8, 8, 22))
        d.text((460, 360), s, font=f, fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=(10, 10, 20))


def times(pts, t):
    """pts: list of (t, 'HH:MM'); interpolate minutes."""
    def m(s):
        h, mm = s.split(":"); return int(h) * 60 + int(mm)
    def fmt(v):
        v = int(v) % (24 * 60); return f"{v // 60:02d}:{v % 60:02d}"
    if t <= pts[0][0]:
        return pts[0][1]
    for (a, sa), (b, sb) in zip(pts, pts[1:]):
        if t <= b:
            va, vb = m(sa), m(sb)
            if vb < va:
                vb += 24 * 60
            return fmt(va + (vb - va) * (t - a) / (b - a))
    return pts[-1][1]


def clamp_t(x):
    return max(0.0, min(1.0, x))


def make(spec):
    bg = room()
    DUR = spec["dur"]

    def draw(t):
        reset = t >= spec["reset"]
        tt = 0 if reset else t
        img = bg.copy()
        d = ImageDraw.Draw(img)
        d.text((460, 285), "L E P S Z E   J U T R O", font=font(24, True), fill=(90, 90, 130), anchor="mm")
        pillow(d, LX)
        pillow(d, RX)
        lface = spec["lface"](tt)
        rface = spec["rface"](tt)
        head(img, LX, lface, glow=spec.get("lphone", lambda x: False)(tt), col=(60, 80, 170))
        head(img, RX, rface, glow=spec.get("rphone", lambda x: False)(tt), col=(120, 80, 150))
        if spec.get("lphone", lambda x: False)(tt):
            phone(d, LX + 95, 1150, glow=False, s=0.9)
        if spec.get("rphone", lambda x: False)(tt):
            phone(d, RX - 95, 1150, glow=False, s=0.9)
        if rface == "sleep":
            for k in range(3):
                z = (t * 0.9 + k * 0.33) % 1
                d.text((RX + 90 + 22 * k, 960 - 90 * z), "z", font=font(40 + 10 * k), fill=WHITE, anchor="mm")
        if spec.get("note") and not reset and spec["note"][0] <= tt < spec["note"][1]:
            n0 = spec["note"][0]
            d.rounded_rectangle([RX - 110, 1160, RX + 110, 1322], radius=12, fill=(246, 240, 222))
            d.rectangle([RX - 110, 1160, RX + 110, 1180], fill=(214, 90, 90))
            for k, ln in enumerate([150, 120, 170]):
                a0 = n0 + 0.4 + k * 0.9
                f = ease((tt - a0) / 0.8)
                y = 1208 + k * 34
                d.line([(RX - 88, y), (RX - 88 + ln * f, y)], fill=(80, 84, 110), width=6)
                if f >= 1:
                    d.line([(RX + 72, y), (RX + 80, y + 8), (RX + 94, y - 8)], fill=(60, 170, 100), width=5)
            pf = clamp_t((tt - n0 - 0.4) / 2.7)
            if pf < 1:
                kx = RX - 88 + 120 * ((pf * 3) % 1)
                ky = 1208 + int(pf * 3) * 34
                d.polygon([(kx, ky), (kx + 40, ky - 26), (kx + 48, ky - 18), (kx + 8, ky + 8)], fill=(255, 200, 60))
        clock(d, times(spec["clock"], tt))
        if not reset and tt < spec.get("bubbles_until", 99):
            bubble_stack(img, spec.get("bx", LX - 5), 930, spec["bubbles"], tt, spec["b0"], every=spec.get("every", 0.85), size=34)
        if not reset:
            if spec.get("rbubbles") and tt < spec.get("rbubbles_until", 99):
                bubble_stack(img, RX, 930, spec["rbubbles"], tt, spec["rb0"], every=1.2, size=34)
            for n in spec.get("notifs", []):
                notif(d, tt, *n)
        top_hook(d, tt, spec["hook"], spec["hook_until"])
        label(d, LX, 1410, spec["labels"][0])
        label(d, RX, 1410, spec["labels"][1])
        if not reset:
            punchline(img, t, spec["punch"], *spec["punch_txt"], y=420)
            if spec.get("tip") and t >= spec["punch"] + 1.2:
                pa = ease((t - spec["punch"] - 1.2) / 0.4)
                for i, line in enumerate(spec["tip"]):
                    d2 = ImageDraw.Draw(img)
                    d2.text((460, 660 + i * 58), line, font=font(42, True), fill=(255, 214, 70), anchor="mm",
                            stroke_width=3, stroke_fill=(10, 10, 20))
        return img
    return DUR, draw


SPECS = {
    "ok": dict(
        dur=16.0, reset=15.0, hook="Dostajesz SMS: „ok.”", hook_until=2.2,
        labels=("OVERTHINKER", "LUZAK"),
        clock=[(0, "23:14"), (2.0, "23:14"), (9.5, "03:07"), (10.2, "07:30")],
        bubbles=["jest zła?", "co ja zrobiłem??", "kropka = koniec", "napisać „sorry”?", "a może zablokuje", "wyprowadzam się"],
        b0=2.4, every=1.05,
        notifs=[(10.4, "Ania", "sorki, pisałam w biegu :)")], bubbles_until=10.4,
        lface=lambda t: "happy" if t < 1.5 else ("worried" if t < 10.4 else "shock"),
        rface=lambda t: "happy" if t < 2.0 else ("sleep" if t < 10.2 else "happy"),
        lphone=lambda t: 0.8 < t < 10.4, rphone=lambda t: 0.8 < t < 1.8,
        punch=11.6, punch_txt=("TO SAMO „OK.”", "DWIE RÓŻNE NOCE.", "NOCE")),
    "lozko": dict(
        dur=16.0, reset=15.0, hook="23:00. Światło zgaszone.", hook_until=2.0,
        labels=("OVERTHINKER", "ŚPIOCH"),
        clock=[(0, "23:00"), (2.0, "23:00"), (9.8, "03:07"), (10.4, "07:00")],
        bubbles=["a jeśli jutro…", "ta akcja z 2016", "drzwi zamknięte?", "co by było, gdyby…", "po co to mówiłem", "już 3:07…"],
        b0=2.2, every=1.1, bx=275,
        notifs=[(10.4, "Budzik", "07:00 · wstawaj")], bubbles_until=10.4,
        lface=lambda t: "neutral" if t < 2.0 else ("worried" if t < 10.4 else "sad"),
        rface=lambda t: "sleep" if t < 10.4 else "happy",
        punch=11.6, punch_txt=("TO SAMO ŁÓŻKO.", "INNA GŁOWA.", "GŁOWA")),
    "robocze": dict(
        dur=16.0, reset=15.0, hook="Tęsknisz. Piszesz do niej.", hook_until=2.2,
        labels=("KASUJE", "WYSYŁA"),
        clock=[(0, "22:41"), (2.0, "22:41"), (9.6, "03:07")],
        bubbles=["hej", "hej, co u ciebie?", "(usuń)", "hej :)", "(usuń)", "nie, to głupie"],
        b0=2.4, every=1.0,
        rbubbles=["hej, tęsknię"], rb0=2.6, rbubbles_until=5.2,
        notifs=[(5.2, "Ona", "ja też <3", 690, 760, 170)],
        lface=lambda t: "neutral" if t < 2.0 else ("worried" if t < 9.6 else "sad"),
        rface=lambda t: "neutral" if t < 2.6 else ("happy" if t < 6.5 else "sleep"),
        lphone=lambda t: t > 1.0, rphone=lambda t: 1.0 < t < 6.5,
        punch=11.2, punch_txt=("TA SAMA TĘSKNOTA.", "INNA ODWAGA.", "ODWAGA")),
    "rozmowa": dict(
        dur=16.0, reset=15.0, hook="Jutro rozmowa o pracę.", hook_until=2.2,
        labels=("OVERTHINKER", "LUZAK"),
        clock=[(0, "22:30"), (2.0, "22:30"), (9.8, "03:07"), (10.4, "07:30")],
        bubbles=["a jak zapytają o wady?", "co jeśli zapomnę słów", "mam dziurę w CV", "powiem coś głupiego", "zaśpię i po sprawie", "już 3:07…"],
        b0=2.4, every=1.05,
        notifs=[(10.5, "Rekruter", "spotkanie jednak za tydzień :)")], bubbles_until=10.4,
        lface=lambda t: "neutral" if t < 2.0 else ("worried" if t < 10.4 else "shock"),
        rface=lambda t: "sleep" if t < 10.4 else "happy",
        lphone=lambda t: 5.0 < t < 10.4,
        punch=11.8, punch_txt=("TA SAMA ROZMOWA.", "INNA NOC.", "NOC")),
    # --- 29.11: nowe scenariusze; bx=275 trzyma dymki w bezpiecznej strefie (x >= 60), b0 wcześniej = szybszy hak ---
    "impreza": dict(
        dur=16.0, reset=15.0, hook="Wracasz z imprezy.", hook_until=2.0,
        labels=("OVERTHINKER", "LUZAK"),
        clock=[(0, "01:10"), (1.6, "01:10"), (9.8, "03:07"), (10.4, "10:00")],
        bubbles=["po co to mówiłem", "oni się śmiali…", "…ze mnie?", "ten żart był zły", "muszę przeprosić", "już 3:07…"],
        b0=1.6, every=1.1, bx=275,
        notifs=[(10.5, "Kasia", "super wieczór, dzięki! <3")], bubbles_until=10.4,
        lface=lambda t: "happy" if t < 1.2 else ("worried" if t < 10.4 else "shock"),
        rface=lambda t: "happy" if t < 1.6 else ("sleep" if t < 10.4 else "happy"),
        lphone=lambda t: 4.5 < t < 10.4,
        punch=11.8, punch_txt=("TA SAMA IMPREZA.", "INNY POWRÓT.", "POWRÓT")),
    "piec_lat": dict(
        dur=16.0, reset=15.0, hook="„Gdzie będziesz za 5 lat?”", hook_until=2.0,
        labels=("OVERTHINKER", "LUZAK"),
        clock=[(0, "23:40"), (1.6, "23:40"), (9.8, "03:07"), (10.4, "07:20")],
        bubbles=["za 5 lat?!", "wszyscy mają plan", "ja mam stos prania", "to już koniec?", "co ja robię…", "już 3:07…"],
        b0=1.6, every=1.1, bx=275,
        notifs=[(10.5, "Mama", "obiad o 14, przyjedziesz?")], bubbles_until=10.4,
        lface=lambda t: "neutral" if t < 1.6 else ("worried" if t < 10.4 else "happy"),
        rface=lambda t: "sleep" if t < 10.4 else "happy",
        punch=11.8, punch_txt=("TO SAMO PYTANIE.", "INNY SEN.", "SEN")),
    "niedziela": dict(
        dur=16.0, reset=15.0, hook="Niedziela, 21:00.", hook_until=2.0,
        labels=("OVERTHINKER", "LUZAK"),
        clock=[(0, "21:00"), (1.6, "21:00"), (9.8, "03:07"), (10.4, "07:00")],
        bubbles=["jutro poniedziałek", "mail od szefa?", "weekend minął…", "nic nie zrobiłem", "będzie źle", "już 3:07…"],
        b0=1.6, every=1.1, bx=275,
        notifs=[(10.5, "Szef", "poniedziałek wolny :)")], bubbles_until=10.4,
        lface=lambda t: "neutral" if t < 1.6 else ("worried" if t < 10.4 else "shock"),
        rface=lambda t: "sleep" if t < 10.4 else "happy",
        lphone=lambda t: 4.0 < t < 10.4,
        punch=11.8, punch_txt=("TA SAMA NIEDZIELA.", "INNY PONIEDZIAŁEK.", "PONIEDZIAŁEK")),
    # --- 29.11 wieczór: praktyczna puenta (trik na tę noc) ---
    "kartka": dict(
        dur=16.0, reset=15.0, hook="Znowu nie śpisz o 3:07?", hook_until=2.2,
        labels=("BEZ KARTKI", "Z KARTKĄ"),
        clock=[(0, "23:50"), (1.4, "23:50"), (9.8, "03:07"), (10.4, "07:00")],
        bubbles=["mail do szefa…", "rachunek do zapłaty", "co jeśli zapomnę?", "zadzwonić do mamy", "a ta rozmowa jutro…", "już 3:07…"],
        b0=1.0, every=1.1, bx=275,
        rbubbles=["wszystko zapisane"], rb0=5.0, rbubbles_until=7.8,
        note=(2.0, 99), tip=("Kartka i długopis przy łóżku.", "Wypisz myśli, odłóż je do rana."),
        notifs=[(10.5, "Budzik", "07:00 · wstawaj")], bubbles_until=10.4,
        lface=lambda t: "neutral" if t < 1.0 else ("worried" if t < 10.4 else "sad"),
        rface=lambda t: "neutral" if t < 6.0 else ("sleep" if t < 10.4 else "happy"),
        lphone=lambda t: 4.0 < t < 10.4,
        punch=11.6, punch_txt=("TA SAMA GŁOWA.", "INNA KARTKA.", "KARTKA")),
}


def add_music_ding(video, music, out, dur, ding_at):
    """Lofi pod spodem (-2 dB, ok. -15 LUFS) + krótki dźwięk powiadomienia w momencie zwrotu akcji (domyślny dźwięk TikToka nie jest potrzebny)."""
    fo = max(0, dur - 1.0)
    ms = int(ding_at * 1000)
    fc = (f"[1:a]volume=-2dB,afade=t=in:d=0.2,afade=t=out:st={fo}:d=1.0,atrim=0:{dur}[m];"
          f"sine=f=1175:d=0.18,afade=t=out:st=0.06:d=0.12,volume=-9dB,adelay={ms}|{ms}[d1];"
          f"sine=f=1568:d=0.30,afade=t=out:st=0.10:d=0.20,volume=-9dB,adelay={ms + 150}|{ms + 150}[d2];"
          f"[m][d1][d2]amix=inputs=3:normalize=0,atrim=0:{dur}[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-stream_loop", "-1", "-i", music,
                    "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    for name in sys.argv[1:]:
        spec = SPECS[name]
        dur, draw = make(spec)
        silent = f"{OUT}/{name}_silent.mp4"
        render_silent(dur, draw, silent)
        music = "/home/user/Filmiki/rolki/muzyka/lofi_vs_2.mp3"
        if spec.get("notifs") and name in ("impreza", "piec_lat", "niedziela", "kartka"):
            add_music_ding(silent, music, f"{OUT}/LJ_{name}.mp4", dur, spec["notifs"][0][0])
        else:
            add_music(silent, music, f"{OUT}/LJ_{name}.mp4", dur)
        os.remove(silent)
        print("ok", name)
