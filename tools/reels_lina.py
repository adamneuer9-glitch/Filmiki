#!/usr/bin/env python3
"""GłódSukcesu: seria „Kto…?”, odcinek LINA (4 na 1; zwrot akcji: TY puszcza linę, a wymówki lecą na plecy).
Usage: reels_lina.py <dir> <p1.mp3> <p2.mp3>  -> <dir>/lina_voice.mp4 + lina_gap.txt (muzykę dodaje mix_twist.sh)"""
import math, os, subprocess, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, stickman, word_pop, find
from reels_2711 import dark_bg, RED, WHITE, GREY, DIM
from reels_schody import kicks, snap, dur, GAP

CX = 460
S = 0.68
GROUND = 1290
K = S / 0.55
HIP = GROUND - 196 * S + 6
LEAN = 0.55
LYING_L = dict(torso=1.45, la=1.2, ra=1.9, ll=1.35, rl=1.6)


def build(outdir, p1, p2):
    os.makedirs(outdir, exist_ok=True)
    L1 = dur(p1)
    G0 = L1 + 0.15
    G1 = G0 + GAP
    voice = f"{outdir}/lina_voice.mp3"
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
    names = ["WYMÓWKI", "STRACH", "LENISTWO", "TELEFON"]
    keys = ["wymowki", "strach", "lenistwo", "telefon"]
    pulse = [snap(ks, find(w1, k) or 3.0 + i) for i, k in enumerate(keys)]
    # TY traci grunt na uderzeniach basu (6 kroków do puszczenia liny)
    first = (find(w1, "a") or 8.0)
    t_start = pulse[3] + 0.4
    slides = [snap(ks, t_start + i * (G0 - 0.4 - t_start) / 5) for i in range(6)]
    team_x = [235, 330, 425, 520]
    ty_x0 = 800
    bg = dark_bg()

    def ty_x(t):
        n = 0.0
        for s in slides:
            if t >= s:
                n += 1
            if s <= t < s + 0.25:
                n += ease((t - s) / 0.25) - 1
        return ty_x0 - 26 * n

    def fall_k(i, t):
        s = G0 + 0.05 + i * 0.09
        return ease((t - s) / 0.5) if t > s else 0.0

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        k = ease(t / 0.3)
        shake = 0
        if G0 <= t < G0 + 0.5:
            shake = int(14 * math.sin(t * 90) * (1 - (t - G0) / 0.5))
        text(d, (CX, 345), "KTO WYGRA", int(84 * (0.8 + 0.2 * k)), WHITE)
        text(d, (CX, 440), "Z LINĄ?", int(84 * (0.8 + 0.2 * k)), RED)
        d.rounded_rectangle([CX - 120, 500, CX + 120, 548], radius=24, fill=(60, 60, 64))
        text(d, (CX, 524), "4 NA 1", 30, WHITE)
        d.line([(60, GROUND + 6 + shake), (860, GROUND + 6 + shake)], fill=(70, 70, 74), width=4)
        tx = ty_x(t)
        released = t >= G0
        ry = HIP - 70 * K + shake
        hand_l = team_x[3] + 47 * K
        hand_r = tx - 47 * K
        left_end = team_x[0] + 47 * K
        # lina
        if not released:
            d.line([(left_end, ry), (hand_r, ry)], fill=(200, 160, 90), width=8)
            fx = (hand_l + hand_r) / 2
            d.polygon([(fx, ry - 8), (fx, ry - 60), (fx + 40, ry - 34)], fill=RED)
            d.line([(fx, ry - 8), (fx, ry - 62)], fill=WHITE, width=4)
        else:
            u = ease((t - G0) / 0.7)
            sag = 150 * u
            pts = []
            for j in range(21):
                f = j / 20
                x = left_end - 60 * u + (hand_r - (left_end - 60 * u)) * f
                y = ry + sag * 4 * f * (1 - f)
                pts.append((x, y))
            d.line(pts, fill=(200, 160, 90), width=8)
        # drużyna (wymówki)
        for i, x in enumerate(team_x):
            fk = fall_k(i, t)
            hot = abs(t - pulse[i]) < 0.35 or (t >= pulse[i] and t < G0)
            col = WHITE if (t >= pulse[i] and t < G0) else GREY
            jerk = 0.12 * max(0.0, 1 - abs(t - pulse[i]) / 0.25) if t < G0 else 0
            lean = LEAN + 0.05 * math.sin(t * 7 + i) + jerk
            if fk <= 0:
                pose = dict(torso=lean, la=1.6, ra=1.7, ll=0.45, rl=-0.35, lle=0.2, rle=0.2)
                hx, hy, hr = stickman(d, x, HIP + shake, S, col, pose)
            else:
                torso = lean + (1.45 - lean) * fk
                pose = dict(torso=torso, la=1.6 + (1.2 - 1.6) * fk, ra=1.7 + (1.9 - 1.7) * fk, ll=0.45 + (1.35 - 0.45) * fk,
                            rl=-0.35 + (1.6 + 0.35) * fk, lle=0, rle=0)
                hipy = HIP + (GROUND - 24 - HIP) * fk
                hx, hy, hr = stickman(d, x - 45 * fk, hipy + shake, S, DIM, pose)
            lab = names[i]
            lc = (WHITE if (t >= pulse[i] and t < G0) else GREY) if fk <= 0 else DIM
            d.text((x - 40 * fk, (hy if fk <= 0 else GROUND - 90) - 62 - (34 if i % 2 else 0)), lab, font=anim.font(24, True), fill=lc, anchor="mm")
        # TY
        if not released:
            bob = 0.04 * math.sin(t * 9)
            pose = dict(torso=-LEAN + bob, la=-1.6, ra=-1.7, ll=-0.45, rl=0.35, lle=0.2, rle=0.2)
        else:
            pose = dict(torso=0, la=0.25, ra=-0.25)
        hx, hy, hr = stickman(d, tx, HIP + shake, S, WHITE, pose)
        d.text((tx, hy - 62), "TY", font=anim.font(26, True), fill=RED, anchor="mm")
        # zwrot akcji
        if G0 <= t < G1:
            fl = max(0.0, 1 - (t - G0) / 0.3)
            if fl > 0:
                img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), 0.85 * fl)
                d = ImageDraw.Draw(img)
            beat = abs(math.sin((t - G0) * math.pi / 0.46))
            text(d, (CX, 760), "PUSZCZASZ", int(88 + 18 * beat), RED, stroke=7)
        t_nap = find(w2, "napisz")
        t_co = find(w2, "co")
        if t_nap and t >= t_nap:
            k3 = ease((t - t_nap) / 0.25)
            text(d, (CX, 1400), "CO PUSZCZASZ?", int(100 * (0.7 + 0.3 * k3)), RED, stroke=6)
        else:
            word_pop(img, ws, t, 1500, WHITE, size=88)
        return img

    out = f"{outdir}/lina_voice.mp4"
    anim.render(total, draw, voice, out)
    print("G0", round(G0, 2), "G1", round(G1, 2), "dur", round(total + 0.6, 2), "pulse", [round(float(p), 2) for p in pulse],
          "slides", [round(float(s), 2) for s in slides])
    open(f"{outdir}/lina_gap.txt", "w").write(f"{G0:.2f} {G1:.2f}\n")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2], sys.argv[3])
