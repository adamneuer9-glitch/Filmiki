#!/usr/bin/env python3
"""01.12: @vint3dziaarzz, 3 rolki z głosówek właściciela (Tarczek_14/15/16).
kyc   = B1 „Też macie ten błąd przy wypłacie?” (screeny z grupy FB, zanonimizowane)
bany2 = „Jak sprzedawać dużo bez banów, cz. 2” (nagrania ekranu właściciela)
kasa  = „Vinted zablokował mi 2800 zł w portfelu” (nagranie blokady właściciela)
Usage: reels_0112s.py kyc bany2 kasa"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import anim
import reels_2811v as V
import reels_glos as G
import reels_pro as RP
from reels_2811v import P, sticker, font, BLK, WHITE, CX

D = "/home/user/Filmiki/rolki/0112s"
SHOTS = os.environ.get("SHOTS", "/tmp/claude-0/-home-user-Filmiki/ee26e793-17ca-545e-964e-6f6ce45050cc/scratchpad/screeny")
for m in (G, RP):
    m.D = D
V.D = D
RP.OUTD = D
W, H = 1080, 1920
ORANGE = (255, 150, 30)

# ---------- poprawki transkrypcji ----------
FIX_KYC = {"kruk": "Próg", "wypadek": "wypłaty", "pod@5.6": "potwierdzają", "wierząc@5.8": "", "w@6.2": "", "samość@6.2": "tożsamość",
           "doczekacie": "ile czekacie.", "i@21.9": "", "odzew": "odzewu,"}
FIX_BANY = {"rzucam": "wrzucam", "bo@10.0": "po", "dużych": "dużo", "przelełów": "przelewów", "blików": "BLIK-ów"}
FIX_KASA = {"komunika": "komunikat:", "chcemy": "chcę", "płacić": "wypłacić", "kasy": "kasę,", "wskakuje": "wyskakuje",
            "uprawiania": "uprawnień", "opisał": "odpisywał", "napisane": "napisałem", "vinted@22.0": "VINTED."}


# ---------- B1: błąd weryfikacji (screeny) ----------
def anon_kyc():
    im = Image.open(f"{SHOTS}/s3_fb_kyc_prog_platnosci.png").convert("RGB")
    for box in [(140, 195, 275, 315), (25, 310, 165, 455), (170, 312, 640, 368), (25, 535, 255, 635), (25, 725, 460, 865), (0, 2410, 1179, 2556)]:
        reg = im.crop(box).filter(ImageFilter.GaussianBlur(18))
        im.paste(reg, box[:2])
    return im


def card_paste(img, card, cx, top, h, border=ORANGE, scale=1.0):
    w = int(card.width * h / card.height * scale); hh = int(h * scale)
    c = card.resize((w, hh), Image.LANCZOS)
    x0, y0 = int(cx - w / 2), int(top + (h - hh) / 2)
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle([x0 + 8, y0 + 16, x0 + w + 8, y0 + hh + 16], radius=36, fill=170)
    img.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
    m = Image.new("L", (w, hh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, hh - 1], radius=30, fill=255)
    img.paste(c, (x0, y0), m)
    ImageDraw.Draw(img).rounded_rectangle([x0 - 3, y0 - 3, x0 + w + 2, y0 + hh + 2], radius=32, outline=border, width=5)
    return (x0, y0, w, hh)


def loop_arrow(d, cx, cy, r, t, col):
    a0 = (t * 400) % 360
    d.arc([cx - r, cy - r, cx + r, cy + r], a0, a0 + 290, fill=col, width=18)
    a = math.radians(a0 + 290)
    ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
    tx, ty = -math.sin(a), math.cos(a)
    d.polygon([(ex + 34 * tx, ey + 34 * ty), (ex - 26 * math.cos(a), ey - 26 * math.sin(a)), (ex + 26 * math.cos(a), ey + 26 * math.sin(a))], fill=col)


def kyc():
    voice = f"{D}/t14.mp3"
    ws = G.load_words("t14", FIX_KYC)
    dur = ws[-1][2] + 0.7
    src = anon_kyc()
    c_kyc = src.crop((0, 1390, 585, 2000))
    c_ver = src.crop((590, 1450, 1179, 1960))
    c_post = src.crop((0, 720, 1179, 1100))
    bg = Image.blend(src.resize((W, H)).filter(ImageFilter.GaussianBlur(28)), Image.new("RGB", (W, H), (0, 0, 0)), 0.55)
    T_VER, T_LOOP, T_GRP, T_BUG, T_CTA = 7.8, 9.1, 11.3, 15.0, 20.0

    def draw(t, r):
        img = bg.copy()
        top, h = 600, 700
        if t < T_VER:
            z = 1.0 + 0.04 * (t / T_VER)
            x0, y0, w, hh = card_paste(img, c_kyc, CX, top, h, scale=z)
            if t > 0.4:   # podświetlenie zdania o progu płatności
                k = P(t, 0.4, 0.3)
                sy = y0 + hh * 0.17; ey = y0 + hh * 0.34
                ImageDraw.Draw(img).rounded_rectangle([x0 + 10, sy, x0 + 10 + (w - 20) * k, ey], radius=10, outline=ORANGE, width=6)
        elif t < T_LOOP:
            card_paste(img, c_ver, CX, top, h, border=(60, 210, 120))
        elif t < T_GRP:
            flip = int((t - T_LOOP) / 0.35) % 2
            card_paste(img, c_kyc if flip == 0 else c_ver, CX, top, h, border=ORANGE if flip == 0 else (60, 210, 120))
            loop_arrow(ImageDraw.Draw(img), CX, top + h / 2, 150, t, ORANGE)
        elif t < T_BUG:
            card_paste(img, c_post, CX, 680, 270, border=(70, 130, 255))
            RP.chip(img, t, T_GRP + 0.6, "reinstalacja aplikacji", 1050, ORANGE)
            RP.chip(img, t, T_GRP + 1.6, "wylogowanie", 1160, ORANGE)
        else:
            card_paste(img, c_kyc, CX, top, h)
            sticker(img, t, T_BUG, "BŁĄD PO STRONIE VINTED?", CX, 980, 58, ORANGE, BLK, -3)
            if t >= 16.6:
                sticker(img, t, 16.6, "KASA ZABLOKOWANA", CX, 1110, 66, WHITE, BLK, 3)
        if t >= T_CTA:
            img = Image.blend(img, Image.new("RGB", (W, H), (0, 0, 0)), 0.4)
            G.comment_card(img, t, T_CTA, "MAM")
            sticker(img, t, T_CTA + 2.6, "cz. 2 wkrótce", CX, 1010, 60, ORANGE, BLK, -3)
        d = ImageDraw.Draw(img)
        if t < T_CTA:
            RP.hook_box(d, t, "TEŻ MASZ TEN BŁĄD", "PRZY WYPŁACIE?", ORANGE, y=380)
        else:
            RP.hook_box(d, t - T_CTA, "NAPISZ", "„MAM”", ORANGE, y=420)
        RP.cap_chunk(img, ws, t, ORANGE)
        RP.progress(img, t, dur, ORANGE)
        return img
    sfx = [("whoosh", 0.0, -8), ("ding", T_VER, -8), ("whoosh", T_LOOP - 0.1, -9), ("whoosh", T_GRP - 0.1, -9),
           ("pop", T_GRP + 0.6, -10), ("pop", T_GRP + 1.6, -10), ("pop", T_BUG, -8), ("pop", T_CTA, -6)]
    RP.finish("kyc", dur, draw, voice, "S1_blad_weryfikacji_wyplata.mp4", sfx)


# ---------- bany cz. 2 i kasa: silnik reels_pro ----------
G.JOBS["bany2"] = dict(
    voice="t15", out="", fix=FIX_BANY,
    segs=[("kupione.mp4", 0.0, 4.4, 1, 0), ("portfel_home3.mp4", 0.0, 4.4, 1, 0), ("jpg.mp4", 3.5, 9.2, 1, 0),
          ("kupione.mp4", 4.4, 8.8, 1, 2.0)],
    hooks=[(0, "BEZ BANÓW", "CZĘŚĆ 2"), (18.6, "A WY", "JAKIE MACIE ZASADY?")],
    stickers=[(9.6, 12.3, "1. BEZ MASOWYCH NOWYCH Z METKĄ", 1000, 60, V.YEL),
              (12.4, 15.3, "2. WŁASNE ZDJĘCIA", 1000, 60, V.YEL),
              (15.4, 99, "3. KASA TYLKO PRZEZ VINTED", 1000, 60, V.YEL)])
RP.STYLE["bany2"] = dict(acc="green", layout="card", zoom=0.0, trans="flash", cap="chunk", checklist=True, out="S2_bez_banow_cz2.mp4")

G.JOBS["kasa"] = dict(
    voice="t16", out="", fix=FIX_KASA, blur=G.BLOK_BLUR,
    segs=[("blokada.mp4", 16.5, 19.5, 1, 0), ("blokada.mp4", 0.0, 2.6, 1, 0), ("blokada.mp4", 7.0, 8.6, 1, 0),
          ("blokada.mp4", 10.5, 12.5, 1, 0), ("blokada.mp4", 0.5, 3.0, 1, 0), ("blokada.mp4", 19.5, 30.0, 1, 1.0)],
    hooks=[(0, "2800 ZŁ", "ZABLOKOWANE"), (11.8, "ODBLOKOWANIE", "PO 3 TYGODNIACH"), (21.7, "NAPISZ", "„VINTED”")],
    stickers=[(7.3, 9.5, "BRAK UPRAWNIEŃ DO WYPŁATY", 1000, 56, V.YEL),
              (9.6, 11.7, "SUPPORT: AUTOMATY", 1000, 64, (245, 245, 245)),
              (15.4, 21.6, "UOKiK UKARAŁ VINTED (2022)", 1000, 56, V.YEL)],
    cta=(21.7, "comment", "VINTED"))
RP.STYLE["kasa"] = dict(acc="red", layout="full", zoom=0.05, trans="red", cap="chunk", shake=10, out="S3_2800zl_zablokowane.mp4")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        kyc() if n == "kyc" else RP.make(n)
