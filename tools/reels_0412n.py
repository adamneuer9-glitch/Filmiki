#!/usr/bin/env python3
"""VintedTips 4–5.12: nowe formaty po diagnozie „odgrzewanych kotletów”
(10+ rolek z rzędu „marka + kwota + słowa po obcemu” → 600–1 000 wyśw.).
Formaty: n1/n4 „Zgadnij cenę” (odliczanie + odsłona, prawdziwe zamówienie), n2 czerwone flagi oszustów,
n3 3 poprawki ogłoszenia (sprzedający), n5 rozmiar pachy–pachy, n6 literówki.
Silnik: pełny ekran 1080x1920 jak reels_v2, napisy słowo po słowie, pasek postępu.
Użycie: reels_0412n.py n1 n2 ..."""
import math, os, sys, json, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, word_pop
from reels_2711 import dark_bg, VBG1, VBG2, PINK, WHITE, GREY, TEAL, RED, GREEN, check, cross
from reels_v2 import put_photo, sticker, headline, card as order_card, progress, CX
from reels_0212v import lead_outro
from reels_0212p import goal_outro

D = "/home/user/Filmiki/rolki/0412n"
YEL = (255, 214, 60)


def fitsize(d, s, size, maxw=880):
    while d.textlength(s, font=anim.font(size)) > maxw and size > 30:
        size -= 2
    return size


def outro(kind):
    fn = lead_outro if kind == "slowa" else goal_outro
    def g(img, d, t, t0):
        lay = Image.new("RGB", (W, H), (0, 0, 0)); ld = ImageDraw.Draw(lay)
        fn(ld, t, t0)
        c = lay.crop((0, 200, W, 1000))
        img.paste(c, (0, 420), c.convert("L").point(lambda v: 255 if v > 8 else 0))
    return g


