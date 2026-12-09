#!/usr/bin/env python3
"""Rolki z PRAWDZIWYM głosem właściciela (głosówki) + jego nagrania ekranu Vinted jako tło.
Silnik i grafika z reels_2811v (żółte napisy po 3 słowa, haczyk u góry, naklejki, wyróżnienia, efekty).
Konfiguracja każdej rolki w JOBS. Usage: reels_glos.py ban okazje ...   (SRC/SRC2 = katalogi z nagraniami)"""
import json, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import reels_2811v as V
from reels_2811v import P, hook, captions, sticker, spotlight, src_box, BG, build_bg, finish, font, YEL, BLK, WHITE, CX

D = "/home/user/Filmiki/rolki/2911g"
V.D = D


def load_words(name, fix):
    ws = [tuple(x) for x in json.load(open(f"{D}/{name}_words.json"))]
    out = []
    for w, a, b in ws:
        k = w.strip(".,!?").lower()
        w2 = fix.get(f"{k}@{a:.1f}", fix.get(k, w))
        if w2:
            out.append((w2, float(a), float(b)))
    return out


def comment_card(img, t, t0, word):
    k = P(t, t0, 0.2)
    if k <= 0:
        return
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([CX - 330, 640, CX - 330 + 660 * k, 860], radius=36, fill=WHITE)
    if k > 0.8:
        d.text((CX - 290, 700), "Napisz komentarz", font=font(34, True), fill=(120, 120, 120), anchor="lm")
        f = 96 if len(word) <= 8 else 80
        d.text((CX - 290, 790), word, font=font(f), fill=BLK, anchor="lm")


def bio_card(img, t, t0):
    k = P(t, t0, 0.2)
    if k <= 0:
        return
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([CX - 300, 660, CX - 300 + 600 * k, 840], radius=36, fill=YEL)
    if k > 0.8:
        d.text((CX, 750), "LINK W BIO ↑", font=font(84), fill=BLK, anchor="mm")


def make(job):
    J = JOBS[job]
    voice = f"{D}/{J['voice']}.mp3"
    ws = load_words(J["voice"], J.get("fix", {}))
    nocap = J.get("nocap", [])
    ws_cap = [w for w in ws if not any(a <= w[1] < b for a, b in nocap)]
    dur = ws[-1][2] + 0.6
    bgp = f"{D}/_bg_{job}.mp4"
    build_bg(J["segs"], bgp)
    bg = BG(bgp)
    hooks = J["hooks"]            # [(t0, a, b)]
    stickers = J.get("stickers", [])   # [(t0, t1, label, y, size, col)]
    spots = J.get("spots", [])         # [(t0, t1, box_src, label)]
    cta_t, cta_kind, cta_word = J.get("cta") or (99, None, None)

    def fit(label, size, maxw=860):
        while size > 30 and font(size).getlength(label) + 70 > maxw:
            size -= 2
        return size

    def draw(t, r):
        img = bg.next()
        if J.get("blur"):
            for b in J["blur"]:
                V.blur_box(img, b)
        for t0, t1, box, lab in spots:
            if t0 <= t < t1:
                bx = src_box(*box)
                spotlight(img, bx, P(t, t0, 0.2))
                if lab:
                    sticker(img, t, t0 + 0.1, lab, 330, bx[3] - 120 if bx[3] > 800 else bx[3] + 130, 120)
        for t0, t1, lab, y, size, col in stickers:
            if t0 <= t < t1:
                sticker(img, t, t0, lab, CX, y, fit(lab, size), col, BLK, -3)
        if t >= cta_t:
            img.paste(Image.blend(img, Image.new("RGB", img.size, (0, 0, 0)), 0.35))
            (comment_card(img, t, cta_t, cta_word) if cta_kind == "comment" else bio_card(img, t, cta_t))
        d = ImageDraw.Draw(img)
        cur = [h for h in hooks if t >= h[0]]
        if cur:
            t0, a, b = cur[-1]
            hook(d, t - t0, a, b, y=420 if t >= cta_t else 360)
        if not any(a <= t < b for a, b in nocap):
            captions(d, ws_cap, t)
        if J.get("disc"):
            V.shade(img, (CX - 300, 1462, CX + 300, 1508), 0.6)
            ImageDraw.Draw(img).text((CX, 1485), J["disc"], font=font(24, True), fill=(210, 210, 210), anchor="mm")
        return img
    sfx = [("whoosh", 0.0, -6)] + [("pop", s[0], -9) for s in stickers] + [("ding", s[0] + 0.1, -8) for s in spots] + ([("pop", cta_t, -5)] if cta_kind else [])
    finish(job, dur, draw, voice, J["out"], sfx)
    bg.p.kill()


