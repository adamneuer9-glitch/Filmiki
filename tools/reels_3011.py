#!/usr/bin/env python3
"""30.11: @vint3dziaarzz, głos Kapi. Makieta telefonu (scena Vinted) + nagłówki. Usage: reels_3011.py link dac7 dni"""
import math, os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, font
from reels_2711 import dark_bg, RED, WHITE, GREY, PINK, GREEN, check, cross

D = "/home/user/Filmiki/rolki/3011"
CX = 460
TEAL = (0, 160, 170)
AMBER = (245, 170, 40)
SC = (20, 24, 30)          # tło ekranu
X0, Y0, X1, Y1 = 250, 320, 670, 1060   # telefon
SX0, SY0, SX1, SY1 = 266, 336, 654, 1044  # ekran


def P(t, t0, d=0.3):
    return ease((t - t0) / d)


def rr(d, b, f, r=24, **k):
    d.rounded_rectangle(b, radius=r, fill=f, **k)


def wrap(s, size, maxw):
    f = font(size); out, cur = [], ""
    for w in s.split():
        c = (cur + " " + w).strip()
        if f.getlength(c) <= maxw: cur = c
        else: out.append(cur); cur = w
    out.append(cur)
    return out


def phone(d, title=None, col=TEAL):
    rr(d, [X0, Y0, X1, Y1], (12, 12, 14), 56, outline=(80, 80, 86), width=6)
    rr(d, [SX0, SY0, SX1, SY1], SC, 44)
    rr(d, [CX - 50, SY0 + 10, CX + 50, SY0 + 32], (6, 6, 8), 11)
    if title:
        d.rectangle([SX0, SY0 + 46, SX1, SY0 + 110], fill=(30, 34, 42))
        text(d, (CX, SY0 + 78), title, 30, WHITE)
        d.rectangle([SX0, SY0 + 108, SX1, SY0 + 112], fill=col)


def bubble(d, y, side, msg, col=None, size=26, link=False):
    lines = wrap(msg, size, 280)
    w = int(max(font(size).getlength(l) for l in lines)) + 40
    h = 22 + 36 * len(lines)
    x0 = SX0 + 16 if side == "L" else SX1 - 16 - w
    rr(d, [x0, y, x0 + w, y + h], col or ((48, 52, 62) if side == "L" else TEAL), 22)
    for i, ln in enumerate(lines):
        c = (110, 180, 255) if link and i == len(lines) - 1 else WHITE
        text(d, (x0 + 20, y + 28 + 36 * i), ln, size, c, anchor="lm", bold=True)
        if link and i == len(lines) - 1:
            lw = font(size, True).getlength(ln)
            d.line([(x0 + 20, y + 44 + 36 * i), (x0 + 20 + lw, y + 44 + 36 * i)], fill=c, width=2)
    return y + h + 16


