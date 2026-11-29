#!/usr/bin/env python3
"""GłódSukcesu: seria „Kto…?”, odcinek SCHODY (zwrot akcji: lektor milknie, muzyka uderza, kamera pokazuje drugie piętro).
Usage: reels_schody.py <dir> <p1.mp3> <p2.mp3>   (renderuje <dir>/schody_voice.mp4 — sam głos, bez muzyki)
Muzykę (phonk) miksuje mix_twist.sh z luką na zwrot akcji."""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, stickman, word_pop, find
from reels_2711 import dark_bg, RED, WHITE, GREY, DIM, cross

CX = 460
GAP = 2.3
MUSIC = os.path.join(os.path.dirname(__file__), "..", "rolki", "muzyka", "phonk_glodsukcesu.mp3")
SX, SY, STW, STH, NST = 70, 1420, 108, 88, 6     # schody: start x, y podłogi, szerokość/wysokość stopnia, liczba stopni
S = 0.5


def kicks():
    """Czasy uderzeń basu w phonku (do synchronizacji cięć)."""
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", MUSIC, "-ac", "1", "-ar", "8000", "-f", "f32le", "-"])
    a = np.frombuffer(raw, np.float32)
    lo = np.convolve(a, np.ones(40) / 40, "same")
    env = np.convolve(lo ** 2, np.ones(160) / 160, "same")[::80]
    d = np.maximum(0, np.diff(env))
    thr = d.mean() + 1.2 * d.std()
    pk = [i for i in range(2, len(d) - 2) if d[i] > thr and d[i] == d[i - 2:i + 3].max()]
    t = np.array(pk) / 100.0
    t = list(t[np.insert(np.diff(t) > 0.15, 0, True)])
    first, per = t[0], 0.4615
    pre = []
    x = first - per
    while x > 0.3:
        pre.append(x)
        x -= per
    return sorted(pre) + t


def snap(ks, t, after=True):
    c = [k for k in ks if (k >= t if after else True)]
    return min(c, key=lambda k: abs(k - t)) if c else t


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


def climb_pose(t, ph=0.0):
    a = math.sin(t * 10 + ph)
    return dict(torso=-0.15, la=0.8 * a, ra=-0.8 * a, lae=-0.4, rae=-0.4, ll=0.7 * a, rl=-0.7 * a,
                lle=0.5 * max(0, -a), rle=0.5 * max(0, a))


SIT = dict(torso=-0.05, la=0.25, ra=0.05, ll=1.45, rl=1.45, lle=-1.3, rle=-1.3)
LYING = dict(torso=-1.45, la=-1.2, ra=-1.9, ll=-1.35, rl=-1.6)


