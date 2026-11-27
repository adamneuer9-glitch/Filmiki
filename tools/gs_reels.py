#!/usr/bin/env python3
"""GłódSukcesu stickman reels with voiceover. Safe zone: x 60..860, y 300..1500.
Usage: gs_reels.py g3|g4"""
import math, os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, stickman, word_pop, find
from reels_2711 import dark_bg, RED, WHITE, GREY, DIM, cross, fix

D = "/home/user/Filmiki/rolki/gs"
CX = 460  # visual centre of the safe zone


def title(d, t, l1, l2):
    k = ease(t / 0.3)
    text(d, (CX, 345), l1, int(80 * (0.8 + 0.2 * k)), WHITE)
    text(d, (CX, 435), l2, int(80 * (0.8 + 0.2 * k)), RED)


def run_pose(t, phase=0.0, speed=11):
    a = math.sin(t * speed + phase)
    return dict(torso=-0.22, la=0.9 * a, ra=-0.9 * a, lae=-0.5, rae=-0.5, ll=0.75 * a, rl=-0.75 * a,
                lle=0.5 * max(0, -a), rle=0.5 * max(0, a))


LYING = dict(torso=-1.45, la=-1.2, ra=-1.9, ll=-1.35, rl=-1.6)


# ======================= G3: kto dobiegnie =======================
def g3():
    a = f"{D}/g3_cel.mp3"
    ws = anim.words(a)
    dur = ws[-1][2] + 0.5
    obst = [("PORAŻKA", find(ws, "porazka")), ("HEJT", find(ws, "hejt")), ("BRAK KASY", find(ws, "brak"))]
    falls = [find(ws, "szczescie"), find(ws, "talent"), find(ws, "motywacja", 1)]
    t_upad, t_wstaj, t_bo = find(ws, "upadasz"), find(ws, "wstajesz"), find(ws, "bo")
    names = ["SZCZĘŚCIE", "TALENT", "MOTYWACJA", "TY"]
    lanes = [780, 1000, 1220, 1440]
    RX0 = 470
    bg = dark_bg()

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        title(d, t, "KTO DOBIEGNIE", "DO CELU?")
        dist = max(0, int(1000 - t * (1000 / dur)))
        text(d, (CX, 520), f"DO CELU: {dist} m", 40, GREY, bold=True)
        scroll = t * 520
        for y in lanes:  # ground with moving dashes
            d.line([(60, y + 5), (860, y + 5)], fill=(70, 70, 74), width=4)
            for k in range(-1, 10):
                x = 60 + ((k * 110 - scroll) % 880)
                d.line([(x, y + 22), (x + 40, y + 22)], fill=(55, 55, 58), width=4)
        # finish line
        if t_bo and t >= t_bo:
            fx = 860 - (t - t_bo) * 260
            fx = max(fx, RX0 + 150)
            d.rectangle([fx, 600, fx + 16, 1450], fill=WHITE)
            text(d, (fx + 8, 575), "CEL", 44, RED)
        # obstacles
        for nm, to in obst:
            if to is None:
                continue
            x = RX0 + 60 + (to - t) * 620
            if 40 < x < 900:
                d.rectangle([x - 22, 620, x + 22, 1450], fill=(150, 60, 64))
                tw = d.textlength(nm, font=anim.font(34))
                bx = min(max(x, 70 + tw / 2), 850 - tw / 2)
                d.rounded_rectangle([bx - tw / 2 - 16, 572, bx + tw / 2 + 16, 618], radius=10, fill=RED)
                text(d, (bx, 595), nm, 34, WHITE)
        # runners
        for i, (nm, y) in enumerate(zip(names, lanes)):
            col = WHITE if nm == "TY" else GREY
            s = 0.4
            hip = y - 98 * s * 2 + 6
            if i < 3 and falls[i] is not None and t >= falls[i]:
                ft = t - falls[i]
                x = RX0 - ft * 520
                if x > -120:
                    stickman(d, x, y - 20, s, DIM, LYING)
                lab_col = DIM
                lx = x
            elif nm == "TY" and t_upad and t_upad <= t < (t_wstaj or 1e9):
                stickman(d, RX0, y - 20, s, col, LYING)
                lab_col, lx = RED, RX0
            else:
                stickman(d, RX0, hip, s, col, run_pose(t, i * 0.9))
                lab_col, lx = (RED if nm == "TY" else WHITE), RX0
            if lx > 60:
                text(d, (max(150, lx - 190), y - 95), nm, 30, lab_col)
            if i < 3 and falls[i] is not None and t >= falls[i] and RX0 - (t - falls[i]) * 520 > 60:
                cross(d, RX0 - (t - falls[i]) * 520 + 60, y - 150, 0.9, RED)
        word_pop(img, ws, t, 1500, WHITE, size=80)
        return img
    anim.render(dur, draw, a, f"{D}/G3_kto_dobiegnie_silent_voice.mp4")


