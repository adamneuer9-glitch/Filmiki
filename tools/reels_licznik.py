#!/usr/bin/env python3
"""GłódSukcesu, nowy format od 1.12: „LICZNIK / OBSTAW”.
Wnioski z danych (listopad, 44 filmy): hity miały widoczny licznik/stawkę (sekundy, metry, godziny), wynik niepewny do końca
i mocny tekst w 1. klatce. Klapy: porady, zasady, link w bio, przewidywalne „TY wygrywa”, długie zdania lektora na starcie.
Budowa: krótki lektor (hook) -> konkurs na liczniku bez lektora, muzyka pełną głośnością -> krótki lektor (wynik + pytanie).
Usage: reels_licznik.py podium|mors|deska   (pliki w rolki/0112g/)"""
import math, os, random, subprocess, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, stickman, word_pop, find
from reels_2711 import dark_bg, RED, WHITE, GREY, DIM
from reels_schody import kicks, snap, dur

D = os.path.join(os.path.dirname(__file__), "..", "rolki", "0112g")
CX = 460
GOLD = (245, 196, 66)
ICE = (120, 190, 235)


def face(d, hx, hy, hr, mood="ok", col=(20, 20, 22)):
    e = hr * 0.32
    for sx in (-1, 1):
        d.ellipse([hx + sx * e - hr * 0.1, hy - hr * 0.2, hx + sx * e + hr * 0.1, hy], fill=col)
    w = hr * 0.45
    if mood == "happy":
        d.arc([hx - w, hy - hr * 0.15, hx + w, hy + hr * 0.5], 20, 160, fill=col, width=max(2, int(hr * 0.12)))
    elif mood == "sad":
        d.arc([hx - w, hy + hr * 0.2, hx + w, hy + hr * 0.8], 200, 340, fill=col, width=max(2, int(hr * 0.12)))
    elif mood == "cold":
        d.line([(hx - w, hy + hr * 0.35), (hx - w / 2, hy + hr * 0.25), (hx, hy + hr * 0.35), (hx + w / 2, hy + hr * 0.25),
                (hx + w, hy + hr * 0.35)], fill=col, width=max(2, int(hr * 0.1)))
    else:
        d.line([(hx - w * 0.7, hy + hr * 0.35), (hx + w * 0.7, hy + hr * 0.35)], fill=col, width=max(2, int(hr * 0.12)))


def voice_track(name, p1, p2, gap):
    L1 = dur(p1)
    G0 = L1 + 0.1
    G1 = G0 + gap
    out = f"{D}/{name}_voice.mp3"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", p1, "-f", "lavfi", "-t", str(gap + 0.1), "-i",
                           "anullsrc=r=44100:cl=mono", "-i", p2, "-filter_complex",
                           "[0:a]aresample=44100,aformat=channel_layouts=mono[a];[1:a]aformat=channel_layouts=mono[b];"
                           "[2:a]aresample=44100,aformat=channel_layouts=mono[c];[a][b][c]concat=n=3:v=0:a=1[o]",
                           "-map", "[o]", "-c:a", "libmp3lame", "-q:a", "2", out])
    w1 = anim.words(p1)
    w2 = [(w, a + G1, b + G1) for w, a, b in anim.words(p2)]
    return out, G0, G1, list(w1), w2


def flash(img, t, t0, length=0.25, strength=0.8):
    if t0 <= t < t0 + length:
        a = strength * (1 - (t - t0) / length)
        return Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), a)
    return img


def confetti(d, t, t0, seed=3):
    if t < t0:
        return
    rnd = random.Random(seed)
    for i in range(70):
        x0 = rnd.uniform(60, 860)
        sp = rnd.uniform(250, 520)
        y = 280 + (t - t0) * sp - rnd.uniform(0, 300)
        if 280 < y < 1500:
            c = rnd.choice([RED, GOLD, WHITE, ICE])
            x = x0 + 20 * math.sin((t - t0) * 4 + i)
            d.rectangle([x, y, x + 10, y + 16], fill=c)


def mmss(sec):
    sec = int(sec)
    return f"{sec // 60}:{sec % 60:02d}"


