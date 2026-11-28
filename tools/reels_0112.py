#!/usr/bin/env python3
"""01.12: @vint3dziaarzz w stylu właściciela: szybki głos Kapi (multilingual v2 + atempo), tło = rozmyte
nagrania ekranu Vinted właściciela, nagłówki biało-żółte, napisy 3 słowa z żółtym aktywnym słowem.
Sceny telefonu z reels_3011. Usage: reels_0112.py link dac7 dni"""
import os, subprocess, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import anim
from anim import W, H, ease, text, font
import reels_3011 as R

D = "/home/user/Filmiki/rolki/0112"
YEL, BLK, WHITE, GREY = (255, 214, 0), (12, 12, 12), (245, 245, 245), (190, 190, 190)
CX = 460

JOBS = {
    "link": dict(audio="v_link.mp3", bg="bg_ogloszenia.mp4", out="V1_oszustwo_link.mp4",
                 T=[0, 2.9, 5.3, 7.5, 10.2, 14.9, None, 17.4],
                 HL=[("UWAŻAJCIE", "NA TEN PRZEKRĘT"), ("PROSI O NUMER", "ALBO WHATSAPP"), ("WYSYŁA LINK", "DO ODBIORU KASY"),
                     ("FAŁSZYWA STRONA", "CHCE DANE KARTY"), ("ŻADEN LINK", "NIE JEST POTRZEBNY"), ("KASA SAMA", "WPADA DO PORTFELA"),
                     None, ("WYŚLIJCIE TO", "SPRZEDAJĄCYM")]),
    "dac7": dict(audio="v_dac7.mp3", bg="bg_portfel.mp4", out="V2_dac7_skarbowka.mp4", disc="Informacja ogólna, nie porada podatkowa.",
                 T=[0, 2.2, 6.7, 9.4, 14.9, 18.3, None],
                 HL=[("DANE DO", "SKARBÓWKI?"), ("30 SPRZEDAŻY", "ALBO 2000 €"), ("RAPORT", "TO NIE PODATEK"),
                     ("WŁASNE RZECZY", "PO PÓŁ ROKU"), ("KUPUJESZ POD", "ODSPRZEDAŻ?"), ("TRZYMAJCIE", "POTWIERDZENIA"), None]),
    "dni": dict(audio="v_2dni.mp3", bg="bg_blokada.mp4", out="V3_2_dni_na_zgloszenie.mp4",
                T=[0, 2.4, 4.0, 7.8, 10.9, 14.0, 16.3],
                HL=[("MACIE TYLKO", "2 DNI"), ("2 DNI", "OD DORĘCZENIA"), ("POTEM KASA", "IDZIE DALEJ"), ("ODBIERZ OD RAZU", "I NAGRAJ"),
                    ("NIE KLIKAJ", "„WSZYSTKO OK”"), ("SPRZEDAJESZ?", "RÓB ZDJĘCIA"), ("ZAPISZ", "TO SOBIE")]),
}


class BG:
    def __init__(self, path):
        self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-stream_loop", "-1", "-i", path, "-f", "rawvideo",
                                   "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-"], stdout=subprocess.PIPE)

    def next(self):
        return Image.frombytes("RGB", (W, H), self.p.stdout.read(W * H * 3))


def headline(d, t, t0, hl):
    a, b = hl
    p = ease((t - t0) / 0.18)
    text(d, (CX, 1130 + int((1 - p) * 25)), a, int(64 * (0.85 + 0.15 * p)), WHITE, stroke=6)
    f = font(66); w = f.getlength(b)
    k = ease((t - t0 - 0.12) / 0.18)
    if k > 0:
        y = 1225
        d.rounded_rectangle([CX - w / 2 - 22, y - 46, CX - w / 2 - 22 + (w + 44) * k, y + 46], radius=14, fill=YEL)
        if k > 0.8:
            text(d, (CX, y), b, 66, BLK)


def captions(d, ws, t):
    i = max([k for k, (w, a, b) in enumerate(ws) if a - 0.03 <= t] or [None]) if ws and t >= ws[0][1] - 0.03 else None
    if i is None or t > ws[i][2] + 0.5:
        return
    s = (i // 3) * 3
    chunk = [w.strip(".,!?").upper() for w, a, b in ws[s:s + 3]]
    size, sp = 58, 18
    while True:
        f = font(size)
        tot = sum(f.getlength(c) for c in chunk) + sp * (len(chunk) - 1)
        if tot <= 780 or size <= 36:
            break
        size -= 2
    x = CX - tot / 2
    for j, c in enumerate(chunk):
        col = YEL if s + j == i else WHITE
        d.text((x, 1360), c, font=f, fill=col, anchor="lm", stroke_width=6, stroke_fill=BLK)
        x += f.getlength(c) + sp


def make_run(job):
    J = JOBS[job]

    def run(name, audio, scenes, sym, out, disclaimer=None):
        audio = f"{D}/{J['audio']}"
        ws = anim.words(audio)
        fix = {"wintet": "Vinted", "vintet": "Vinted"}
        ws = [((fix.get(w.strip(".,!?").lower(), w)), float(a), float(b)) for w, a, b in ws]
        sc = [(J["T"][k], fn, J["HL"][k]) for k, (t0, fn, hl) in enumerate(scenes) if k < len(J["T"]) and J["T"][k] is not None]
        dur = ws[-1][2] + 0.7
        bg = BG(f"{D}/tlo/{J['bg']}")

        def draw(t, r):
            img = bg.next()
            band = img.crop((0, 1060, W, 1580))
            img.paste(Image.blend(band, Image.new("RGB", band.size, (8, 8, 10)), 0.9), (0, 1060))
            d = ImageDraw.Draw(img)
            t0, fn, hl = [s for s in sc if t >= s[0]][-1]
            fn(img, d, t, t0)
            d = ImageDraw.Draw(img)
            headline(d, t, t0, hl)
            captions(d, ws, t)
            if J.get("disc"):
                text(d, (CX, 1480), J["disc"], 24, GREY, bold=True, stroke=3, stroke_fill=BLK)
            return img
        tmp = f"{D}/_tmp_{job}.mp4"
        anim.render(dur, draw, audio, tmp)
        bg.p.kill()
        os.system(f'bash {os.path.dirname(__file__)}/mix_music.sh {tmp} {D}/../muzyka/bounce_vinted.mp3 {D}/{J["out"]} -18 >/dev/null && rm {tmp}')
    return run


if __name__ == "__main__":
    for job in sys.argv[1:]:
        R.run = make_run(job)
        {"link": lambda: R.link(), "dac7": lambda: R.dac7("c"), "dni": lambda: R.dni("c")}[job]()
