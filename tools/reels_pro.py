#!/usr/bin/env python3
"""Profesjonalniejszy montaż rolek z głosem właściciela: każda rolka w innym stylu.
Bazuje na danych z reels_glos.JOBS (głos, segmenty tła, czasy), dodaje: powolny najazd kamery, przejścia (błysk / czerwony błysk),
pasek postępu, ducking muzyki pod głosem, różne układy (pełny ekran / karta), różne napisy (3 słowa / pigułka), chipy z listą, licznik kroków.
Usage: reels_pro.py okazje dac7 ban resell wysylka podatki ban2"""
import math, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import anim
import reels_2811v as V
import reels_glos as G
from reels_2811v import P, sticker, spotlight, src_box, BG, build_bg, font, BLK, WHITE, CX, shade
from reels_2711 import check

D = G.D
V.D = D
OUTD = f"{D}/pro"
os.makedirs(OUTD, exist_ok=True)
W, H = 1080, 1920

ACC = {"yellow": (255, 214, 0), "red": (235, 50, 60), "green": (60, 210, 120), "blue": (70, 160, 255),
       "purple": (170, 110, 255), "teal": (0, 200, 190), "white": (245, 245, 245)}


# ---------------- warstwy ----------------
def push_zoom(img, k, amp):
    """Powolny najazd: k 0..1 w obrębie segmentu."""
    z = 1 + amp * k
    w, h = int(W / z), int(H / z)
    x0, y0 = (W - w) // 2, (H - h) // 2
    return img.crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.BILINEAR)


def card_layout(img, accent, bgcache={}):
    """Nagranie jako karta z zaokrągleniami na rozmytym, ciemnym tle."""
    src = img.crop((96, 150, 984, 1550))            # 888x1400 ze środka nagrania
    cw, ch = 760, int(1400 * 760 / 888)             # 760x1198
    card = src.resize((cw, ch), Image.BILINEAR)
    bg = img.resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    bg = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.55)
    x0, y0 = CX - cw // 2, 300
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle([x0 + 10, y0 + 18, x0 + cw + 10, y0 + ch + 18], radius=46, fill=170)
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    bg.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh)
    m = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], radius=40, fill=255)
    bg.paste(card, (x0, y0), m)
    ImageDraw.Draw(bg).rounded_rectangle([x0 - 3, y0 - 3, x0 + cw + 2, y0 + ch + 2], radius=42, outline=accent, width=5)
    return bg