# ======================================================================================
def contest(name, p1, p2, gap, title, badge, names, show_names, winner, order, fict_total, kind, end_text):
    """Konkurs na liczniku. order = kolejność odpadania (indeksy), winner = indeks zwycięzcy."""
    voice, G0, G1, w1, w2 = voice_track(name, p1, p2, gap)
    ws = w1 + w2
    total = ws[-1][2] + 0.6
    ks = kicks()
    elim = {}
    for j, idx in enumerate(order):
        elim[idx] = snap(ks, G0 + gap * (0.22 + 0.27 * j))
    bg = dark_bg()

    def counter(i, t):
        end = elim.get(i, G1)
        tt = min(max(t, G0), end) - G0
        return fict_total * tt / gap

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        k = ease(t / 0.25)
        text(d, (CX, 345), title[0], int(84 * (0.85 + 0.15 * k)), WHITE)
        text(d, (CX, 440), title[1], int(84 * (0.85 + 0.15 * k)), RED)
        d.rounded_rectangle([CX - 160, 500, CX + 160, 548], radius=24, fill=(60, 60, 64))
        text(d, (CX, 524), badge, 28, WHITE)
        if kind == "mors":
            draw_mors(d, img, t)
        else:
            draw_deska(d, img, t)
        # hook: obstaw (do startu konkursu)
        if t < G0:
            pul = 1 + 0.06 * math.sin(t * 9)
            text(d, (CX, 640), "OBSTAW: 1, 2, 3 CZY 4?", int(58 * pul), GOLD, stroke=5)
        # start konkursu
        if G0 <= t < G0 + 0.8:
            text(d, (CX, 640), "START!", int(110 * (0.7 + 0.3 * ease((t - G0) / 0.2))), RED, stroke=6)
        if t >= G1:
            text(d, (CX, 640), f"WYGRAŁ NR {winner + 1}", int(86 * (0.7 + 0.3 * ease((t - G1) / 0.25))), GOLD, stroke=6)
            confetti(d, t, G1)
        img = flash(img, t, G0)
        for e in elim.values():
            img = flash(img, t, e, 0.15, 0.45)
        img = flash(img, t, G1, 0.3, 0.8)
        d = ImageDraw.Draw(img)
        t_end = find(w2, end_text[1]) if end_text[1] else None
        if t_end and t >= t_end:
            text(d, (CX, 1440), end_text[0], int(84 * (0.7 + 0.3 * ease((t - t_end) / 0.25))), RED, stroke=6)
        elif not (G0 <= t < G1):
            word_pop(img, ws, t, 1470, WHITE, size=80)
        return img

    def label(i, t):
        if show_names or t >= G1 + 0.6:
            return names[i]
        return "???"

    def draw_mors(d, img, t):
        xs = [175, 335, 495, 655]
        S = 0.62
        wtop = 1150
        d.rectangle([70, wtop, 850, 1390], fill=(28, 70, 105))
        for j in range(12):  # fale
            x = 70 + ((j * 70 + t * 60) % 780)
            d.arc([x, wtop - 10, x + 60, wtop + 14], 200, 340, fill=ICE, width=4)
        for i, x in enumerate(xs):
            out = i in elim and t >= elim[i]
            hipy = 1215
            shiver = 0 if out else (2 + 9 * min(1, max(0, t - G0) / gap)) * math.sin(t * 60 + i)
            if out:
                te = t - elim[i]
                jx = x
                jy = hipy + (wtop - 196 * S + 6 - hipy) * ease(te / 0.4)
                pose = dict(torso=0.0, la=0.5, ra=-0.5, lae=-1.8, rae=1.8)
                hx, hy, hr = stickman(d, jx + 3 * math.sin(t * 50), jy, S, DIM, pose)
                face(d, hx, hy, hr, "sad")
                if te < 0.5:
                    for s in range(6):
                        a = s * 1.05
                        d.ellipse([x + 70 * math.cos(a) * te * 2 - 8, wtop - 40 * te * 2 * abs(math.sin(a)) - 8,
                                   x + 70 * math.cos(a) * te * 2 + 8, wtop - 40 * te * 2 * abs(math.sin(a)) + 8], fill=ICE)
            else:
                col = WHITE if (t >= G1 and i == winner) else (230, 230, 235)
                pose = dict(la=0.6, ra=-0.6, lae=-1.8, rae=1.8)
                hx, hy, hr = stickman(d, x + shiver, hipy, S, col, pose)
                face(d, hx + shiver, hy, hr, "happy" if (t >= G1 and i == winner) else "cold")
                # woda zasłania nogi
            if not out:
                d.rectangle([x - 70, wtop + 30, x + 70, 1390], fill=(28, 70, 105))
            # numer + licznik
            c = counter(i, t)
            ccol = RED if (i in elim and t >= elim[i]) else (GOLD if (t >= G1 and i == winner) else WHITE)
            d.ellipse([x - 30, 760, x + 30, 820], fill=(60, 60, 64))
            text(d, (x, 790), str(i + 1), 36, WHITE)
            text(d, (x, 880), mmss(c), 52, ccol)
            text(d, (x, 1420), label(i, t), 26, DIM if (i in elim and t >= elim[i]) else WHITE)

    def draw_deska(d, img, t):
        rows = [780, 940, 1100, 1260]
        S = 0.48
        for i, y in enumerate(rows):
            out = i in elim and t >= elim[i]
            d.line([(170, y + 6), (640, y + 6)], fill=(60, 60, 64), width=4)
            hipx = 330
            b, cang = 0.345, 0.1
            if not out:
                fatigue = min(1, max(0, t - G0) / gap)
                shake = (1 + 6 * fatigue) * math.sin(t * 50 + i * 2)
                hipy = y - 196 * S * math.sin(b) + shake
                pose = dict(torso=-math.pi / 2 + cang, la=0.0, ra=0.05, lae=math.pi / 2, rae=math.pi / 2 - 0.05,
                            ll=-(math.pi / 2 - b), rl=-(math.pi / 2 - b) + 0.04)
                col = WHITE if (t >= G1 and i == winner) else (230, 230, 235)
                hx, hy, hr = stickman(d, hipx, hipy, S, col, pose)
                face(d, hx, hy, hr, "happy" if (t >= G1 and i == winner) else "ok")
            else:
                te = min(1, (t - elim[i]) / 0.3)
                hipy = (y - 196 * S * math.sin(b)) + (196 * S * math.sin(b) - 10) * te
                pose = dict(torso=-math.pi / 2 + cang * (1 - te), la=0.0, ra=0.05, lae=math.pi / 2, rae=math.pi / 2,
                            ll=-(math.pi / 2 - b * (1 - te)), rl=-(math.pi / 2 - b * (1 - te)))
                hx, hy, hr = stickman(d, hipx, hipy, S, DIM, pose)
                face(d, hx, hy, hr, "sad")
            d.ellipse([75, y - 70, 135, y - 10], fill=(60, 60, 64))
            text(d, (105, y - 40), str(i + 1), 34, WHITE)
            c = counter(i, t)
            ccol = RED if out else (GOLD if (t >= G1 and i == winner) else WHITE)
            text(d, (770, y - 45), mmss(c), 56, ccol)
            lab = label(i, t)
            text(d, (770, y + 2), lab, 22 if len(lab) > 12 else 26, DIM if out else (GOLD if (t >= G1 and i == winner) else GREY))

    out = f"{D}/{name}_voice.mp4"
    anim.render(total, draw, voice, out)
    open(f"{D}/{name}_gap.txt", "w").write(f"{G0:.2f} {G1:.2f}\n")
    print(name, "G0", round(G0, 2), "G1", round(G1, 2), "dur", round(total + 0.6, 2), "elim", {k: round(float(v), 2) for k, v in elim.items()})


