#!/usr/bin/env python3
"""Lepsze jutro: seria "Tłumacz overthinkera" (format czatu, od 1.12).
Dlaczego: jedyny film konta, który wyszedł poza ~700 wyświetleń, to „ok.” (1 446, 11 udostępnień) — temat
niejasnej wiadomości. Format czatu: duże, czytelne dymki od 1. klatki, napięcie (pisze…/kasuje), szybkie
tempo bez statycznych sekund, zwrot akcji, ściąga na koniec (zapis) i zapowiedź kolejnej części (obserwacja).
Użycie: chat_reel.py check|render|still ep1 [ep2 ...]"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(__file__))
from anim import W, H, ease, font
import lj_emo as L
from lj_emo import PT, BOX, vis, clamp, lerpc, rrl, paste, build_sfx, mux, _dd
from vs_reels import render_silent

OUT = "/home/user/Filmiki/rolki/lepszejutro"
EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
_em_cache = {}

BG = (13, 14, 19)
CARD = (27, 29, 38)
IN_B = (44, 47, 60)
OUT_B = (52, 108, 246)
YEL = (255, 214, 70)
GRAY = (150, 156, 176)


def emoji(ch, size):
    k = (ch, size)
    if k not in _em_cache:
        f = ImageFont.truetype(EMOJI_FONT, 109)
        im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((80, 80), ch, font=f, embedded_color=True, anchor="mm")
        im = im.crop(im.getbbox())
        s = size / max(im.size)
        _em_cache[k] = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    return _em_cache[k]


def text_left(img, x, y, s, size, fill, heavy=True, track=True):
    f = font(size, not heavy)
    ImageDraw.Draw(img).text((x, y), s, font=f, fill=fill, anchor="lm")
    if track:
        w = _dd.textlength(s, font=f)
        BOX.append((x, y - size * 0.6, x + w, y + size * 0.6, s))


# ---------------------------------------------------------------- odcinki
EPS = {
    "ep1": dict(
        part=1, contact="Kasia", avatar=(236, 112, 150),
        hook="„Musimy pogadać.”\n…i cisza.",
        history=[("out", "Wracam o 18, kupić coś?", None)],
        msg=("in", "Musimy pogadać.", None),
        seen="ostatnio 23:41",
        notes=["zerwie ze mną", "co ja zrobiłem??", "to przez wczoraj", "już mnie nie lubi", "pakuję rzeczy"],
        draft="przepraszam, jeśli coś zrobiłem…",
        reply=("in", "Jedziesz z nami w sobotę w góry?", "🏔️"),
        punch=("„Musimy pogadać.”", "= wyjazd w góry"),
        tip="Zamiast zgadywać, zapytaj: „O czym?”",
        next_txt="Cz. 2 dziś o 15:00",
    ),
    "ep2": dict(
        part=2, contact="Szef", avatar=(90, 160, 255),
        hook="Szef odpisał tylko:",
        history=[("out", "Raport gotowy. Załączam wszystko, co ustaliliśmy wczoraj.", None)],
        msg=("in", "", "👍"),
        seen="ostatnio 16:58",
        notes=["jest zły", "nie przeczytał", "zwolni mnie", "trzeba było krócej", "szukam pracy"],
        draft="Jeśli coś jest nie tak, poprawię…",
        reply=("in", "Super robota, dzięki. Jutro możesz wyjść o 14", "🙌"),
        punch=("👍", "= 👍"),
        tip="Krótka odpowiedź to nie zła odpowiedź.",
        next_txt="Cz. 3 dziś o 20:15",
    ),
    "ep3": dict(
        part=3, contact="Michał", avatar=(120, 210, 140),
        hook="Wyświetlił 2 godziny temu.\nI nic.",
        history=[("out", "Idziemy jutro na kawę?", "☕")],
        msg=None,
        seen="Wyświetlono 23:12",
        notes=["ignoruje mnie", "coś mu zrobiłem?", "ma mnie dość", "nie pisz więcej", "jestem nudny"],
        draft="Nie musisz, jeśli nie chcesz…",
        reply=("in", "Sorry, zasnąłem z telefonem w ręce. Jasne, 10:00?", "😴"),
        reply_time="07:58",
        punch=("„Wyświetlono”", "= zasnął"),
        tip="Nie odpisał? Daj mu czas do rana.",
        next_txt="Cz. 4 jutro",
    ),
}

# oś czasu (s)
T_NOTES = [1.8, 2.4, 3.0, 3.6, 4.2]
T_NOTES_OFF = 5.4
T_TYPE0, T_TYPE1, T_DEL1 = 5.8, 7.4, 8.2
T_DOTS = 8.4
T_REPLY = 9.8
T_PUNCH = 10.8
T_END = 13.0
DUR = 15.5


def bubble_layout(side, txt, em, size=46, maxw=600):
    f = font(size, True)
    lines = L.wrap(txt, size, maxw, heavy=False) if txt else []
    lw = max([_dd.textlength(l, font=f) for l in lines] + [0])
    ew = 0
    if em:
        ew = size * 1.15 if txt else 120
    last_w = (_dd.textlength(lines[-1], font=f) if lines else 0) + (12 + ew if em and txt else ew)
    w = max(lw, last_w) + 56
    h = max(1, len(lines)) * size * 1.25 + 34 if txt else 150
    return lines, w, h, ew


def draw_bubble(img, side, txt, em, y_bottom, a=1.0, size=46):
    lines, w, h, ew = bubble_layout(side, txt, em, size)
    x0 = 880 - w if side == "out" else 80
    col = OUT_B if side == "out" else IN_B
    if not txt:
        col = None
    y0 = y_bottom - h
    sc = 0.85 + 0.15 * a
    if col:
        b = rrl(int(w), int(h), 34, col)
        if a < 1:
            b = b.copy()
            b.putalpha(b.getchannel("A").point(lambda v: int(v * a)))
        paste(img, b, x0, y0 + 20 * (1 - a))
    d = ImageDraw.Draw(img)
    f = font(size, True)
    yy = y0 + 17 + size * 0.62 + 20 * (1 - a)
    for i, l in enumerate(lines):
        d.text((x0 + 28, yy + i * size * 1.25), l, font=f, fill=(255, 255, 255), anchor="lm")
        BOX.append((x0 + 28, yy + i * size * 1.25 - size * 0.6, x0 + 28 + _dd.textlength(l, font=f), yy + i * size * 1.25 + size * 0.6, l))
    if em:
        e = emoji(em, int(size * 1.05) if txt else 120)
        if txt:
            ex = x0 + 28 + (_dd.textlength(lines[-1], font=f) + 12)
            ey = yy + (len(lines) - 1) * size * 1.25 - e.height / 2
        else:
            ex, ey = x0 + 10, y0 + 10 + 20 * (1 - a)
        paste(img, e, ex, ey)
    return y0


def make(ep):
    E = EPS[ep]
    rnd = np.random.RandomState(E["part"])
    rots = [rnd.uniform(-5, 5) for _ in E["notes"]]
    xs = [330, 560, 360, 590, 420]

    def draw(t):
        BOX.clear()
        loop = t >= DUR - 0.5            # ostatnie 0,5 s = 1. klatka (pętla)
        tt = 0.0 if loop else t
        img = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(img)
        # --- nagłówek czatu
        paste(img, rrl(840, 104, 26, CARD), 60, 430)
        d.ellipse([88, 448, 156, 516], fill=E["avatar"])
        d.text((122, 482), E["contact"][0], font=font(38), fill=(255, 255, 255), anchor="mm")
        text_left(img, 176, 466, E["contact"], 40, (255, 255, 255))
        if T_DOTS <= tt < T_REPLY:
            status, sc = "pisze…", (110, 220, 140)
        elif tt >= T_REPLY:
            status, sc = "online", (110, 220, 140)
        else:
            status, sc = E["seen"], GRAY
        text_left(img, 176, 506, status, 28, sc, heavy=False)
        # --- wiadomości (od dołu)
        msgs = list(E["history"])
        if E["msg"]:
            msgs.append(E["msg"])
        if tt >= T_REPLY:
            msgs.append(E["reply"])
        y = 1262
        if not E["msg"]:
            # "Wyświetlono" pod ostatnią wysłaną
            if tt < T_REPLY:
                text_left(img, 640, y - 8, E["seen"], 26, GRAY, heavy=False)
            y -= 40
        if T_DOTS <= tt < T_REPLY:
            paste(img, rrl(170, 86, 34, IN_B), 80, y - 86)
            for k in range(3):
                bob = 8 * math.sin(tt * 9 - k * 0.9)
                d.ellipse([112 + k * 38 - 10, y - 43 - 10 + bob, 112 + k * 38 + 10, y - 43 + 10 + bob], fill=(200, 204, 220))
            y -= 110
        for i, (side, txt, em) in enumerate(reversed(msgs)):
            a = 1.0
            if i == 0 and tt >= T_REPLY:
                a = ease((tt - T_REPLY) / 0.25)
                if E.get("reply_time"):
                    PT(img, 480, 600, f"NASTĘPNEGO DNIA · {E['reply_time']}", 30, fill=GRAY, heavy=False)
            y0 = draw_bubble(img, side, txt, em, y, a)
            y = y0 - 24
            if y < 600:
                break
        # --- pole wpisywania
        paste(img, rrl(840, 96, 48, CARD), 60, 1310)
        if T_TYPE0 <= tt < T_DEL1:
            n = int(len(E["draft"]) * clamp((tt - T_TYPE0) / (T_TYPE1 - T_TYPE0)))
            if tt >= T_TYPE1:
                n = int(len(E["draft"]) * (1 - clamp((tt - T_TYPE1) / (T_DEL1 - T_TYPE1))))
            s = E["draft"][:n]
            f = font(36, True)
            while _dd.textlength(s, font=f) > 740 and len(s) > 1:
                s = s[1:]
            text_left(img, 100, 1358, s + ("|" if int(tt * 4) % 2 == 0 else ""), 36, (255, 255, 255), heavy=False)
        else:
            text_left(img, 100, 1358, "Wiadomość…", 36, (110, 116, 136), heavy=False)
        # --- mózg overthinkera: karteczki
        if T_NOTES[0] <= tt < T_NOTES_OFF + 0.5:
            dim = clamp((tt - T_NOTES[0]) / 0.3) * clamp((T_NOTES_OFF + 0.4 - tt) / 0.4)
            img = Image.blend(img, Image.new("RGB", (W, H), (0, 0, 0)), 0.55 * dim)
            PT(img, 480, 590, "MÓZG OVERTHINKERA:", 40, fill=(255, 96, 96), a=dim)
            for k, (txt, t0) in enumerate(zip(E["notes"], T_NOTES)):
                if tt < t0:
                    continue
                p = ease((tt - t0) / 0.22)
                off = 0 if tt < T_NOTES_OFF else ease((tt - T_NOTES_OFF) / 0.4) * 900 * (1 if k % 2 else -1)
                f = font(48)
                w = _dd.textlength(txt, font=f) + 60
                layer = Image.new("RGBA", (int(w) + 20, 110), (0, 0, 0, 0))
                ld = ImageDraw.Draw(layer)
                ld.rounded_rectangle([10, 10, w + 10, 100], radius=14, fill=(255, 226, 110))
                ld.text((w / 2 + 10, 55), txt, font=f, fill=(30, 26, 20), anchor="mm")
                sc = 0.6 + 0.4 * p
                layer = layer.resize((int(layer.width * sc), int(layer.height * sc)), Image.LANCZOS).rotate(rots[k], expand=True, resample=Image.BICUBIC)
                cx = xs[k] + off
                cy = 700 + k * 120
                paste(img, layer, cx - layer.width / 2, cy - layer.height / 2)
                if off == 0:
                    BOX.append((cx - w * sc / 2, cy - 40, cx + w * sc / 2, cy + 40, txt))
        # --- hak / etykieta serii
        if tt < 2.9:
            a = vis(tt, 0.0, 2.9, 0.01, 0.25) if not loop else 1.0
            PT(img, 480, 330, f"TŁUMACZ OVERTHINKERA · CZ. {E['part']}", 36, fill=YEL)
            if tt < T_NOTES[0] or loop:
                PT(img, 480, 640, E["hook"], 66, a=a, lh=1.2, maxw=800, stroke=4, sfill=(0, 0, 0))
        else:
            PT(img, 480, 330, f"TŁUMACZ OVERTHINKERA · CZ. {E['part']}", 36, fill=YEL)
        # --- puenta
        if tt >= T_PUNCH:
            k = ease((tt - T_PUNCH) / 0.3)
            img = Image.blend(img, Image.new("RGB", (W, H), (8, 8, 12)), 0.95 * k)
            if tt < T_END:
                l1, l2 = E["punch"]
                if l1 == "👍":
                    e = emoji("👍", 160)
                    paste(img, e, 300 - e.width / 2, 700 - e.height / 2)
                    paste(img, e, 660 - e.width / 2, 700 - e.height / 2)
                    PT(img, 480, 630, "=", 110, fill=YEL, a=k)
                    PT(img, 480, 830, "(naprawdę tylko tyle)", 46, fill=YEL, a=k)
                else:
                    PT(img, 480, 640, l1, 72, a=k, rise=20)
                    PT(img, 480, 780, l2, 72, fill=YEL, a=k, rise=20)
                PT(img, 480, 1060, "Trik:", 40, fill=GRAY, a=vis(tt, T_PUNCH + 0.6, 99, 0.3, 0))
                PT(img, 480, 1120, E["tip"], 48, a=vis(tt, T_PUNCH + 0.6, 99, 0.3, 0), maxw=800)
            else:
                PT(img, 480, 560, E["next_txt"], 68, maxw=820, fill=YEL, a=vis(tt, T_END, 99, 0.25, 0), rise=20)
                PT(img, 480, 720, "Obserwuj, żeby nie przegapić", 52, a=vis(tt, T_END + 0.3, 99, 0.25, 0), rise=20)
                PT(img, 480, 960, "Zapisz trik na noc:", 40, fill=GRAY, a=vis(tt, T_END + 0.6, 99, 0.25, 0))
                PT(img, 480, 1020, E["tip"], 46, a=vis(tt, T_END + 0.6, 99, 0.25, 0), maxw=800)
        return img

    sfx = [(t0, "pop", 0.8, 600 + 60 * i) for i, t0 in enumerate(T_NOTES)]
    sfx += [(T_NOTES_OFF, "whoosh", 0.5)]
    n = len(EPS[ep]["draft"])
    for i in range(0, n, 2):
        sfx.append((T_TYPE0 + (T_TYPE1 - T_TYPE0) * i / n, "tick", 0.35, 2200))
    for i in range(0, n, 3):
        sfx.append((T_TYPE1 + (T_DEL1 - T_TYPE1) * i / n, "tick", 0.3, 1500))
    sfx += [(T_REPLY, "ding", 0.7, 1175), (T_PUNCH, "thud", 0.6), (T_END, "pop", 0.6, 520)]
    return DUR, draw, sfx


def render(ep):
    dur, draw, sfx = make(ep)
    silent = f"{OUT}/chat_{ep}_silent.mp4"
    wav = f"{OUT}/chat_{ep}_sfx.wav"
    render_silent(dur, draw, silent)
    build_sfx(sfx, dur, wav)
    tmp = f"{OUT}/chat_{ep}_tmp.mp4"
    mux(silent, "lofi_vs_2.mp3", -8.0, wav, tmp, dur)
    import subprocess
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/LJ_chat_{ep}.mp4"], check=True)
    for p in (silent, wav, tmp):
        os.remove(p)
    print("ok", ep)


def check(ep, step=0.25):
    dur, draw, _ = make(ep)
    bad = []
    t = 0.0
    while t < dur:
        draw(t)
        for b in BOX:
            if b[0] < L.XMIN or b[2] > L.XMAX or b[1] < L.YMIN or b[3] > L.YMAX:
                bad.append((round(t, 2), [int(x) for x in b[:4]], str(b[4])[:24]))
        t += step
    print(f"{ep}: napisy poza strefą: {len(bad)} {bad[:4]}")
    return not bad


if __name__ == "__main__":
    cmd, names = sys.argv[1], sys.argv[2:]
    if cmd == "check":
        sys.exit(0 if all([check(n) for n in names]) else 1)
    if cmd == "render":
        for n in names:
            render(n)
    if cmd == "still":
        ep, path, ts = names[0], names[1], [float(x) for x in names[2:]]
        _, draw, _ = make(ep)
        ims = [draw(t).resize((270, 480)) for t in ts]
        sheet = Image.new("RGB", (270 * len(ims), 480))
        for i, im in enumerate(ims):
            sheet.paste(im, (270 * i, 0))
        sheet.save(path)
