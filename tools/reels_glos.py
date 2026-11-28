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
        w2 = fix.get(k, w)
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
    cta_t, cta_kind, cta_word = J["cta"]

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
                sticker(img, t, t0, lab, CX, y, size, col, BLK, -4 if (y // 10) % 2 else 4)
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
        return img
    sfx = [("whoosh", 0.0, -6)] + [("pop", s[0], -9) for s in stickers] + [("ding", s[0] + 0.1, -8) for s in spots] + [("pop", cta_t, -5)]
    finish(job, dur, draw, voice, J["out"], sfx)
    bg.p.kill()


JOBS = {}

if __name__ == "__main__":
    import reels_glos_jobs  # noqa: F401  (wypełnia JOBS)
    for n in sys.argv[1:]:
        make(n)