# ======================================================================================
def podium():
    name = "podium"
    gap = 5.5
    voice, G0, G1, w1, w2 = voice_track(name, f"{D}/podium_p1.mp3", f"{D}/podium_p2.mp3", gap)
    ws = w1 + w2
    total = ws[-1][2] + 0.6
    ks = kicks()
    beats = [k for k in ks if G0 <= k <= G1]
    bg = dark_bg()
    S = 0.55
    blocks = {2: (180, 1090, 300), 1: (360, 1020, 540), 3: (560, 1130, 720)}  # miejsce: (x0, top, x1)
    base = 1240
    crowd_rnd = random.Random(7)
    crowd = [(crowd_rnd.uniform(40, 1040), crowd_rnd.uniform(1290, 1470), crowd_rnd.uniform(26, 44)) for _ in range(60)]

    def stand(d, place, lab, col, mood, t, arms_up=True, ph=0.0):
        x0, top, x1 = blocks[place]
        x = (x0 + x1) / 2
        hip = top - 196 * S + 6
        up = 0.15 * math.sin(t * 6 + ph)
        pose = dict(la=math.pi - 0.5 + up, ra=math.pi + 0.5 - up) if arms_up else dict(la=0.3, ra=-0.3)
        hx, hy, hr = stickman(d, x, hip, S, col, pose)
        face(d, hx, hy, hr, mood)
        text(d, (x, hy - 70), lab, 24, col if col != DIM else GREY)

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        after = t >= G1
        hook_k = ease(t / 0.2)
        if not after:
            text(d, (CX, 340), "BYŁEŚ", int(96 * (0.8 + 0.2 * hook_k)), WHITE)
            text(d, (CX, 445), "OSTATNI.", int(96 * (0.8 + 0.2 * hook_k)), RED)
            text(d, (CX, 524), "ROK TEMU", 30, GREY)
        else:
            k2 = ease((t - G1) / 0.25)
            text(d, (CX, 340), "ROK", int(96 * (0.8 + 0.2 * k2)), WHITE)
            text(d, (CX, 445), "PÓŹNIEJ.", int(96 * (0.8 + 0.2 * k2)), GOLD)
        for p, (x0, top, x1) in blocks.items():
            d.rectangle([x0, top, x1, base], fill=(58, 58, 62))
            text(d, ((x0 + x1) / 2, (top + base) / 2 + 10), str(p), 90, (90, 90, 96))
        if t < G0:
            stand(d, 1, "DYSCYPLINA", (210, 210, 214), "happy", t)
            stand(d, 2, "MOTYWACJA", (190, 190, 194), "happy", t, ph=1)
            stand(d, 3, "TALENT", (190, 190, 194), "happy", t, ph=2)
            # TY obok podium, smutny
            hip = base - 196 * S + 6
            hx, hy, hr = stickman(d, 790, hip, S, WHITE, dict(la=0.15, ra=-0.15, torso=0.08))
            face(d, hx, hy, hr, "sad")
            text(d, (790, hy - 70), "TY", 28, RED)
        elif t < G1:
            # montaż: licznik dni, TY trenuje na uderzeniach basu
            tt = (t - G0) / gap
            day = int(1 + 364 * ease(tt) ** 1.3)
            d.rectangle([60, 960, 860, 1245], fill=(17, 17, 18))
            text(d, (CX, 650), f"DZIEŃ {day}", 110, GOLD, stroke=6)
            hits = sum(1 for b in beats if b <= t)
            ph = (hits % 2)
            sq = 0.35 if ph else 0.0
            hip = base - 196 * S * (1 - sq * 0.6) + 6
            pose = dict(torso=-0.1, la=math.pi - 0.2 if ph else 1.4, ra=math.pi + 0.2 if ph else -1.4,
                        ll=0.6 * sq + 0.15, rl=-0.6 * sq - 0.15, lle=-1.2 * sq, rle=1.2 * sq)
            hx, hy, hr = stickman(d, CX, hip, S * 1.3, WHITE, pose)
            face(d, hx, hy, hr, "ok")
            text(d, (CX, 900), ["TRENING", "SEN", "WODA", "ZNOWU TRENING", "BEZ WYMÓWEK"][min(4, hits % 5)], 44, WHITE)
        else:
            stand(d, 1, "TY", WHITE, "happy", t)
            stand(d, 2, "TY ROK TEMU", DIM, "ok", t, arms_up=False)
            stand(d, 3, "TY 2 LATA TEMU", DIM, "sad", t, arms_up=False)
            confetti(d, t, G1)
        # tłum
        for (x, y, rr) in crowd:
            jump = 10 * abs(math.sin(t * 5 + x)) if after else 0
            d.ellipse([x - rr * 0.55, y - rr * 1.3 - jump, x + rr * 0.55, y - rr * 0.2 - jump], fill=(34, 34, 38))
            d.rounded_rectangle([x - rr, y - rr * 0.25 - jump, x + rr, y + rr * 1.6], radius=int(rr * 0.6), fill=(30, 30, 34))
        img = flash(img, t, G0)
        for b in beats:
            img = flash(img, t, b, 0.12, 0.3)
        img = flash(img, t, G1, 0.35, 0.9)
        d = ImageDraw.Draw(img)
        t_ile = find(w2, "ile")
        if t_ile and t >= t_ile:
            text(d, (CX, 1440), "ILE DNI CI ZOSTAŁO?", int(70 * (0.7 + 0.3 * ease((t - t_ile) / 0.25))), RED, stroke=6)
        elif not (G0 <= t < G1):
            word_pop(img, ws, t, 1470, WHITE, size=80)
        return img

    out = f"{D}/{name}_voice.mp4"
    anim.render(total, draw, voice, out)
    open(f"{D}/{name}_gap.txt", "w").write(f"{G0:.2f} {G1:.2f}\n")
    print(name, "G0", round(G0, 2), "G1", round(G1, 2), "dur", round(total + 0.6, 2))


def mors():
    contest("mors", f"{D}/mors_p1.mp3", f"{D}/mors_p2.mp3", 12.0, ("KTO WYJDZIE", "OSTATNI?"), "LODOWATA WODA · 1°C",
            ["SZYBKI", "SILNY", "GADUŁA", "CICHY"], True, 3, [1, 2, 0], 214, "mors", ("KTO OBSTAWIŁ?", "kto"))


def deska():
    contest("deska", f"{D}/deska_p1.mp3", f"{D}/deska_p2.mp3", 11.5, ("KTO WYTRZYMA", "NAJDŁUŻEJ?"), "DESKA · PLANK",
            ["OD PONIEDZIAŁKU", "OD STYCZNIA", "ZACZĄŁ DZIŚ", "JAK BĘDZIE CZAS"], False, 2, [3, 0, 1], 377, "deska",
            ("KIEDY ZACZYNASZ?", "kiedy"))


if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    for n in sys.argv[1:]:
        globals()[n]()