def pill(img, d, x0, y0, w, h, s, state, p=1.0):
    """state: idle | win | lose"""
    col = {"idle": (44, 48, 56), "win": GREEN, "lose": (34, 36, 40)}[state]
    off = int((1 - p) * 60)
    d.rounded_rectangle([x0, y0 + off, x0 + w, y0 + h + off], radius=h // 2, fill=col)
    fc = (110, 110, 115) if state == "lose" else WHITE
    text(d, (x0 + w // 2, y0 + h // 2 + off), s, fitsize(d, s, 56, w - 40), fc)
    if state == "lose":
        d.line([x0 + 30, y0 + h // 2 + off, x0 + w - 30, y0 + h // 2 + off], fill=RED, width=7)


def numcard(d, y, num, title, sub, p, numcol=PINK, w=900):
    x0 = CX - w // 2 + int((1 - p) * 120)
    d.rounded_rectangle([x0, y, x0 + w, y + 150], radius=30, fill=(36, 40, 48))
    d.ellipse([x0 + 24, y + 30, x0 + 114, y + 120], fill=numcol)
    text(d, (x0 + 69, y + 75), num, 54, (20, 20, 22))
    text(d, (x0 + 140, y + 52), title, fitsize(d, title, 52, w - 170), WHITE, anchor="lm")
    if sub:
        text(d, (x0 + 140, y + 108), sub, fitsize(d, sub, 36, w - 170), (190, 190, 195), anchor="lm", bold=True)


def redflag(d, x, y, s=1.0):
    d.line([x, y, x, y + 80 * s], fill=WHITE, width=int(7 * s))
    d.polygon([(x, y), (x + 60 * s, y + 18 * s), (x, y + 40 * s)], fill=RED)


def bubble(img, d, y, s, mine=False, p=1.0, col=None):
    f = anim.font(46, True)
    lines, cur = [], ""
    for w in s.split():
        if d.textlength((cur + " " + w).strip(), font=f) > 700:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    bw = max(d.textlength(l, font=f) for l in lines) + 70
    bh = 62 * len(lines) + 44
    x0 = (CX + 430 - bw) if mine else (CX - 430)
    off = int((1 - p) * 50)
    d.rounded_rectangle([x0, y + off, x0 + bw, y + bh + off], radius=34, fill=col or ((40, 120, 255) if mine else (235, 235, 238)))
    for i, l in enumerate(lines):
        text(d, (x0 + 35, y + 22 + 31 + i * 62 + off), l, 46, WHITE if mine else (20, 20, 24), anchor="lm", bold=True)
    return bh


def searchbar(d, y, q, t, t0, w=880, typing=True):
    x0 = CX - w // 2
    d.rounded_rectangle([x0, y, x0 + w, y + 110], radius=55, fill=(245, 245, 247))
    cx, cy = x0 + 60, y + 55
    d.ellipse([cx - 20, cy - 22, cx + 16, cy + 14], outline=(90, 90, 95), width=7)
    d.line([cx + 12, cy + 10, cx + 28, cy + 26], fill=(90, 90, 95), width=8)
    n = int(max(0, t - t0) * 14) if typing else len(q)
    s = q[:n]
    text(d, (x0 + 115, cy), s, 54, (20, 20, 24), anchor="lm")
    if int(t * 2.5) % 2 == 0:
        tx = x0 + 115 + d.textlength(s, font=anim.font(54)) + 6
        d.rectangle([tx, cy - 28, tx + 5, cy + 28], fill=(40, 120, 255))


def hoodie(d, cx, cy, s, col=(70, 80, 100)):
    pts = [(-150, -200), (-60, -230), (60, -230), (150, -200), (260, -60), (190, 10), (140, -60),
           (140, 230), (-140, 230), (-140, -60), (-190, 10), (-260, -60)]
    d.polygon([(cx + x * s, cy + y * s) for x, y in pts], fill=col)
    d.arc([cx - 70 * s, cy - 270 * s, cx + 70 * s, cy - 170 * s], 0, 180, fill=(40, 46, 58), width=int(14 * s))


def arrow(d, x0, y0, x1, y1, col, p=1.0, wdt=9):
    x1 = x0 + (x1 - x0) * p; y1 = y0 + (y1 - y0) * p
    d.line([x0, y0, x1, y1], fill=col, width=wdt)
    ang = math.atan2(y1 - y0, x1 - x0)
    for a0 in (ang, ang + math.pi):
        bx, by = (x1, y1) if a0 == ang else (x0, y0)
        d.polygon([(bx, by), (bx - 30 * math.cos(a0 - 0.45), by - 30 * math.sin(a0 - 0.45)),
                   (bx - 30 * math.cos(a0 + 0.45), by - 30 * math.sin(a0 + 0.45))], fill=col)


# --------------------------------------------------------------------------------------------
def prep(name, tempo=1.0):
    a = f"{D}/{name}.mp3"
    ws = json.load(open(f"{D}/{name}_words.json"))
    if tempo != 1.0:
        a2 = f"{D}/{name}_x.mp3"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", a, "-filter:a", f"atempo={tempo}", "-b:a", "192k", a2], check=True)
        ws = [[w, s / tempo, e / tempo] for w, s, e in ws]
        json.dump(ws, open(f"{D}/{name}_x_words.json", "w"), ensure_ascii=False)
        a = a2
    return a, ws


def T(ws, needle, nth=1, after=-1):
    import unicodedata
    def nn(s):
        s = unicodedata.normalize("NFKD", s.lower().replace("ł", "l")); return "".join(c for c in s if c.isalnum())
    k = 0
    for w, s, e in ws:
        if s >= after and nn(w).startswith(nn(needle)):
            k += 1
            if k == nth:
                return s
    raise KeyError(needle)


def run(name, ws, audio, draw_fn, out):
    dur = ws[-1][2] + 0.5
    bg = dark_bg(VBG1, VBG2)
    wl = [(w, s, e) for w, s, e in ws]
    def draw(t, r):
        img = bg.copy(); d = ImageDraw.Draw(img)
        draw_fn(img, d, t)
        progress(d, t, dur)
        word_pop(img, wl, t, 1500, YEL, size=96)
        return img
    if os.environ.get("PREV"):
        ims = [draw(dur * f, 0) for f in (0.03, 0.2, 0.42, 0.6, 0.8, 0.97)]
        g = Image.new("RGB", (W * 3, H * 2))
        for i, im in enumerate(ims):
            g.paste(im, ((i % 3) * W, (i // 3) * H))
        g.resize((W * 3 // 3, H * 2 // 3)).save(os.environ["PREV"] + f"/{out}.png"); return
    raw = f"{D}/{out}_raw.mp4"
    anim.render(dur, draw, audio, raw, tail=0.4)
    subprocess.run(["bash", "/home/user/Filmiki/tools/mix_music.sh", raw, "/home/user/Filmiki/rolki/muzyka/bounce_vinted.mp3", f"{D}/{out}.mp4", "-17"], check=True)
    os.remove(raw)


def guess(name, n, brand, opts, correct, price, cta, out, cy=760, h=560):
    audio, ws = prep(name)
    t_opts = [T(ws, o) for o, _ in opts]
    t_3, t_2, t_1 = T(ws, "Trzy"), T(ws, "dwa", after=T(ws, "Trzy")), T(ws, "jeden")
    t_rev = T(ws, opts[correct][0], nth=2)
    t_proof = T(ws, "Prawdziwe") if any(w.startswith("Prawdziwe") for w, *_ in ws) else T(ws, "prawdziwe")
    t_cta = T(ws, "Napisz", after=t_proof) if cta == "slowa" else T(ws, "Obserwuj")
    if cta == "slowa":
        t_cta = T(ws, "Chcesz")
    oc = outro(cta)

    def draw(img, d, t):
        if t >= t_cta:
            if cta == "slowa" and t < T(ws, "Napisz", after=t_cta):
                headline(d, "CO WPISUJĘ", "W WYSZUKIWARKĘ?", t, t_cta)
                put_photo(img, n, t, 0, cy=820, h=440)
                return
            oc(img, d, t, t_cta if cta != "slowa" else T(ws, "Napisz", after=t_cta)); return
        headline(d, "ILE ZAPŁACIŁEM?", brand, t, 0)
        x, y, w, hh = put_photo(img, n, t, 0, cy=cy, h=h)
        # odliczanie
        for tt, s in ((t_3, "3"), (t_2, "2"), (t_1, "1")):
            if tt <= t < tt + 0.7 and t < t_rev:
                k = ease((t - tt) / 0.25)
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
                r = int(150 * (0.6 + 0.4 * k))
                od.ellipse([CX - r, cy - r, CX + r, cy + r], fill=(10, 10, 12, 200))
                text(od, (CX, cy), s, int(220 * (0.6 + 0.4 * k)), YEL)
                img.paste(ov, (0, 0), ov)
        if t >= t_rev:
            sticker(img, price, x + w - 40, y + hh - 70, t, t_rev, size=120, col=GREEN)
        # odpowiedzi
        if t < t_proof:
            pw, gap = 290, 20
            x0 = CX - (3 * pw + 2 * gap) // 2
            for i, (o, lab) in enumerate(opts):
                if t >= t_opts[i]:
                    st = "idle" if t < t_rev else ("win" if i == correct else "lose")
                    pill(img, d, x0 + i * (pw + gap), 1150, pw, 120, lab, st, ease((t - t_opts[i]) / 0.2))
            if t_opts[-1] + 0.6 <= t < t_3:
                text(d, (CX, 1340), "NAPISZ SWÓJ TYP 👇".replace(" 👇", ""), 52, WHITE, stroke=3)
        else:
            c = order_card(n, 820)
            p = ease((t - t_proof) / 0.25)
            img.paste(c, (CX - 410, 1110 + int((1 - p) * 200)))
            text(d, (CX, 1110 + c.height + 40), "↑ moje prawdziwe zamówienie", 36, (190, 190, 195), bold=True)
    run(name, ws, audio, draw, out)


def n1():
    guess("n1_zgadnij_sweter", 56, "POLO RALPH LAUREN", [("Dwieście", "200 ZŁ"), ("czterdzieści", "140 ZŁ"), ("siedemdziesiąt", "76 ZŁ")],
          2, "76 ZŁ", "slowa", "N1_zgadnij_sweter", cy=790, h=620)


def n4():
    guess("n4_zgadnij_kurtka", 42, "KURTKA PUCHOWA", [("pięćdziesiąt", "150 ZŁ"), ("osiemdziesiąt", "80 ZŁ"), ("trzydzieści", "36 ZŁ")],
          2, "36 ZŁ", "obserwuj", "N4_zgadnij_kurtka", cy=790, h=620)


def n2():
    audio, ws = prep("n2_oszusci", 1.12)
    t_osz, t_flagi = T(ws, "oszustwo"), T(ws, "Cztery")
    items = [("Jeden", "Płatność poza Vinted", "przelew, BLIK, „na telefon”"),
             ("Dwa", "Link do WhatsAppa / Telegrama", "wyprowadza Cię z aplikacji"),
             ("Trzy", "„Formularz dostawy”", "prosi o dane karty = kradzież"),
             ("Cztery", "Cena za niska + 0 opinii", "markowa rzecz za grosze")]
    ti = [T(ws, k) if k != "Cztery" else T(ws, "Cztery", nth=2) for k, *_ in items]
    t_pay, t_cta = T(ws, "Płać"), T(ws, "Obserwuj")
    oc = outro("obserwuj")

    def draw(img, d, t):
        if t >= t_cta:
            oc(img, d, t, t_cta); return
        if t < t_flagi:
            text(d, (CX, 300), "DOSTAŁEŚ TO", 90, WHITE, stroke=5)
            text(d, (CX, 405), "NA VINTED?", 104, PINK, stroke=6)
            d.rounded_rectangle([CX - 440, 520, CX + 440, 1260], radius=40, fill=(24, 27, 32))
            d.ellipse([CX - 410, 550, CX - 330, 630], fill=(120, 120, 130))
            text(d, (CX - 300, 590), "nowe_konto_2026", 40, WHITE, anchor="lm", bold=True)
            text(d, (CX - 300, 630), "0 opinii", 32, (170, 170, 175), anchor="lm", bold=True)
            bubble(img, d, 700, "Napisz do mnie na WhatsAppie, dam taniej")
            if t >= t_osz:
                k = ease((t - t_osz) / 0.2)
                lay = Image.new("RGBA", (800, 200), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
                ld.rounded_rectangle([10, 10, 790, 190], radius=26, outline=RED + (255,), width=12)
                text(ld, (400, 100), "OSZUSTWO", int(120 * (0.7 + 0.3 * k)), RED)
                lay = lay.rotate(-8, expand=True, resample=Image.BICUBIC)
                img.paste(lay, (CX - lay.width // 2, 1000 - lay.height // 2), lay)
            return
        if t < t_pay:
            redflag(d, 140, 230)
            text(d, (CX + 40, 270), "4 CZERWONE FLAGI", fitsize(d, "4 CZERWONE FLAGI", 84, 760), RED, stroke=5)
            for i, (k, ttl, sub) in enumerate(items):
                if t >= ti[i]:
                    numcard(d, 420 + i * 185, str(i + 1), ttl, sub, ease((t - ti[i]) / 0.25), numcol=RED)
            return
        k = ease((t - t_pay) / 0.25)
        d.rounded_rectangle([CX - 300, 380, CX + 300, 780], radius=60, fill=GREEN)
        check(d, CX, 580, 2.6 * (0.7 + 0.3 * k), WHITE)
        text(d, (CX, 900), "PŁAĆ TYLKO", 96, WHITE, stroke=5)
        text(d, (CX, 1010), "W APLIKACJI", 104, GREEN, stroke=6)
        text(d, (CX, 1120), "wtedy działa ochrona kupujących", 46, WHITE, bold=True)
    run("n2_oszusci", ws, audio, draw, "N2_oszusci_flagi")


def n3():
    audio, ws = prep("n3_ogloszenie", 1.1)
    t_pop = T(ws, "Popraw")
    items = [("Jeden", "Zdjęcie na płasko", "dzienne światło, bez lampy"),
             ("Dwa", "Wymiary w opisie", "pachy–pachy i długość = mniej zwrotów"),
             ("Trzy", "Tytuł jak wyszukiwanie", "marka + rodzaj + rozmiar + kolor")]
    ti = [T(ws, "Jeden"), T(ws, "Dwa"), T(ws, "Trzy", after=T(ws, "Dwa"))]
    t_ex, t_cta = T(ws, "Marka"), T(ws, "Napisz")
    oc = outro("slowa")

    def draw(img, d, t):
        if t >= t_cta:
            oc(img, d, t, t_cta); return
        if t < t_pop:
            k = ease(t / 0.2)
            text(d, (CX, 330), "OGŁOSZENIE WISI?", fitsize(d, "OGŁOSZENIE WISI?", int(96 * (0.85 + 0.15 * k))), WHITE, stroke=5)
            text(d, (CX, 450), "NIKT NIE KUPUJE?", fitsize(d, "NIKT NIE KUPUJE?", 104), PINK, stroke=6)
            # makieta ogłoszenia
            d.rounded_rectangle([CX - 300, 560, CX + 300, 1270], radius=36, fill=(240, 240, 242))
            d.rounded_rectangle([CX - 270, 590, CX + 270, 1050], radius=24, fill=(150, 145, 140))
            hoodie(d, CX, 820, 0.8, col=(95, 90, 88))
            text(d, (CX - 270, 1100), "bluza", 48, (30, 30, 34), anchor="lm")
            text(d, (CX - 270, 1170), "40,00 zł", 44, (0, 120, 110), anchor="lm")
            text(d, (CX + 270, 1170), "? ? ?", 44, (150, 150, 155), anchor="rm")
            return
        text(d, (CX, 290), "POPRAW 3 RZECZY", fitsize(d, "POPRAW 3 RZECZY", 92), PINK, stroke=6)
        for i, (k, ttl, sub) in enumerate(items):
            if t >= ti[i]:
                numcard(d, 430 + i * 190, str(i + 1), ttl, sub, ease((t - ti[i]) / 0.25), numcol=TEAL)
        if t >= t_ex:
            p = ease((t - t_ex) / 0.25)
            d.rounded_rectangle([CX - 440, 1040 + int((1 - p) * 60), CX + 440, 1170 + int((1 - p) * 60)], radius=26, outline=TEAL, width=5)
            s = "Bluza Nike z kapturem M czarna"
            text(d, (CX, 1105 + int((1 - p) * 60)), s, fitsize(d, s, 50, 820), WHITE)
            text(d, (CX, 1220), "przykład tytułu", 34, (170, 170, 175), bold=True)
    run("n3_ogloszenie", ws, audio, draw, "N3_ogloszenie_3_poprawki")


def n5():
    audio, ws = prep("n5_rozmiar")
    t_raz, t_pp, t_dl, t_zap, t_pro, t_roz, t_kup, t_cta = (T(ws, "Zrób"), T(ws, "pachy"), T(ws, "długość"), T(ws, "Zapisz"),
                                                           T(ws, "Przed"), T(ws, "Różnica"), T(ws, "Kupuj"), T(ws, "Napisz"))
    oc = outro("slowa")

    def draw(img, d, t):
        if t >= t_cta:
            oc(img, d, t, t_cta); return
        if t < t_raz:
            k = ease(t / 0.2)
            text(d, (CX, 330), "KUPIŁEŚ M,", int(100 * (0.85 + 0.15 * k)), WHITE, stroke=5)
            text(d, (CX, 450), "PASUJE JAK S?", fitsize(d, "PASUJE JAK S?", 104), PINK, stroke=6)
            text(d, (CX - 200, 820), "M", 300, WHITE, stroke=6)
            text(d, (CX, 820), "≠", 200, RED)
            text(d, (CX + 200, 820), "M", 300, WHITE, stroke=6)
            text(d, (CX - 200, 1010), "marka A", 44, GREY, bold=True)
            text(d, (CX + 200, 1010), "marka B", 44, GREY, bold=True)
            return
        if t < t_pro:
            text(d, (CX, 290), "ZMIERZ SWOJĄ BLUZĘ", fitsize(d, "ZMIERZ SWOJĄ BLUZĘ", 84), WHITE, stroke=5)
            text(d, (CX, 380), "na płasko", 56, PINK, stroke=3)
            hoodie(d, CX, 800, 1.25)
            if t >= t_pp:
                arrow(d, CX - 170, 760, CX + 170, 760, YEL, ease((t - t_pp) / 0.4))
                text(d, (CX, 715), "pachy–pachy", 48, YEL, stroke=3)
                if t >= t_pp + 0.8:
                    text(d, (CX, 820), "56 cm", 56, WHITE, stroke=4)
            if t >= t_dl:
                arrow(d, CX + 230, 520, CX + 230, 1090, TEAL, ease((t - t_dl) / 0.4))
                text(d, (CX + 290, 820), "70 cm", 50, TEAL, anchor="lm", stroke=3)
            if t >= t_zap:
                d.rounded_rectangle([CX - 300, 1170, CX + 300, 1290], radius=30, fill=(255, 214, 60))
                text(d, (CX, 1230), "ZAPISZ W NOTATKACH", 46, (25, 25, 25))
            text(d, (CX, 1340), "wymiary przykładowe", 30, (150, 150, 155), bold=True) if t >= t_pp + 0.8 else None
            return
        text(d, (CX, 290), "PRZED ZAKUPEM", 96, WHITE, stroke=5)
        bubble(img, d, 430, "Dzień dobry, poproszę wymiary: pachy–pachy i długość", mine=True, p=ease((t - t_pro) / 0.25))
        if t >= t_pro + 1.3:
            bubble(img, d, 700, "57 i 71 cm 🙂".replace(" 🙂", ""), p=ease((t - t_pro - 1.3) / 0.25))
        if t >= t_roz:
            k = ease((t - t_roz) / 0.25)
            text(d, (CX, 960), "RÓŻNICA ≤ 2 CM?", fitsize(d, "RÓŻNICA ≤ 2 CM?", 96), YEL, stroke=5)
        if t >= t_kup:
            k = ease((t - t_kup) / 0.2)
            d.rounded_rectangle([CX - 260, 1080, CX + 260, 1250], radius=40, fill=GREEN)
            text(d, (CX, 1165), "KUPUJ", int(110 * (0.7 + 0.3 * k)), WHITE)
    run("n5_rozmiar", ws, audio, draw, "N5_rozmiar_pachy")


def n6():
    audio, ws = prep("n6_literowki")
    t_lit, t_pie = T(ws, "Literówki"), T(ws, "Sprawdzaj")
    pairs = [("ralf", "ralf lauren", "Ralph Lauren"), ("tomi", "tomi hilfiger", "Tommy Hilfiger"), ("nort", "nort face", "The North Face"),
             ("lewis", "lewis", "Levi's"), ("karhart", "karhart", "Carhartt")]
    tp = [T(ws, k, after=t_pie) for k, *_ in pairs]
    t_sp, t_ty, t_cta = T(ws, "Sprzedający"), T(ws, "więc"), T(ws, "Obserwuj")
    oc = outro("obserwuj")

    def draw(img, d, t):
        if t >= t_cta:
            oc(img, d, t, t_cta); return
        if t < t_pie:
            text(d, (CX, 300), "WPISZ NA VINTED", 88, WHITE, stroke=5)
            searchbar(d, 420, "nort face", t, 0.0)
            if t >= t_lit:
                k = ease((t - t_lit) / 0.25)
                text(d, (CX, 700), "LITERÓWKI", int(130 * (0.7 + 0.3 * k)), PINK, stroke=6)
                text(d, (CX, 830), "widzi mało kto", 64, WHITE, stroke=3)
                text(d, (CX, 960), "= mniej konkurencji", 56, TEAL, stroke=3)
            return
        if t < t_sp:
            text(d, (CX, 290), "5 LITERÓWEK", 100, PINK, stroke=6)
            text(d, (CX, 385), "sprawdzaj codziennie", 50, WHITE, bold=True)
            for i, (_, bad, good) in enumerate(pairs):
                if t >= tp[i]:
                    p = ease((t - tp[i]) / 0.25)
                    y = 480 + i * 150
                    x0 = CX - 450 + int((1 - p) * 100)
                    d.rounded_rectangle([x0, y, x0 + 900, y + 120], radius=30, fill=(36, 40, 48))
                    text(d, (x0 + 40, y + 60), bad, fitsize(d, bad, 54, 400), YEL, anchor="lm")
                    text(d, (x0 + 480, y + 60), "←", 50, GREY)
                    text(d, (x0 + 860, y + 60), good, fitsize(d, good, 40, 340), (190, 190, 195), anchor="rm", bold=True)
            return
        text(d, (CX, 330), "SPRZEDAJĄCY:", 70, WHITE, stroke=4)
        searchbar(d, 420, "Kurtka nort face M", t, t_sp, typing=False)
        text(d, (CX, 620), "KUPUJĄCY:", 70, WHITE, stroke=4)
        searchbar(d, 710, "the north face", t, t_sp + 0.8)
        cross(d, CX + 380, 765, 1.0, RED) if t > t_sp + 2.2 else None
        if t >= t_ty:
            k = ease((t - t_ty) / 0.25)
            text(d, (CX, 960), "TY JESTEŚ", int(100 * (0.7 + 0.3 * k)), WHITE, stroke=5)
            text(d, (CX, 1080), "PIERWSZY", int(120 * (0.7 + 0.3 * k)), GREEN, stroke=6)
    run("n6_literowki", ws, audio, draw, "N6_literowki_5")


if __name__ == "__main__":
    for nm in sys.argv[1:]:
        globals()[nm]()