def stamp(img, label, col, cx, cy, size, angle, scale):
    from PIL import Image
    f = font(size); bb = f.getbbox(label)
    w, h = bb[2] - bb[0] + 60, bb[3] - bb[1] + 50
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.rounded_rectangle([0, 0, w - 1, h - 1], radius=14, outline=col + (255,), width=9)
    ld.text((w // 2, h // 2 - bb[1] // 2 + 3), label, font=f, fill=col + (255,), anchor="mm")
    L = L.rotate(angle, expand=True, resample=Image.BICUBIC)
    L = L.resize((max(1, int(L.width * scale)), max(1, int(L.height * scale))))
    img.paste(L, (int(cx - L.width / 2), int(cy - L.height / 2)), L)


def headline(d, t, t0, lines, colors=(WHITE, PINK)):
    for i, ln in enumerate(lines):
        p = P(t, t0 + 0.1 * i, 0.2)
        n = len(ln); sz = 84 if n < 12 else (68 if n < 17 else 56)
        text(d, (CX, 1150 + i * 95 + int((1 - p) * 30)), ln, int(sz * (0.8 + 0.2 * p)), colors[i % 2], stroke=4)


def eq(d, t, r):
    for k in range(15):
        hgt = 10 + 90 * min(1, r * 1.6) * (0.4 + 0.6 * abs(math.sin(t * 9 + k * 1.3)))
        d.rounded_rectangle([140 + k * 46, 1440 - hgt, 140 + k * 46 + 28, 1440], radius=8, fill=PINK if k % 2 else RED)


def drift(d, t, sym):
    for i in range(10):
        x = (i * 173) % 820 + 40
        y = ((i * 331) % 1500 + t * (40 + 20 * (i % 3))) % 1600 + 200
        text(d, (x, y), sym, 60 + 20 * (i % 3), (52, 30, 34))


def run(name, audio, scenes, sym, out, disclaimer=None):
    ws = anim.words(audio)
    dur = float(ws[-1][2]) + 0.6
    bg = dark_bg((26, 12, 14), (10, 8, 9))

    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        drift(d, t, sym)
        cur = [s for s in scenes if t >= s[0]][-1]
        t0, fn, hl = cur
        fn(img, d, t, t0)
        d = ImageDraw.Draw(img)
        headline(d, t, t0, hl)
        eq(d, t, r)
        if disclaimer:
            text(d, (CX, 1485), disclaimer, 24, GREY, bold=True)
        return img
    tmp = f"{D}/_tmp_{name}.mp4"
    anim.render(dur, draw, audio, tmp)
    os.system(f'bash {os.path.dirname(__file__)}/mix_music.sh {tmp} {D}/../muzyka/bounce_vinted.mp3 {D}/{out} -15 >/dev/null && rm {tmp}')


# ===================== K1: oszustwo na link =====================
def link():
    def s_listing(img, d, t, t0):
        phone(d, "Twoje ogłoszenie")
        rr(d, [SX0 + 30, SY0 + 140, SX1 - 30, SY0 + 470], (60, 64, 74), 18)
        # bluza
        d.polygon([(CX - 90, SY0 + 220), (CX - 40, SY0 + 190), (CX + 40, SY0 + 190), (CX + 90, SY0 + 220),
                   (CX + 70, SY0 + 260), (CX + 55, SY0 + 250), (CX + 55, SY0 + 420), (CX - 55, SY0 + 420),
                   (CX - 55, SY0 + 250), (CX - 70, SY0 + 260)], fill=(120, 130, 150))
        text(d, (SX0 + 30, SY0 + 510), "Bluza z kapturem", 30, WHITE, anchor="lm")
        text(d, (SX0 + 30, SY0 + 555), "120,00 zł", 34, TEAL, anchor="lm")
        if t > t0 + 0.8:
            k = P(t, t0 + 0.8, 0.25)
            rr(d, [SX0 + 16, SY0 + 600 + int((1 - k) * 30), SX1 - 16, SY0 + 680 + int((1 - k) * 30)], (48, 52, 62), 20)
            text(d, (SX0 + 40, SY0 + 640), "Nowa wiadomość od kupującego", 22, WHITE, anchor="lm", bold=True)

    def chat(n):
        def f(img, d, t, t0):
            phone(d, "Czat: kupujący")
            y = SY0 + 140
            y = bubble(d, y, "L", "Hej, biorę! Podaj numer albo napisz na WhatsApp")
            if n >= 2:
                y = bubble(d, y, "R", "Ok?")
                if t > t0 + 0.3 or n > 2:
                    y = bubble(d, y, "L", "Wysłałem link do odbioru pieniędzy: vlnted-wyplata.top", link=True)
                    if n == 2:
                        k = (t - t0) % 1.0
                        d.ellipse([SX1 - 150 - 30 * k, y - 60 - 30 * k, SX1 - 150 + 30 * k, y - 60 + 30 * k], outline=WHITE, width=4)
        return f

    def s_fake(img, d, t, t0):
        phone(d, "vlnted-wyplata.top", RED)
        text(d, (CX, SY0 + 180), "Odbierz 120,00 zł", 36, WHITE)
        for i, lab in enumerate(["Numer karty", "Data ważności", "CVV"]):
            y = SY0 + 250 + i * 110
            text(d, (SX0 + 30, y), lab, 22, GREY, anchor="lm", bold=True)
            rr(d, [SX0 + 30, y + 20, SX1 - 30, y + 80], (40, 44, 52), 12)
            k = min(1, max(0, (t - t0 - 0.3 * i) / 0.8))
            text(d, (SX0 + 50, y + 50), ("4532 •••• •••• 9012", "08/28", "•••")[i][:int(k * 19)], 26, WHITE, anchor="lm")
        rr(d, [SX0 + 30, SY0 + 600, SX1 - 30, SY0 + 670], GREEN, 20)
        text(d, (CX, SY0 + 635), "ODBIERZ PŁATNOŚĆ", 28, (20, 20, 20))
        if t > t0 + 1.6:
            stamp(img, "OSZUSTWO", RED, CX, SY0 + 400, 70, 14, 1.6 - 0.6 * P(t, t0 + 1.6, 0.18))

    def s_nolink(img, d, t, t0):
        phone(d, "Zapamiętaj")
        for i, (lab, y) in enumerate([("LINK", SY0 + 260), ("NUMER TELEFONU", SY0 + 480)]):
            rr(d, [SX0 + 40, y - 60, SX1 - 40, y + 60], (48, 52, 62), 20)
            text(d, (CX, y), lab, 40, WHITE)
            if t > t0 + 0.6 + 0.6 * i:
                k = P(t, t0 + 0.6 + 0.6 * i, 0.2)
                d.line([(SX0 + 50, y + 50), (SX0 + 50 + (SX1 - SX0 - 100) * k, y - 50)], fill=RED, width=12)
        text(d, (CX, SY0 + 640), "nie są potrzebne do wypłaty", 26, GREY, bold=True)

    def s_wallet(img, d, t, t0):
        phone(d, "Portfel")
        text(d, (CX, SY0 + 200), "Saldo", 28, GREY, bold=True)
        v = min(120.0, 120.0 * max(0, (t - t0 - 0.3)) / 1.2)
        text(d, (CX, SY0 + 270), f"{v:,.2f} zł".replace(",", " ").replace(".", ","), 64, WHITE)
        rr(d, [SX0 + 30, SY0 + 380, SX1 - 30, SY0 + 470], (34, 60, 44), 20)
        d.ellipse([SX0 + 50, SY0 + 400, SX0 + 100, SY0 + 450], fill=GREEN)
        check(d, SX0 + 75, SY0 + 425, 1.0, (20, 20, 20))
        text(d, (SX0 + 120, SY0 + 425), "Zamówienie zakończone", 24, WHITE, anchor="lm")
        text(d, (CX, SY0 + 560), "bez linków, bez kart", 26, GREY, bold=True)

    def s_onlychat(img, d, t, t0):
        phone(d, "Czat w aplikacji")
        y = SY0 + 150
        y = bubble(d, y, "L", "Napiszmy na WhatsApp?")
        y = bubble(d, y, "R", "Nie, rozmawiamy tylko tutaj.")
        k = P(t, t0 + 0.6, 0.25)
        d.polygon([(CX, SY0 + 470), (CX + 90, SY0 + 510), (CX + 80, SY0 + 610), (CX, SY0 + 660), (CX - 80, SY0 + 610), (CX - 90, SY0 + 510)],
                  fill=tuple(int(c * k) for c in GREEN))
        if k > 0.8:
            check(d, CX, SY0 + 565, 2.2, (20, 20, 20))

    def s_share(img, d, t, t0):
        phone(d, "Udostępnij")
        s = 1 + 0.08 * math.sin(t * 8)
        cx, cy = CX, SY0 + 380
        d.ellipse([cx - 110 * s, cy - 110 * s, cx + 110 * s, cy + 110 * s], fill=PINK)
        d.polygon([(cx - 40, cy + 40), (cx + 40, cy - 30), (cx + 40, cy - 60), (cx + 90, cy - 10), (cx + 40, cy + 40), (cx + 40, cy + 10)], fill=WHITE)
        text(d, (CX, SY0 + 580), "komuś, kto sprzedaje", 28, WHITE)

    scenes = [(0, s_listing, ["SPRZEDAJESZ?", "UWAŻAJ"]),
              (3.2, chat(1), ["PROSI O NUMER", "ALBO WHATSAPP"]),
              (7.3, chat(2), ["WYSYŁA LINK", "DO ODBIORU KASY"]),
              (9.9, s_fake, ["FAŁSZYWA STRONA", "CHCE DANE KARTY"]),
              (13.9, s_nolink, ["ŻADEN LINK", "NIE JEST POTRZEBNY"]),
              (19.9, s_wallet, ["KASA SAMA", "TRAFIA DO PORTFELA"]),
              (23.3, s_onlychat, ["TYLKO", "CZAT VINTED"]),
              (25.4, s_share, ["WYŚLIJ TO", "SPRZEDAWCY"])]
    run("link", f"{D}/k1_link.mp3", scenes, "!", "K1_oszustwo_link.mp4")


# ===================== K2: DAC7 =====================
def dac7(v="a"):
    V = dict(a=dict(audio="k2_dac7.mp3", out="K2_dac7_skarbowka.mp4", lub=8.1, eur=8.4, zero=18.0, T=[0, 4.3, 10.6, 12.4, 19.7, 23.3, 27.4]),
             b=dict(audio="k2b_dac7.mp3", out="K2_dac7_skarbowka_v2.mp4", lub=8.6, eur=8.9, zero=18.4, T=[0, 4.9, 10.7, 13.0, 19.5, 24.1, 27.7]),
             c=dict(audio="", out="", lub=5.0, eur=5.2, zero=14.0, T=[0, 2.2, 6.7, 9.4, 14.9, 18.3, 99]))[v]
    def s_mail(img, d, t, t0):
        phone(d, "Skrzynka")
        for i in range(3):
            y = SY0 + 150 + i * 120
            hl = i == 0
            k = P(t, t0 + 0.3 + 0.2 * i, 0.25)
            rr(d, [SX0 + 16, y, SX0 + 16 + int((SX1 - SX0 - 32) * k), y + 100], (60, 34, 38) if hl else (40, 44, 52), 18)
            if k > 0.9:
                text(d, (SX0 + 40, y + 34), ("Raport DAC7: Twoje dane", "Zamówienie wysłane", "Nowa wiadomość")[i], 24, WHITE, anchor="lm")
                text(d, (SX0 + 40, y + 70), ("przekazane do KAS", "paczka w drodze", "kupujący pyta o rozmiar")[i], 20, GREY, anchor="lm", bold=True)

    def bar(d, y, lab, val, mx, fmt, col):
        text(d, (SX0 + 30, y), lab, 24, GREY, anchor="lm", bold=True)
        rr(d, [SX0 + 30, y + 25, SX1 - 30, y + 75], (40, 44, 52), 25)
        w = int((SX1 - SX0 - 60) * min(1, val / mx))
        if w > 30:
            rr(d, [SX0 + 30, y + 25, SX0 + 30 + w, y + 75], col, 25)
        text(d, (CX, y + 120), fmt(val), 54, WHITE)

    def s_counts(img, d, t, t0):
        phone(d, "Twoja sprzedaż w roku")
        n = min(30, int(30 * max(0, t - t0 - 0.2) / 1.8))
        bar(d, SY0 + 170, "Liczba sprzedaży", n, 30, lambda v: f"{v} / 30", RED if n >= 30 else TEAL)
        if t >= V["lub"]:
            text(d, (CX, SY0 + 370), "LUB", 34, PINK)
            e = min(2000, int(2000 * max(0, t - V["eur"]) / 1.4))
            bar(d, SY0 + 420, "Przychód", e, 2000, lambda v: f"{v} €", RED if e >= 2000 else TEAL)

    def s_notax(img, d, t, t0):
        phone(d, "Raport DAC7")
        rr(d, [SX0 + 40, SY0 + 150, SX1 - 40, SY0 + 470], (236, 232, 222), 14)
        text(d, (CX, SY0 + 200), "RAPORT", 40, (30, 30, 34))
        for k in range(4):
            d.rounded_rectangle([SX0 + 70, SY0 + 250 + k * 45, SX1 - 70 - (k % 2) * 80, SY0 + 268 + k * 45], radius=8, fill=(200, 196, 186))
        text(d, (CX, SY0 + 560), "≠ PODATEK", 60, GREEN)

    def s_6m(img, d, t, t0):
        phone(d, "Własne rzeczy")
        y = SY0 + 300
        d.line([(SX0 + 50, y), (SX1 - 50, y)], fill=GREY, width=6)
        pts = [(SX0 + 60, "zakup", "10.03"), (SX0 + 180, "koniec mies.", "31.03"), (SX1 - 60, "+6 mies.", "po 30.09")]
        for i, (x, a, b) in enumerate(pts):
            if t > t0 + 0.4 * i:
                d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=TEAL if i < 2 else GREEN)
                text(d, (x, y - 70), a, 22, WHITE, bold=True)
                text(d, (x, y + 50), b, 20, GREY, bold=True)
        if t > t0 + 1.0:
            k = min(1, (t - t0 - 1.0) / 1.5)
            d.line([(SX0 + 180, y), (SX0 + 180 + (SX1 - SX0 - 240) * k, y)], fill=GREEN, width=10)
        if t > V["zero"]:
            rr(d, [SX0 + 40, SY0 + 470, SX1 - 40, SY0 + 580], (34, 60, 44), 22)
            text(d, (CX, SY0 + 525), "0 zł podatku", 44, GREEN)

    def s_resell(img, d, t, t0):
        phone(d, "Kupno pod odsprzedaż")
        rr(d, [SX0 + 30, SY0 + 170, CX - 15, SY0 + 330], (40, 44, 52), 20)
        rr(d, [CX + 15, SY0 + 170, SX1 - 30, SY0 + 330], (40, 44, 52), 20)
        text(d, (SX0 + 30 + (CX - 15 - SX0 - 30) // 2, SY0 + 215), "kupujesz", 22, GREY, bold=True)
        text(d, (SX0 + 30 + (CX - 15 - SX0 - 30) // 2, SY0 + 275), "50 zł", 44, WHITE)
        text(d, (CX + 15 + (SX1 - 30 - CX - 15) // 2, SY0 + 215), "sprzedajesz", 22, GREY, bold=True)
        text(d, (CX + 15 + (SX1 - 30 - CX - 15) // 2, SY0 + 275), "150 zł", 44, WHITE)
        if t > t0 + 0.8:
            stamp(img, "MOŻE BYĆ HANDEL", AMBER, CX, SY0 + 470, 40, 8, 1.5 - 0.5 * P(t, t0 + 0.8, 0.18))

    def s_receipts(img, d, t, t0):
        phone(d, "Dowody zakupu")
        for i in range(3):
            k = P(t, t0 + 0.25 * i, 0.25)
            x = SX0 + 70 + i * 40; y = SY0 + 160 + i * 50 + int((1 - k) * 60)
            rr(d, [x, y, x + 230, y + 330], (236, 232, 222), 10)
            text(d, (x + 115, y + 40), "PARAGON", 26, (40, 40, 44))
            for j in range(5):
                d.rectangle([x + 25, y + 80 + j * 40, x + 205 - (j % 2) * 50, y + 92 + j * 40], fill=(196, 192, 182))
        d.ellipse([CX + 60, SY0 + 520, CX + 150, SY0 + 610], fill=GREEN)
        check(d, CX + 105, SY0 + 565, 1.6, (20, 20, 20))

    def s_obs(img, d, t, t0):
        phone(d, "@vint3dziaarzz")
        k = P(t, t0, 0.3)
        rr(d, [SX0 + 50, SY0 + 300, SX1 - 50, SY0 + 400], tuple(int(c * k) for c in PINK), 50)
        text(d, (CX, SY0 + 350), "Obserwuj", 40, WHITE)

    T = V["T"]
    scenes = [(T[0], s_mail, ["DANE DO", "SKARBÓWKI?"]),
              (T[1], s_counts, ["30 SPRZEDAŻY", "LUB 2000 €"]),
              (T[2], s_notax, ["RAPORT", "TO NIE PODATEK"]),
              (T[3], s_6m, ["WŁASNE RZECZY", "PO 6 MIESIĄCACH"]),
              (T[4], s_resell, ["KUPUJESZ, ŻEBY", "ODSPRZEDAĆ?"]),
              (T[5], s_receipts, ["ZACHOWAJ", "DOWODY ZAKUPU"]),
              (T[6], s_obs, ["OBSERWUJ", "PO WIĘCEJ"])]
    run("dac7" + v, f"{D}/{V['audio']}", scenes, "€", V["out"], "Informacja ogólna, nie porada podatkowa.")


# ===================== K3: 2 dni =====================
def dni(v="a"):
    V = dict(a=dict(audio="k3_2dni.mp3", out="K3_2_dni_na_zgloszenie.mp4", big=2.6, T=[0, 4.2, 8.4, 13.2, 16.3, 19.9, 22.8]),
             b=dict(audio="k3b_2dni.mp3", out="K3_2_dni_na_zgloszenie_v2.mp4", big=4.7, T=[0, 5.8, 9.2, 13.2, 16.7, 19.7, 22.4]),
             c=dict(audio="", out="", big=1.4, T=[0, 2.4, 4.0, 7.8, 10.9, 14.0, 16.3]))[v]
    def s_delivered(img, d, t, t0):
        phone(d, "Powiadomienia")
        k = P(t, t0 + 0.3, 0.25)
        y = SY0 + 150 + int((1 - k) * -80)
        rr(d, [SX0 + 16, y, SX1 - 16, y + 110], (48, 52, 62), 20)
        d.rectangle([SX0 + 40, y + 25, SX0 + 100, y + 85], fill=AMBER)
        d.line([(SX0 + 40, y + 50), (SX0 + 100, y + 50)], fill=(120, 80, 20), width=4)
        text(d, (SX0 + 120, y + 38), "Paczka dostarczona", 26, WHITE, anchor="lm")
        text(d, (SX0 + 120, y + 76), "odbierz z paczkomatu", 20, GREY, anchor="lm", bold=True)
        if t > V["big"]:
            text(d, (CX, SY0 + 450), "2 DNI", int(120 * (0.7 + 0.3 * P(t, V["big"], 0.2))), RED, stroke=4)

    def s_timer(img, d, t, t0):
        phone(d, "Czas na zgłoszenie")
        rem = max(0, 48 * 3600 - (t - t0) * 9000)
        h, m, s = int(rem // 3600), int(rem % 3600 // 60), int(rem % 60)
        text(d, (CX, SY0 + 280), f"{h:02d}:{m:02d}:{s:02d}", 76, RED if h < 24 else WHITE)
        k = rem / (48 * 3600)
        rr(d, [SX0 + 40, SY0 + 380, SX1 - 40, SY0 + 420], (40, 44, 52), 20)
        rr(d, [SX0 + 40, SY0 + 380, SX0 + 40 + max(40, int((SX1 - SX0 - 80) * k)), SY0 + 420], RED, 20)
        rr(d, [SX0 + 40, SY0 + 500, SX1 - 40, SY0 + 580], AMBER, 24)
        text(d, (CX, SY0 + 540), "Mam problem", 30, (20, 20, 20))

    def s_closed(img, d, t, t0):
        phone(d, "Zamówienie")
        rr(d, [SX0 + 30, SY0 + 160, SX1 - 30, SY0 + 260], (40, 44, 52), 20)
        text(d, (CX, SY0 + 210), "Status: zakończone", 28, WHITE)
        for i in range(4):
            tt = (t - t0 - 0.4 * i) % 1.6
            if t - t0 > 0.4 * i:
                x = SX0 + 90 + (SX1 - SX0 - 180) * min(1, tt / 1.2)
                y = SY0 + 420 - 120 * math.sin(math.pi * min(1, tt / 1.2))
                d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=AMBER)
                text(d, (x, y), "zł", 20, (60, 40, 10))
        text(d, (SX0 + 90, SY0 + 500), "Ty", 26, GREY)
        text(d, (SX1 - 90, SY0 + 500), "sprzedający", 22, GREY, bold=True)

    def s_record(img, d, t, t0):
        phone(d, "Aparat")
        rr(d, [SX0 + 30, SY0 + 140, SX1 - 30, SY0 + 600], (50, 54, 64), 14)
        o = 30 * min(1, (t - t0) / 2)
        d.polygon([(CX - 120, SY0 + 400), (CX + 120, SY0 + 400), (CX + 120, SY0 + 540), (CX - 120, SY0 + 540)], fill=(170, 130, 80))
        d.polygon([(CX - 120, SY0 + 400), (CX - 160, SY0 + 360 - o), (CX - 10, SY0 + 360 - o), (CX, SY0 + 400)], fill=(190, 150, 95))
        d.polygon([(CX + 120, SY0 + 400), (CX + 160, SY0 + 360 - o), (CX + 10, SY0 + 360 - o), (CX, SY0 + 400)], fill=(190, 150, 95))
        if int(t * 2) % 2 == 0:
            d.ellipse([SX0 + 50, SY0 + 160, SX0 + 80, SY0 + 190], fill=RED)
        text(d, (SX0 + 95, SY0 + 175), "REC", 24, WHITE, anchor="lm")
        sec = int(t - t0)
        text(d, (SX1 - 60, SY0 + 175), f"00:{sec:02d}", 22, WHITE, anchor="rm")

    def s_buttons(img, d, t, t0):
        phone(d, "Czy wszystko OK?")
        rr(d, [SX0 + 40, SY0 + 220, SX1 - 40, SY0 + 320], GREEN, 26)
        text(d, (CX, SY0 + 270), "Wszystko OK", 34, (20, 20, 20))
        rr(d, [SX0 + 40, SY0 + 380, SX1 - 40, SY0 + 480], AMBER, 26)
        text(d, (CX, SY0 + 430), "Mam problem", 34, (20, 20, 20))
        if t > t0 + 0.4:
            k = P(t, t0 + 0.4, 0.2)
            d.line([(SX0 + 50, SY0 + 230), (SX0 + 50 + (SX1 - SX0 - 100) * k, SY0 + 310)], fill=RED, width=10)
        text(d, (CX, SY0 + 580), "najpierw sprawdź rzecz", 26, GREY, bold=True)

    def s_photos(img, d, t, t0):
        phone(d, "Przed wysyłką")
        for i in range(4):
            if t > t0 + 0.3 * i:
                x = SX0 + 40 + (i % 2) * 175; y = SY0 + 150 + (i // 2) * 220
                rr(d, [x, y, x + 160, y + 200], (60, 64, 74), 12)
                d.rectangle([x + 40, y + 60, x + 120, y + 150], fill=(120, 130, 150))
        if (t - t0) % 0.6 < 0.08:
            d.rectangle([SX0, SY0 + 112, SX1, SY1], fill=(230, 230, 230))
        text(d, (CX, SY0 + 620), "zdjęcia + waga paczki", 26, GREY, bold=True)

    def s_save(img, d, t, t0):
        phone(d, "Zapisz")
        s = 1 + 0.06 * math.sin(t * 8)
        cx, cy = CX, SY0 + 360
        d.polygon([(cx - 80 * s, cy - 120 * s), (cx + 80 * s, cy - 120 * s), (cx + 80 * s, cy + 120 * s), (cx, cy + 60 * s), (cx - 80 * s, cy + 120 * s)], fill=PINK)

    T = V["T"]
    scenes = [(T[0], s_delivered, ["COŚ NIE TAK?", "MASZ 2 DNI"]),
              (T[1], s_timer, ["2 DNI", "OD DORĘCZENIA"]),
              (T[2], s_closed, ["POTEM KASA", "IDZIE DALEJ"]),
              (T[3], s_record, ["ODBIERZ OD RAZU", "I NAGRAJ"]),
              (T[4], s_buttons, ["NIE KLIKAJ", "„WSZYSTKO OK”"]),
              (T[5], s_photos, ["SPRZEDAJESZ?", "RÓB ZDJĘCIA"]),
              (T[6], s_save, ["ZAPISZ", "NA PÓŹNIEJ"])]
    run("dni" + v, f"{D}/{V['audio']}", scenes, "48h", V["out"])


if __name__ == "__main__":
    for n in sys.argv[1:]:
        f, _, v = n.partition(":")
        globals()[f](v) if v else globals()[f]()