def build(outdir, p1, p2):
    os.makedirs(outdir, exist_ok=True)
    L1 = dur(p1)
    G0 = L1 + 0.15                 # początek ciszy lektora (zwrot akcji)
    G1 = G0 + GAP                  # lektor wraca
    voice = f"{outdir}/schody_voice.mp3"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", p1, "-f", "lavfi", "-t", str(GAP + 0.15), "-i",
                           "anullsrc=r=44100:cl=mono", "-i", p2, "-filter_complex",
                           "[0:a]aresample=44100,aformat=channel_layouts=mono[a];[1:a]aformat=channel_layouts=mono[b];"
                           "[2:a]aresample=44100,aformat=channel_layouts=mono[c];[a][b][c]concat=n=3:v=0:a=1[o]",
                           "-map", "[o]", "-c:a", "libmp3lame", "-q:a", "2", voice])
    w1 = anim.words(p1)
    w2 = [(w, a + G1, b + G1) for w, a, b in anim.words(p2)]
    ws = list(w1) + w2
    total = ws[-1][2] + 0.5
    ks = kicks()
    # kroki TY na uderzeniach basu: NST stopni między 1.2 s a G0
    base = [0.6 + i * (G0 - 0.5 - 0.6) / (NST - 1) for i in range(NST)]
    steps = [snap(ks, t) for t in base]
    steps[-1] = min(steps[-1], G0 - 0.1)
    ev = {}
    for k, key, add in ((1, "pierwszy", 0.9), (2, "drugi", 0.9), (3, "trzeci", 1.0), (4, "czwarty", 1.0)):
        t = find(w1, key)
        ev[k] = snap(ks, (t or 3 * k) + add)
    names = ["DOŚĆ", "PORÓWNANIA", "CZEKANIE", "BÓL", "TY"]
    off = {1: 2.0, 2: 1.5, 3: 1.0, 4: 0.5, 5: 0.0}   # przewaga startowa (w stopniach)
    bg = dark_bg()

    def steps_done(t):
        n = 0
        for s in steps:
            if t >= s:
                n += 1
        # płynne wejście o 1 stopień przez 0.25 s
        frac = 0.0
        for s in steps:
            if s <= t < s + 0.25:
                frac = ease((t - s) / 0.25) - 1.0
        return n + frac

    def p_of(i, t):
        base_p = off[i] + steps_done(t)
        if i == 5:
            return min(base_p, NST)
        te = ev[i]
        if t < te:
            return min(base_p, NST - 0.4)
        return min(off[i] + steps_done(te), NST - 0.4)

    cam_t0 = G0 + 0.35

    def cam(t):
        return 700 * ease((t - cam_t0) / 1.3) if t > cam_t0 else 0

    def pos(p, cy):
        x = SX + STW * p + STW * 0.5
        y = SY - STH * p - STH * 0.5 + cy
        return x, y

    def stairs(d, cy):
        # pierwszy bieg schodów
        for i in range(NST):
            x0 = SX + STW * i
            y0 = SY - STH * (i + 1) + cy
            d.rectangle([x0, y0, x0 + STW, SY + cy + 40], fill=(44, 44, 48))
            d.line([(x0, y0), (x0 + STW, y0)], fill=(95, 95, 100), width=6)
        # podest + drugi bieg (w lewo, wyżej)
        top = SY - STH * NST + cy
        d.rectangle([SX + STW * NST, top, SX + STW * NST + 70, SY + cy + 40], fill=(44, 44, 48))
        d.line([(SX + STW * NST, top), (SX + STW * NST + 70, top)], fill=(95, 95, 100), width=6)
        for i in range(NST if cy > 0 else 0):
            x1 = SX + STW * NST - STW * i
            y1 = top - STH * (i + 1)
            d.rectangle([x1 - STW, y1, x1, top + 6], fill=(36, 36, 40))
            d.line([(x1 - STW, y1), (x1, y1)], fill=(80, 80, 86), width=6)

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        k = ease(t / 0.3)
        cy = cam(t)
        shake = 0
        if G0 <= t < G0 + 0.45:
            shake = int(14 * math.sin(t * 90) * (1 - (t - G0) / 0.45))
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        stairs(ld, cy + shake)
        for i in (1, 2, 3, 4, 5):
            p = p_of(i, t)
            x, fy = pos(p, cy + shake)
            col = WHITE if i == 5 else GREY
            moving = (i == 5 and t < G0) or (i != 5 and t < ev[i])
            pose = climb_pose(t, i * 0.9) if moving and abs(steps_done(t) - round(steps_done(t))) > 0.02 else dict(la=0.3, ra=-0.3)
            hip = fy - 196 * S + 6
            lab_col = RED if i == 5 else WHITE
            if i != 5 and t >= ev[i]:
                te = t - ev[i]
                col, lab_col = DIM, DIM
                if i == 1:      # staje i siada
                    pose, hip = SIT, fy - 70 * S
                elif i == 2:    # spada po schodach
                    fall_p = max(0.0, off[2] + steps_done(ev[2]) - 3.0 * te)
                    x, fy = pos(fall_p, cy + shake)
                    pose, hip = LYING, fy - 24
                elif i == 3:    # siada i czeka
                    pose, hip = SIT, fy - 70 * S
                else:           # ledwo idzie, wywraca się
                    pose, hip = (LYING, fy - 24) if te > 0.6 else (dict(torso=-0.5 + te, la=0.2, ra=-0.2), hip)
            hx, hy, hr = stickman(ld, x, hip, S, col, pose)
            ld.text((x, hy - 62), names[i - 1], font=anim.font(24, True), fill=lab_col, anchor="mm")
            if i != 5 and t >= ev[i]:
                ld.text((x + 38, hy - 8), "✕", font=anim.font(34, True), fill=RED, anchor="mm")
        img = Image.alpha_composite(img.convert("RGBA"), lay).convert("RGB")
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, W, 575], fill=(17, 17, 18))
        text(d, (CX, 345), "KTO WEJDZIE", int(84 * (0.8 + 0.2 * k)), WHITE)
        text(d, (CX, 440), "NA SZCZYT?", int(84 * (0.8 + 0.2 * k)), RED)
        d.rounded_rectangle([CX - 120, 500, CX + 120, 548], radius=24, fill=(60, 60, 64))
        text(d, (CX, 524), "SCHODY", 30, WHITE)
        # zwrot akcji: błysk + pulsujący znak zapytania w ciszy
        if G0 <= t < G1:
            fl = max(0.0, 1 - (t - G0) / 0.3)
            if fl > 0:
                img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), 0.85 * fl)
                d = ImageDraw.Draw(img)
            beat = abs(math.sin((t - G0) * math.pi / 0.46))
            text(d, (CX, 700), "?", int(300 + 60 * beat), RED, stroke=8)
        if t >= G1 and t < G1 + 3.2:
            k2 = ease((t - G1) / 0.25)
            text(d, (CX, 690), "1. PIĘTRO", int(110 * (0.7 + 0.3 * k2)), WHITE, stroke=6)
        t_nap = find(w2, "napisz")
        if t_nap and t >= t_nap:
            k3 = ease((t - t_nap) / 0.25)
            text(d, (CX, 1400), "TAK / NIE?", int(130 * (0.7 + 0.3 * k3)), RED, stroke=6)
        else:
            word_pop(img, ws, t, 1500, WHITE, size=88)
        return img

    out = f"{outdir}/schody_voice.mp4"
    anim.render(total, draw, voice, out)
    print("G0", round(G0, 2), "G1", round(G1, 2), "dur", round(total + 0.6, 2), "events", {k: round(v, 2) for k, v in ev.items()},
          "steps", [round(s, 2) for s in steps])
    open(f"{outdir}/schody_gap.txt", "w").write(f"{G0:.2f} {G1:.2f}\n")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2], sys.argv[3])
