#!/usr/bin/env python3
"""Seria „Rozproszony mózg” (nowa nisza GłódSukcesu): ludziki + lektor Darek, dzieje się coś na każdym uderzeniu basu.
Usage: reels_adhd.py kubek|objawy|piec_minut      (pliki w rolki/adhd/)
Format popularnych memów: POV, „powiedz, że masz X, nie mówiąc, że masz”, licznik/obstaw, ślepota czasowa.
Treści relatable, bez diagnozowania (mała adnotacja „to nie diagnoza”)."""
import math, os, subprocess, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, stickman, word_pop, find
from reels_2711 import dark_bg, RED, WHITE, GREY, DIM
from reels_schody import kicks, snap, dur, GAP
from reels_licznik import face, flash, confetti

D = os.path.join(os.path.dirname(__file__), "..", "rolki", "adhd")
CX = 460
GOLD = (245, 196, 66)
TEAL = (70, 190, 190)


def ft(ws, keys, nth=1, default=None):
    for k in keys:
        v = find(ws, k, nth)
        if v is not None:
            return v
    return default


def header(d, t, l1, l2, badge, fs=84):
    k = ease(t / 0.25)
    text(d, (CX, 345), l1, int(fs * (0.85 + 0.15 * k)), WHITE)
    text(d, (CX, 440), l2, int(fs * (0.85 + 0.15 * k)), RED)
    d.rounded_rectangle([CX - 170, 500, CX + 170, 548], radius=24, fill=(60, 60, 64))
    text(d, (CX, 524), badge, 28, WHITE)
    text(d, (CX, 584), "relatable • to nie diagnoza", 22, (110, 110, 116))


def walk_pose(t, ph=0.0):
    a = math.sin(t * 11 + ph)
    return dict(torso=-0.1, la=0.8 * a, ra=-0.8 * a, lae=-0.3, rae=-0.3, ll=0.7 * a, rl=-0.7 * a,
                lle=0.5 * max(0, -a), rle=0.5 * max(0, a))