BLOK_BLUR = [(96, 1150, 984, 1520)]   # wtopione stare napisy w nagraniu blokady
GR = (245, 245, 245)

JOBS = {
    "ban": dict(voice="g2", out="G1_ban_odblokowalem_kilkanascie_kont.mp4", blur=BLOK_BLUR, fix={"bane": "bana", "ban": "BAN,"},
                segs=[("blokada.mp4", 0.0, 5.5, 1, 0), ("blokada.mp4", 7.0, 12.6, 1, 0), ("blokada.mp4", 16.5, 21.0, 1, 1.5)],
                hooks=[(0.00, "BAN", "NA VINTED?"), (4.72, "ODBLOKOWAŁEM", "KILKANAŚCIE KONT"), (12.90, "NAPISZ", "„BAN”")],
                stickers=[(1.44, 4.62, "BEZ NOWEGO KONTA", 1000, 74, YEL), (9.02, 12.80, "POMOC ZA DARMO", 1000, 70, GR)],
                cta=(12.90, "comment", "BAN")),
    "okazje": dict(voice="g3", out="G2_okazje_strona_glowna.mp4",
                   fix={"gówną": "główną", "gównnej": "głównej", "wierzymy": "wyślę", "algoritm": "algorytm", "okazję": "OKAZJE,"},
                   segs=[("home1.mp4", 0.5, 3.5, 1, 1.6), ("home1.mp4", 10.1, 10.6, 1, 1.3), ("portfel_home3.mp4", 6.3, 6.8, 1, 1.0),
                         ("home1.mp4", 4.0, 9.8, 1, 0)],
                   spots=[(3.60, 4.60, (452, 200, 872, 945), "25 zł"), (5.10, 6.37, (452, 280, 872, 1060), "45 zł"),
                          (6.89, 7.89, (452, 160, 872, 650), "60 zł")],
                   hooks=[(0.00, "CODZIENNIE", "TAKIE OKAZJE"), (8.10, "NAPISZ", "„OKAZJE”")],
                   stickers=[(10.70, 99, "+ ALGORYTM STRONY GŁÓWNEJ", 1010, 52, GR)],
                   cta=(8.10, "comment", "OKAZJE")),
    "sprzedaz": dict(voice="g4", out="G3_rzeczy_sie_nie_sprzedaja.mp4", nocap=[(16.62, 99)],
                     fix={"pory": "podejrzane.", "żadnych": ""},
                     segs=[("portfel_home3.mp4", 5.6, 10.4, 1, 0), ("home1.mp4", 0.0, 7.0, 1, 0), ("jpg.mp4", 3.5, 9.2, 1, 1.5)],
                     hooks=[(0.00, "NIE SPRZEDAJĄ SIĘ?", "SPRAWDŹ 3 RZECZY"), (15.36, "RESZTA", "W PORADNIKU")],
                     stickers=[(2.80, 9.00, "1. DZIENNE ŚWIATŁO", 1000, 70, YEL), (9.10, 10.51, "2. MARKA + ROZMIAR", 1000, 70, GR),
                               (10.60, 15.26, "3. CENA TROCHĘ NIŻEJ", 1000, 70, YEL)],
                     cta=(15.36, "bio", None)),
    "podatki": dict(end_cta="PODATKI", voice="g5", out="G4_podatek_od_vinted.mp4", disc="Informacja ogólna, nie porada podatkowa.",
                    fix={"dajesz": "Sprzedajesz", "podajesz": "Sprzedajesz", "sprzedałeś": "sprzedajesz", "duże": "dłużej", "dorożej": "drożej", "używam": "urząd", "sprzedać@4.4": "sprzedajesz"},
                    segs=[("kupione.mp4", 0.0, 8.8, 0.8, 0), ("jpg.mp4", 3.5, 9.2, 1, 0), ("kupione.mp4", 10.8, 12.6, 1, 2.6)],
                    hooks=[(0.00, "BOISZ SIĘ", "PODATKU OD VINTED?"), (14.07, "TRZYMAJ", "DOWODY ZAKUPU")],
                    stickers=[(4.28, 7.96, "PO PÓŁ ROKU = 0 ZŁ", 1000, 76, YEL), (8.06, 13.88, "ODSPRZEDAŻ = HANDEL?", 1000, 66, GR),
                              (17.80, 99, "ZDJĘCIE Z DATĄ", 1000, 66, YEL)]),
    "dac7": dict(voice="g6", out="G5_dac7_dane_do_skarbowki.mp4", disc="Informacja ogólna, nie porada podatkowa.",
                 fix={"skarbowki": "skarbówki,", "co@8.4": "to", "poróżnuje": "porównuje", "pitem": "PIT-em.", "podejście": "podeślę,"},
                 segs=[("portfel_home3.mp4", 0.0, 4.4, 1, 0), ("kupione.mp4", 0.0, 8.8, 1, 0), ("home1.mp4", 0.0, 3.0, 1, 1.0)],
                 hooks=[(0.00, "DANE DO", "SKARBÓWKI?"), (12.12, "NAPISZ", "„DAC7”")],
                 stickers=[(2.20, 5.32, "30 SPRZEDAŻY LUB 2000 €", 1000, 60, YEL), (5.42, 8.10, "DANE + ILE + ZA ILE", 1000, 60, GR),
                           (8.20, 12.02, "RAPORT ≠ PODATEK", 1000, 70, YEL)],
                 cta=(12.12, "comment", "DAC7")),
    "ban2": dict(voice="g7", out="G6_ban_co_zrobic_ECK.mp4", blur=BLOK_BLUR,
                 fix={"bałę": "bana", "słyszycie": "piszcie", "adr": "ADR,"},
                 segs=[("blokada.mp4", 0.0, 5.5, 1, 0), ("blokada.mp4", 7.0, 12.6, 1, 0), ("blokada.mp4", 16.5, 26.0, 1, 1.0)],
                 hooks=[(0.00, "BAN NA VINTED?", "CO ZROBIĆ"), (6.32, "ODRZUCILI", "ODWOŁANIE?")],
                 stickers=[(2.01, 4.22, "1. BEZ NOWEGO KONTA", 1000, 70, YEL), (4.32, 6.23, "2. ODWOŁANIE + DOWODY", 1000, 66, GR),
                           (8.02, 12.91, "3. CENTRUM KONSUMENCKIE", 1000, 62, YEL), (13.00, 99, "POMOC BEZPŁATNA", 1000, 66, GR)]),
    "resell": dict(voice="g8", out="G7_resell_jak_nie_przepalic_kasy.mp4",
                   fix={"sprawdź": "sprawdźcie,", "wiedźcie": "liczcie", "wyźmę": "wyślę.", "lista": "LISTA,"},
                   segs=[("home1.mp4", 0.0, 4.8, 1, 0), ("jpg.mp4", 5.0, 9.2, 1, 0), ("home2_profil.mp4", 0.0, 7.0, 1, 0)],
                   hooks=[(0.00, "KUPUJESZ", "POD ODSPRZEDAŻ?"), (12.80, "NAPISZ", "„LISTA”")],
                   stickers=[(1.83, 4.68, "CENY SPRZEDANYCH", 1000, 72, YEL), (4.78, 6.77, "+ OCHRONA + WYSYŁKA", 1000, 66, GR),
                             (6.86, 10.60, "SPRAWDZAJ METKI", 1000, 70, YEL)],
                   cta=(12.80, "comment", "LISTA")),
    "wysylka": dict(voice="g9", out="G8_wysylka_dowod_dla_supportu.mp4",
                    fix={"kupując": "kupujący", "napiszcie@9.0": "napisze,", "oszczędzam": "oszczędza", "oszczędzają": "oszczędza", "uszuceniem": "oszustwem", "vinted?": "na Vinted?"},
                    segs=[("kupione.mp4", 0.0, 8.8, 1, 0), ("kupione.mp4", 10.8, 12.7, 1, 0), ("jpg.mp4", 3.5, 8.4, 1, 1.0)],
                    hooks=[(0.00, "JAK NIE DAĆ SIĘ", "OSZUKAĆ?"), (14.86, "ZAPISZ", "SOBIE TO")],
                    stickers=[(3.87, 6.29, "1. ZDJĘCIE RZECZY", 1000, 72, YEL), (6.40, 9.88, "2. PACZKA + ETYKIETA", 1000, 70, GR),
                              (10.00, 14.76, "= DOWÓD DLA SUPPORTU", 1000, 60, YEL)]),
}

if __name__ == "__main__":
    for n in sys.argv[1:]:
        make(n)