# ======================= G4: bez telefonu =======================
def g4():
    a = f"{D}/g4_telefon.mp3"
    ws = fix(anim.words(a), {"szusta.": "szósta.", "szusta": "szósta"})
    dur = ws[-1][2] + 0.5
    grabs = [find(ws, "siega"), find(ws, "drugi"), find(ws, "trzeci")]
    quotes = ["tylko sprawdzę godzinę", "tylko jedna wiadomość", "tylko 5 minut"]
    hours_pts = [(0, 0), (find(ws, "godzina", 1) or 1, 1), (find(ws, "godzina", 2) or 3, 2),
                 (find(ws, "godzina", 3) or 6, 4), (find(ws, "godzina", 4) or 9, 6)]
    t_piec, t_zost, t_ten = find(ws, "piec", 2) or find(ws, "piec"), find(ws, "zostajesz"), find(ws, "ten")
    names = ["ANIA", "KUBA", "OLA", "TY"]
    xs = [150, 340, 530, 720]
    bg = dark_bg()

    def lerp(pts, t):
        if t <= pts[0][0]:
            return pts[0][1]
        for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
            if t <= t1:
                return v0 + (v1 - v0) * (t - t0) / max(1e-6, t1 - t0)
        return pts[-1][1]

    def draw(t, r):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        title(d, t, "ILE WYTRZYMASZ", "BEZ TELEFONU?")
        h = int(lerp(hours_pts, t))
        text(d, (CX, 560), f"{h} h", 96, WHITE if h < 6 else RED)
        text(d, (CX, 625), "BEZ TELEFONU", 28, GREY, bold=True)
        for i, (nm, x) in enumerate(zip(names, xs)):
            lost = i < 3 and grabs[i] is not None and t >= grabs[i]
            col = WHITE if nm == "TY" else (DIM if lost else GREY)
            seat_y = 1180
            d.rectangle([x - 70, seat_y, x + 70, seat_y + 16], fill=(90, 90, 96))
            d.rectangle([x - 62, seat_y + 16, x - 52, seat_y + 140], fill=(80, 80, 86))
            d.rectangle([x + 52, seat_y + 16, x + 62, seat_y + 140], fill=(80, 80, 86))
            pose = dict(la=0.35, ra=-0.35, ll=0.35, rl=-0.35, lle=-0.4, rle=0.4)
            if lost:
                pose.update(ra=math.pi - 0.5, rae=-2.0)
            hx, hy, hr = stickman(d, x, seat_y - 4, 0.62, col, pose)
            if lost:
                px, py = hx + 18, hy + 56
                d.rounded_rectangle([px - 16, py - 28, px + 16, py + 28], radius=6, fill=(150, 180, 255))
                # time lost counter
                lost_h = 3 if (i == 2 and t_piec and t >= t_piec + 0.6) else 0
                mins = 5 if i == 2 and not lost_h else None
                lbl = f"+{lost_h} h" if lost_h else ("+5 min" if i == 2 else "+2 h")
                text(d, (x, hy - 120), lbl, 40, RED)
                if t - grabs[i] < 2.5:
                    tw = d.textlength(quotes[i], font=anim.font(28, True))
                    d.rounded_rectangle([x - tw / 2 - 16, hy - 210, x + tw / 2 + 16, hy - 160], radius=22, fill=(245, 245, 245))
                    text(d, (x, hy - 185), quotes[i], 28, (25, 25, 25), bold=True)
            else:
                # phone face-down on floor in front of them
                buzz = (nm == "TY" and t_zost and t >= t_zost and int(t * 12) % 2 == 0)
                ox = 6 if buzz else 0
                d.rounded_rectangle([x - 28 + ox, 1335, x + 28 + ox, 1360], radius=6, fill=(60, 60, 70))
                if buzz:
                    d.arc([x - 50, 1320, x + 50, 1375], 300, 60, fill=WHITE, width=3)
                    d.arc([x - 50, 1320, x + 50, 1375], 120, 240, fill=WHITE, width=3)
            lab = RED if nm == "TY" else (DIM if lost else WHITE)
            text(d, (x, 1420), nm, 34, lab)
            if lost:
                cross(d, x + 55, 1418, 0.8, RED)
        if t_ten and t >= t_ten:
            k = ease((t - t_ten) / 0.3)
            text(d, (CX, 760), "PANUJ NAD TELEFONEM", int(62 * (0.8 + 0.2 * k)), RED, stroke=4)
        word_pop(img, ws, t, 1495, WHITE, size=80)
        return img
    anim.render(dur, draw, a, f"{D}/G4_bez_telefonu_silent_voice.mp4")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[n]()