# =============================== 1. KUBEK (POV) ===============================
def kubek():
    a = f"{D}/kubek.mp3"
    ws = anim.words(a)
    total = ws[-1][2] + 0.6
    ks = kicks()
    st = [(["butelk"], 150, "o, butelka!"), (["telefon"], 290, "tylko sprawdzę…"), (["pier", "nastaw"], 430, "pranie!"),
          (["szuflad"], 570, "szuflada!")]
    ev, prev = [], 0.0
    for i, (k, x, tx) in enumerate(st):
        e = snap(ks, max((ft(ws, k) or 4 + 2.2 * i) + 0.35, prev + 1.6))
        ev.append(e)
        prev = e
    t_final = snap(ks, max((find(ws, "kubek", 2) or total - 5) + 0.2, ev[-1] + 1.8))
    t_q = find(ws, "który") or total - 3
    pts = [(0.0, 700)] + [(ev[i], st[i][1]) for i in range(4)] + [(t_final, 700)]
    S = 0.75
    GY = 1290
    HIP = GY - 196 * S + 6
    bg = dark_bg()

    def xpos(t):
        x = pts[0][1]
        moving = False
        for ta, xa in pts[1:]:
            t0 = ta - 0.55
            if t >= ta:
                x = xa
                continue
            if t > t0:
                x = x + (xa - x) * ease((t - t0) / 0.55)
                moving = True
            break
        return x, moving

    def props(d, t, active):
        # butelka
        x = 150
        d.rounded_rectangle([x - 22, GY - 110, x + 22, GY], radius=8, fill=TEAL)
        d.rectangle([x - 8, GY - 150, x + 8, GY - 108], fill=TEAL)
        # telefon
        x = 290
        d.rounded_rectangle([x - 34, GY - 130, x + 34, GY], radius=10, fill=(40, 40, 46), outline=GOLD if active == 1 else (90, 90, 96), width=5)
        d.rounded_rectangle([x - 26, GY - 118, x + 26, GY - 20], radius=6, fill=(120, 170, 240) if active == 1 else (28, 28, 32))
        # pralka
        x = 430
        d.rounded_rectangle([x - 55, GY - 130, x + 55, GY], radius=10, fill=(70, 70, 76))
        d.ellipse([x - 34, GY - 105, x + 34, GY - 37], fill=(30, 30, 34), outline=(150, 150, 156), width=5)
        if active == 2:
            ang = t * 12
            d.line([(x, GY - 71), (x + 28 * math.cos(ang), GY - 71 + 28 * math.sin(ang))], fill=WHITE, width=6)
        # szuflada
        x = 570
        d.rounded_rectangle([x - 60, GY - 100, x + 60, GY], radius=8, fill=(90, 66, 44))
        d.rectangle([x - 50, GY - 90, x + 50, GY - 52], outline=(60, 44, 30), width=4)
        d.rectangle([x - 16, GY - 76, x + 16, GY - 68], fill=GOLD)
        if active == 3:
            d.rectangle([x - 60, GY - 100, x + 60, GY - 70], fill=(120, 90, 60))
        # kubek (cel)
        x = 770
        done = t >= t_final
        d.polygon([(x - 42, GY - 96), (x + 42, GY - 96), (x + 32, GY), (x - 32, GY)], fill=(215, 215, 220), outline=RED if done else WHITE)
        d.arc([x + 30, GY - 84, x + 70, GY - 30], 270, 90, fill=(215, 215, 220), width=8)
        if done:
            for sx, sy in ((-12, -60), (10, -35), (-4, -18)):
                d.ellipse([x + sx - 6, GY + sy - 6, x + sx + 6, GY + sy + 6], fill=(110, 78, 40))
        text(d, (x, GY + 52), "KUBEK", 24, RED if done else WHITE)

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        header(d, t, "POV: JEDNO", "ZADANIE", "UMYĆ KUBEK")
        # liczniki
        n = sum(1 for e in ev if t >= e)
        p = 0.0 if t < ev[0] else min(1.0, (t - ev[0]) / max(0.1, t_final - ev[0]))
        secs = p * (3 * 3600 + 12 * 60)
        for i, (lab, val, col) in enumerate([("ZACZĘTE", str(n), RED), ("SKOŃCZONE", "0", WHITE),
                                               ("CZAS", f"{int(secs // 3600)}:{int(secs % 3600 // 60):02d} h", GOLD)]):
            x = 160 + i * 300
            text(d, (x, 650), lab, 24, GREY, bold=True)
            text(d, (x, 710), val, 64, col, stroke=3)
        d.line([(60, GY + 6), (860, GY + 6)], fill=(70, 70, 74), width=4)
        act = -1
        for i, e in enumerate(ev):
            if e <= t < (ev[i + 1] if i < 3 else t_final):
                act = i
        props(d, t, act)
        for i, (k, x, tx) in enumerate(st):  # numerki stacji
            d.ellipse([x - 22, GY + 40, x + 22, GY + 84], fill=(60, 60, 64))
            text(d, (x, GY + 62), str(i + 1), 28, WHITE)
        x, moving = xpos(t)
        facing_final = t >= t_final
        pose = walk_pose(t) if moving else dict(la=0.3, ra=-0.3, torso=0.05 * math.sin(t * 5))
        hx, hy, hr = stickman(d, x, HIP, S, WHITE, pose)
        mood = "sad" if facing_final else ("happy" if (act >= 0 and not moving) else "ok")
        face(d, hx, hy, hr, mood)
        # dymek
        for i, e in enumerate(ev):
            if e <= t < e + 1.7:
                label = st[i][2]
                tw = d.textlength(label, font=anim.font(34, True))
                d.rounded_rectangle([x - tw / 2 - 18, hy - 128, x + tw / 2 + 18, hy - 76], radius=24, fill=(245, 245, 245))
                text(d, (x, hy - 102), label, 34, (25, 25, 25), bold=True)
        if facing_final and t < t_final + 2.2:
            text(d, (CX, 880), "A KUBEK? NADAL BRUDNY", int(54 * (0.8 + 0.2 * ease((t - t_final) / 0.2))), RED, stroke=5)
        img = flash(img, t, t_final, 0.3, 0.6)
        for e in ev:
            img = flash(img, t, e, 0.1, 0.25)
        d = ImageDraw.Draw(img)
        if t >= t_q:
            k = ease((t - t_q) / 0.25)
            text(d, (CX, 1420), "KTÓRY KROK TO TY?", int(78 * (0.7 + 0.3 * k)), RED, stroke=6)
            pul = 1 + 0.12 * abs(math.sin(t * 7))
            text(d, (CX, 1490), "1   2   3   4", int(56 * pul), WHITE, stroke=4)
        else:
            word_pop(img, ws, t, 1470, WHITE, size=84)
        return img

    out = f"{D}/kubek_voice.mp4"
    anim.render(total, draw, a, out)
    print("kubek", round(total + 0.6, 1), [round(float(e), 2) for e in ev], round(float(t_final), 2))