def vignette():
    m = Image.new("L", (W // 4, H // 4), 0)
    d = ImageDraw.Draw(m)
    for i in range(40):
        a = int(150 * (1 - i / 40) ** 2)
        d.rectangle([i, i * 1.8, W // 4 - i, H // 4 - i * 1.8], outline=a)
    return m.resize((W, H)).filter(ImageFilter.GaussianBlur(30))


VIG = None


def hook_box(d, t, a, b, accent, y=360, shake=0.0):
    ox = int(math.sin(t * 70) * shake * max(0, 1 - t / 0.5))
    p = P(t, 0, 0.15)
    img = d._image
    wa = font(64).getlength(a)
    shade(img, (CX - wa / 2 - 30 + ox, y - 50, CX + wa / 2 + 30 + ox, y + 46), 0.6)
    d = ImageDraw.Draw(img)
    d.text((CX + ox, y), a, font=font(int(64 * (0.85 + 0.15 * p))), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=BLK)
    f = font(70); w = f.getlength(b)
    k = P(t, 0.1, 0.15)
    if k > 0:
        d.rounded_rectangle([CX - w / 2 - 24 + ox, y + 50, CX - w / 2 - 24 + (w + 48) * k + ox, y + 150], radius=16, fill=accent)
        if k > 0.8:
            tc = BLK if sum(accent) > 450 else WHITE
            d.text((CX + ox, y + 100), b, font=f, fill=tc, anchor="mm")


def cap_chunk(img, ws, t, accent, y=1380):
    idx = [k for k, (w, a, b) in enumerate(ws) if a - 0.03 <= t]
    if not idx:
        return
    i = idx[-1]
    if t > ws[i][2] + 0.6:
        return
    s = (i // 3) * 3
    chunk = [w.strip(".,!?").upper() for w, a, b in ws[s:i + 1]]
    pop = 1 + 0.12 * max(0, 1 - (t - ws[i][1]) / 0.12)
    size = 62
    while True:
        f = font(size)
        gap = int(size * 0.38) + 14          # widoczna spacja mimo obrysu 7 px z obu stron
        fonts = [font(int(size * pop)) if s + j == i else f for j in range(len(chunk))]
        widths = [ff.getlength(c) for ff, c in zip(fonts, chunk)]
        tot = sum(widths) + gap * (len(chunk) - 1)
        if tot <= 760 or size <= 36:
            break
        size -= 2
    x = CX - tot / 2
    shade(img, (x - 28, y - 54, x + tot + 28, y + 54), 0.62)
    d = ImageDraw.Draw(img)
    for j, c in enumerate(chunk):
        act = s + j == i
        d.text((x, y), c, font=fonts[j], fill=accent if act else WHITE, anchor="lm", stroke_width=7, stroke_fill=BLK)
        x += widths[j] + gap


def cap_pill(img, ws, t, accent, y=1380):
    """Cała fraza (do 4 słów) na czarnej pigułce, aktywne słowo w kolorze akcentu."""
    idx = [k for k, (w, a, b) in enumerate(ws) if a - 0.03 <= t]
    if not idx:
        return
    i = idx[-1]
    if t > ws[i][2] + 0.6:
        return
    s = (i // 4) * 4
    chunk = [w.strip(".,!?") for w, a, b in ws[s:i + 1]]
    size, sp = 54, 18
    while True:
        f = font(size)
        tot = sum(f.getlength(c) for c in chunk) + sp * (len(chunk) - 1)
        if tot <= 760 or size <= 34:
            break
        size -= 2
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([CX - tot / 2 - 30, y - 46, CX + tot / 2 + 30, y + 46], radius=46, fill=(14, 14, 16))
    x = CX - tot / 2
    for j, c in enumerate(chunk):
        d.text((x, y), c, font=f, fill=accent if s + j == i else WHITE, anchor="lm")
        x += f.getlength(c) + sp


def chip(img, t, t0, text, y, accent, idx=None, ticked=False):
    p = P(t, t0, 0.22)
    if p <= 0:
        return
    d = ImageDraw.Draw(img)
    f = font(44)
    w = f.getlength(text) + (150 if idx is not None or ticked else 60)
    x0 = 60 - int((1 - p) * (w + 80))
    d.rounded_rectangle([x0, y, x0 + w, y + 96], radius=22, fill=(12, 12, 14), outline=accent, width=4)
    tx = x0 + 30
    if idx is not None or ticked:
        d.ellipse([x0 + 22, y + 18, x0 + 82, y + 78], fill=accent)
        if ticked:
            check(d, x0 + 52, y + 50, 1.3, BLK)
        else:
            d.text((x0 + 52, y + 49), str(idx), font=font(40), fill=BLK, anchor="mm")
        tx = x0 + 104
    d.text((tx, y + 49), text, font=f, fill=WHITE, anchor="lm")


def step_pill(img, n, tot, accent):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([60, 556, 290, 626], radius=35, fill=accent)
    d.text((175, 591), f"KROK {n}/{tot}", font=font(38), fill=BLK if sum(accent) > 450 else WHITE, anchor="mm")


def progress(img, t, dur, accent):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([60, 262, 960, 272], radius=5, fill=(60, 60, 66))
    d.rounded_rectangle([60, 262, 60 + int(900 * min(1, t / dur)), 272], radius=5, fill=accent)


def big_counter(img, t, t0, text, sub, accent, y=900):
    p = P(t, t0, 0.25)
    if p <= 0:
        return
    d = ImageDraw.Draw(img)
    shade(img, (CX - 330, y - 150, CX + 330, y + 130), 0.65)
    d = ImageDraw.Draw(img)
    d.text((CX, y - 30), text, font=font(int(170 * (0.7 + 0.3 * p))), fill=accent, anchor="mm", stroke_width=6, stroke_fill=BLK)
    d.text((CX, y + 85), sub, font=font(44), fill=WHITE, anchor="mm")


# ---------------- miks z duckingiem ----------------
def finish(name, dur, draw, voice, out, sfx, music="bounce_vinted.mp3", mvol=-15):
    tmp = f"{D}/_tmp_pro_{name}.mp4"
    anim.render(dur, draw, voice, tmp, tail=0.5)
    ins = ["-i", tmp, "-stream_loop", "-1", "-i", f"{V.ROOT}/rolki/muzyka/{music}"]
    fl = [f"[1:a]volume={mvol}dB,atrim=0:{dur + 0.5:.2f},afade=t=in:d=0.4,afade=t=out:st={dur - 0.7:.2f}:d=1[m]",
          "[0:a]asplit=2[v][sc]", "[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=300[md]"]
    mix = ["[v]", "[md]"]
    for k, (f, at, vol) in enumerate(sfx):
        ins += ["-i", f"{V.SFX}/{f}.wav"]
        fl.append(f"[{k + 2}:a]volume={vol}dB,adelay={int(max(0, at) * 1000)}|{int(max(0, at) * 1000)}[s{k}]")
        mix.append(f"[s{k}]")
    fl.append("".join(mix) + f"amix=inputs={len(mix)}:duration=first:normalize=0,alimiter=limit=0.95[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl), "-map", "0:v", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUTD}/{out}"], check=True)
    os.remove(tmp)


# ---------------- style ----------------
STYLE = {
    # okazje: pełny ekran, najazd, błyski, wyróżnienia cen, napisy 3 słowa (żółte)
    "okazje": dict(acc="yellow", layout="full", zoom=0.035, trans="flash", cap="chunk", out="P2_okazje.mp4"),
    # dac7: karta, chipy z faktami po lewej, pigułka napisów (niebieski), bez rotowanych naklejek
    "dac7": dict(acc="blue", layout="card", zoom=0.0, trans="flash", cap="pill", chips=True, out="P5_dac7.mp4"),
    # ban: alarm, czerwone błyski i drżenie haczyka, naklejki na czerwono
    "ban": dict(acc="red", layout="full", zoom=0.05, trans="red", cap="chunk", shake=10, out="P1_ban.mp4"),
    # resell: karta + lista z ptaszkami (zielony)
    "resell": dict(acc="green", layout="card", zoom=0.0, trans="flash", cap="chunk", checklist=True, out="P7_resell.mp4"),
    # wysylka: pełny ekran, licznik kroków, pigułka (turkus)
    "wysylka": dict(acc="teal", layout="full", zoom=0.04, trans="flash", cap="pill", steps=True, out="P8_wysylka.mp4"),
    # podatki: pełny ekran, duży licznik "6 MIES." (niebieski/żółty), napisy 3 słowa
    "podatki": dict(acc="yellow", layout="full", zoom=0.03, trans="flash", cap="chunk", counter=True, out="P4_podatki.mp4"),
    # ban2: karta, licznik kroków 1/3..3/3 (fiolet), pigułka
    "ban2": dict(acc="purple", layout="card", zoom=0.0, trans="flash", cap="pill", steps=True, out="P6_ban_co_zrobic.mp4"),
}


def make(job):
    J = G.JOBS[job]
    S = STYLE[job]
    acc = ACC[S["acc"]]
    voice = f"{D}/{J['voice']}.mp3"
    ws = G.load_words(J["voice"], J.get("fix", {}))
    nocap = J.get("nocap", [])
    ws_cap = [w for w in ws if not any(a <= w[1] < b for a, b in nocap)]
    dur = ws[-1][2] + 0.6
    bgp = f"{D}/_bg_pro_{job}.mp4"
    build_bg(J["segs"], bgp)
    bg = BG(bgp)
    bounds, acc_t = [], 0.0
    for f, s, e, sp, fr in J["segs"]:
        acc_t += (e - s) / sp + fr
        bounds.append(acc_t)
    starts = [0.0] + bounds[:-1]
    hooks = J["hooks"]
    stickers = J.get("stickers", [])
    spots = J.get("spots", []) if S["layout"] == "full" else []
    cta_t, cta_kind, cta_word = J.get("cta") or (99, None, None)
    if J.get("end_cta"):   # słowo-klucz do komentarza po ostatnim słowie lektora
        cta_t, cta_kind, cta_word = ws[-1][2] + 0.1, "comment", J["end_cta"]
        hooks = list(hooks) + [(cta_t, "NAPISZ", f"„{cta_word}”")]
        dur += 2.4
    if J.get("end_bio"):   # po ostatnim słowie: karta „LINK W BIO”
        cta_t, cta_kind, cta_word = ws[-1][2] + 0.1, "bio", None
        hooks = list(hooks) + [(cta_t, *J["end_bio"])]
        dur += 2.2
    vig = vignette()

    def draw(t, r):
        img = bg.next()
        for b in J.get("blur", []):
            V.blur_box(img, b)
        # najazd w obrębie segmentu
        if S["zoom"]:
            k = max(i for i, s0 in enumerate(starts) if t >= s0)
            seg_len = bounds[k] - starts[k]
            if not any(a <= t < b for a, b, _, _ in spots):
                img = push_zoom(img, (t - starts[k]) / max(0.1, seg_len), S["zoom"])
        if S["layout"] == "card":
            img = card_layout(img, acc)
        else:
            img.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), vig)
        for t0, t1, box, lab in spots:
            if t0 <= t < t1:
                bx = src_box(*box)
                spotlight(img, bx, P(t, t0, 0.2))
                if lab:
                    sticker(img, t, t0 + 0.1, lab, 330, bx[3] - 120 if bx[3] > 800 else bx[3] + 130, 120, acc)
        # treść: naklejki / chipy / lista / licznik
        if S.get("chips") or S.get("checklist"):
            vis = [s for s in stickers if s[0] <= t]
            for n, (t0, t1, lab, y, size, col) in enumerate(vis[-4:]):
                chip(img, t, t0, re.sub(r"^\d\.\s*", "", lab), 650 + n * 112 if S["layout"] == "card" else 700 + n * 112, acc,
                     ticked=bool(S.get("checklist")) and t >= t1)
        elif S.get("counter"):
            for t0, t1, lab, y, size, col in stickers:
                if t0 <= t < t1:
                    if "PÓŁ ROKU" in lab:
                        big_counter(img, t, t0, "6 MIES.", "= 0 zł podatku", acc)
                    else:
                        sticker(img, t, t0, lab, CX, y, size, acc if col == V.YEL else col, BLK, -3)
        else:
            for t0, t1, lab, y, size, col in stickers:
                if t0 <= t < t1:
                    c = acc if col == V.YEL else col
                    tc = WHITE if S["acc"] == "red" and c == acc else BLK
                    sticker(img, t, t0, lab, CX, y, size, c, tc, -3)
        if S.get("steps"):
            st = [s for s in stickers if s[2][:1].isdigit() and s[0] <= t]
            tot = sum(1 for s in stickers if s[2][:1].isdigit())
            if st and t < cta_t:
                step_pill(img, int(st[-1][2][0]), tot, acc)
        # przejścia
        for b in bounds[:-1]:
            if b - 0.03 <= t < b + 0.18:
                a = 0.75 * (1 - (t - b) / 0.18)
                col = (255, 40, 50) if S["trans"] == "red" else (255, 255, 255)
                img = Image.blend(img, Image.new("RGB", (W, H), col), max(0, min(0.75, a)))
        if t >= cta_t:
            img = Image.blend(img, Image.new("RGB", img.size, (0, 0, 0)), 0.35)
            (G.comment_card(img, t, cta_t, cta_word) if cta_kind == "comment" else G.bio_card(img, t, cta_t))
        d = ImageDraw.Draw(img)
        cur = [h for h in hooks if t >= h[0]]
        if cur:
            t0, a, b = cur[-1]
            hook_box(d, t - t0, a, b, acc, y=420 if t >= cta_t else 380, shake=S.get("shake", 0))
        if not any(a <= t < b for a, b in nocap):
            (cap_pill if S["cap"] == "pill" else cap_chunk)(img, ws_cap, t, acc)
        progress(img, t, dur, acc)
        if J.get("disc"):
            shade(img, (CX - 300, 1462, CX + 300, 1508), 0.6)
            ImageDraw.Draw(img).text((CX, 1485), J["disc"], font=font(24, True), fill=(210, 210, 210), anchor="mm")
        return img

    sfx = [("whoosh", 0.0, -8)] + [("whoosh", b - 0.12, -10) for b in bounds[:-1]] + [("pop", s[0], -10) for s in stickers] \
        + [("ding", s[0] + 0.1, -9) for s in spots] + ([("pop", cta_t, -6)] if cta_kind else [])
    finish(job, dur, draw, voice, S["out"], sfx)
    bg.p.kill()
    os.remove(bgp)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        make(n)