# =============================== 2. OBJAWY (powiedz, że masz, nie mówiąc) ===============================
def objawy():
    a = f"{D}/objawy.mp3"
    ws = anim.words(a)
    total = ws[-1][2] + 0.6
    ks = kicks()
    keys = [["jeden", "1"], ["dwa", "2"], ["trzy", "3"], ["cztery", "4"], ["pięć", "pięc", "5"]]
    def tok(i):
        for w, a_, b_ in ws:
            if w.strip() == f"{i + 1}.":
                return a_
        return ft(ws, keys[i])
    et = [snap(ks, (tok(i) or 3.5 + 3.4 * i)) for i in range(5)]
    t_nap = find(ws, "napisz") or total - 2
    t_ile = find(ws, "ile") or total - 3
    S = 0.8
    GY = 1290
    HIP = GY - 196 * S + 6
    bg = dark_bg()

    def scene(d, i, tt, t):
        if i == 0:   # drzwi + ?
            d.rectangle([540, 760, 760, 1290], outline=(130, 130, 136), width=8)
            d.rectangle([548, 768, 752, 1282], fill=(24, 24, 28))
            for j in range(3):
                text(d, (650 + 30 * (j - 1), 800 - 12 * j + 8 * math.sin(t * 6 + j)), "?", 80 + 20 * j, RED, stroke=4)
            text(d, (CX, 1360), "PO CO TU WSZEDŁEM?", 46, WHITE, stroke=4)
        elif i == 1:  # karty
            n = min(47, int(tt * 28))
            vis = min(14, n // 3 + 1)
            for j in range(vis):
                col = [(70, 120, 200), (200, 90, 90), (90, 170, 120), (200, 170, 70)][j % 4]
                y = 1230 - j * 28
                d.rounded_rectangle([480 + (j % 3) * 14, y, 780 + (j % 3) * 14, y + 70], radius=10, fill=col, outline=(20, 20, 24), width=3)
            text(d, (CX, 1360), f"OTWARTE KARTY: {n}", 52, GOLD, stroke=4)
        elif i == 2:  # zakupy
            for j in range(5):
                y = min(1150, 760 + max(0.0, tt - 0.22 * j) * 520)
                d.rectangle([500 + j * 50, y, 540 + j * 50, y + 42], fill=[RED, GOLD, TEAL, (200, 120, 220), WHITE][j])
            d.polygon([(480, 1160), (820, 1160), (780, 1290), (520, 1290)], outline=WHITE, fill=(34, 34, 38))
            d.line([(480, 1160), (440, 1120)], fill=WHITE, width=6)
            for wx in (560, 740):
                d.ellipse([wx - 18, 1290, wx + 18, 1326], fill=GREY)
            n = int(389 * min(1.0, tt / 1.3))
            text(d, (CX, 1380), f"ZAPŁACONO: {n} zł", 52, RED, stroke=4)
        elif i == 3:  # ważne vs nieważne
            f = min(1.0, tt / 1.6)
            secs = int(21600 * f)
            text(d, (CX + 140, 800), "NIEWAŻNE", 36, GREY, bold=True)
            d.rounded_rectangle([420, 830, 860, 890], radius=14, outline=GREY, width=4)
            if f > 0.05:
                d.rounded_rectangle([424, 834, 424 + 432 * f, 886], radius=12, fill=RED)
            text(d, (CX + 140, 940), f"{secs // 3600}:{secs % 3600 // 60:02d}:{secs % 60:02d} h", 60, WHITE, stroke=4)
            text(d, (CX + 140, 1050), "WAŻNE", 36, GREY, bold=True)
            d.rounded_rectangle([420, 1080, 860, 1140], radius=14, outline=GREY, width=4)
            text(d, (CX + 140, 1190), "0%", 60, GOLD, stroke=4)
        else:         # 5 projektów
            fr = [0.2, 0.6, 0.4, 0.8, 0.3]
            for j in range(5):
                y = 790 + j * 86
                d.rounded_rectangle([420, y, 860, y + 52], radius=12, outline=GREY, width=4)
                w = 432 * fr[j] * min(1.0, tt / 0.8)
                if w > 22:
                    d.rounded_rectangle([424, y + 4, 424 + w, y + 48], radius=10, fill=[TEAL, GOLD, RED, (200, 120, 220), WHITE][j])
                text(d, (850, y + 26), "", 20, WHITE)
            text(d, (CX, 1385), "ZACZĘTE: 5   SKOŃCZONE: 0", 44, RED, stroke=4)

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        header(d, t, "POWIEDZ, ŻE MASZ", "ROZPROSZONY MÓZG", "...NIE MÓWIĄC, ŻE GO MASZ", fs=64)
        idx = -1
        for i, e in enumerate(et):
            if t >= e - 0.05:
                idx = i
        n = idx + 1
        text(d, (CX, 655), f"MAM: {n}/5", int(74 + 8 * abs(math.sin(t * 6))) if n else 74, GOLD, stroke=5)
        d.line([(60, GY + 6), (860, GY + 6)], fill=(70, 70, 74), width=4)
        lx = 230
        mood = "ok"
        if idx == 0:
            tt = t - et[0]
            lx = 230 + 390 * ease(min(1.0, tt / 0.9))
            mood = "ok" if tt < 0.9 else "sad"
        elif idx >= 1:
            mood = ["ok", "sad", "happy", "ok", "sad"][idx]
        if idx >= 0:
            scene(d, idx, t - et[idx], t)
        bob = 0.06 * math.sin(t * 6)
        pose = walk_pose(t) if (idx == 0 and t - et[0] < 0.9) else dict(la=0.3 + bob, ra=-0.3 - bob, torso=0.04 * math.sin(t * 4))
        if idx == 4:
            pose = dict(la=math.pi - 0.3, ra=math.pi + 0.3)  # ręce na głowie
        hx, hy, hr = stickman(d, lx, HIP, S, WHITE, pose)
        face(d, hx, hy, hr, mood)
        for e in et:
            img = flash(img, t, e, 0.12, 0.3)
        d = ImageDraw.Draw(img)
        if t >= t_nap:
            k = ease((t - t_nap) / 0.25)
            text(d, (CX, 1430), "NAPISZ NUMER", int(92 * (0.7 + 0.3 * k)), RED, stroke=6)
        else:
            word_pop(img, ws, t, 1470, WHITE, size=80)
        return img

    out = f"{D}/objawy_voice.mp4"
    anim.render(total, draw, a, out)
    print("objawy", round(total + 0.6, 1), [round(float(e), 2) for e in et])


# =============================== 3. 5 MINUT (ślepota czasowa, zwrot akcji) ===============================
def piec_minut():
    p1, p2 = f"{D}/piec_p1.mp3", f"{D}/piec_p2.mp3"
    L1 = dur(p1)
    G0 = L1 + 0.1
    G1 = G0 + 7.0          # cisza lektora: zegar odlicza na uderzeniach basu
    voice = f"{D}/piec_voice.mp3"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", p1, "-f", "lavfi", "-t", str(G1 - G0 + 0.1), "-i",
                           "anullsrc=r=44100:cl=mono", "-i", p2, "-filter_complex",
                           "[0:a]aresample=44100,aformat=channel_layouts=mono[a];[1:a]aformat=channel_layouts=mono[b];"
                           "[2:a]aresample=44100,aformat=channel_layouts=mono[c];[a][b][c]concat=n=3:v=0:a=1[o]",
                           "-map", "[o]", "-c:a", "libmp3lame", "-q:a", "2", voice])
    w1 = anim.words(p1)
    w2 = [(w, a + G1, b + G1) for w, a, b in anim.words(p2)]
    ws = list(w1) + w2
    total = ws[-1][2] + 0.6
    ks = kicks()
    beats = [k for k in ks if G0 + 0.2 <= k <= G1 - 0.3]
    beats = beats[:8] if len(beats) >= 8 else beats
    labels = ["TIKTOK", "KUBEK", "FILMIK", "NOWA IDEA", "PRALKA", "TELEFON", "TYLKO SPRAWDZĘ", "WIADOMOŚCI"]
    S = 0.8
    HIP = 1336 - 196 * S + 6
    bg = dark_bg()

    def analog(d, cx, cy, r, minute_frac):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(30, 30, 36), outline=WHITE, width=6)
        for j in range(12):
            ang = j * math.pi / 6
            d.line([(cx + (r - 18) * math.sin(ang), cy - (r - 18) * math.cos(ang)), (cx + (r - 6) * math.sin(ang), cy - (r - 6) * math.cos(ang))],
                   fill=GREY, width=4)
        ang = minute_frac * 2 * math.pi
        d.line([(cx, cy), (cx + (r - 28) * math.sin(ang), cy - (r - 28) * math.cos(ang))], fill=GOLD, width=8)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=GOLD)

    def real_secs(t):
        if t < G0:
            return 5 * 60 * ease(min(1.0, max(0.0, (t - 2.0) / 3.0))) if t > 2 else 0
        if t >= G1:
            return 2 * 3600 + 47 * 60
        n = sum(1 for b in beats if t >= b)
        base = 5 * 60 + (2 * 3600 + 42 * 60) * (n / max(1, len(beats)))
        return base

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        header(d, t, "TYLKO", "5 MINUT", "ŚLEPOTA CZASU")
        # zegar w głowie
        text(d, (250, 690), "W GŁOWIE", 30, GREY, bold=True)
        analog(d, 250, 830, 120, 5 / 60)
        text(d, (250, 985), "5 min", 44, GOLD, stroke=3)
        # zegar prawdziwy
        text(d, (660, 690), "NA ZEGARZE", 30, GREY, bold=True)
        s = int(real_secs(t))
        late = t >= G1
        col = RED if (t >= G0) else WHITE
        text(d, (660, 830), f"{s // 3600}:{s % 3600 // 60:02d}", 110 if not late else 124, col, stroke=5)
        text(d, (660, 925), "h : min", 26, GREY)
        # ludzik
        lx = CX
        if t < G0:
            pose = dict(la=1.2, ra=0.9, lae=-1.0, rae=-1.0, torso=0.1)
            mood = "ok"
        elif t < G1:
            pose = dict(la=1.2 + 0.1 * math.sin(t * 9), ra=0.9, lae=-1.0, rae=-1.0, torso=0.1)
            mood = "happy"
        else:
            pose = dict(la=math.pi - 0.3, ra=math.pi + 0.3)
            mood = "sad"
        hx, hy, hr = stickman(d, lx, HIP, S, WHITE, pose)
        face(d, hx, hy, hr, mood)
        if t < G1:  # telefon w ręce
            d.rounded_rectangle([lx + 62, HIP - 118, lx + 98, HIP - 52], radius=8, fill=(120, 170, 240), outline=WHITE, width=3)
        d.line([(60, 1336), (860, 1336)], fill=(70, 70, 74), width=4)
        # etykiety w ciszy
        if G0 <= t < G1:
            for j, b in enumerate(beats):
                if b <= t < b + 1.1:
                    k = ease((t - b) / 0.15)
                    text(d, (170 if j % 2 else 750, 1200 + 40 * ((j // 2) % 2)), labels[j % len(labels)], int(42 * (0.7 + 0.3 * k)), WHITE, stroke=4)
        if t >= G1 and t < G1 + 2.5:
            text(d, (CX, 1000), "TO BYŁO 5 MINUT", int(50 * (0.8 + 0.2 * ease((t - G1) / 0.2))), RED, stroke=6)
        img = flash(img, t, G0, 0.3, 0.8)
        for b in beats:
            img = flash(img, t, b, 0.1, 0.25)
        img = flash(img, t, G1, 0.3, 0.8)
        d = ImageDraw.Draw(img)
        t_nap = find(w2, "napisz")
        if t_nap and t >= t_nap:
            k = ease((t - t_nap) / 0.25)
            text(d, (CX, 1420), "ILE NAPRAWDĘ?", int(92 * (0.7 + 0.3 * k)), RED, stroke=6)
        elif not (G0 <= t < G1):
            word_pop(img, ws, t, 1470, WHITE, size=80)
        return img

    out = f"{D}/piec_voice.mp4"
    anim.render(total, draw, voice, out)
    open(f"{D}/piec_gap.txt", "w").write(f"{G0:.2f} {G1:.2f}\n")
    print("piec", round(total + 0.6, 1), "G0", round(G0, 2), "G1", round(G1, 2), "beats", [round(float(b), 2) for b in beats])


if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    for n in sys.argv[1:]:
        globals()[n]()
