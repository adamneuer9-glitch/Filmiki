#!/usr/bin/env python3
"""Render a vertical 1080x1920 TikTok reel from a voiceover + JSON script.

Usage: render_reel.py script.json voice.mp3 out.mp4
script.json: {"title": "...", "badge": "...", "segments": [{"text": "...", "kind": "hook|line|quote|cta", "shake": false}]}
Segment timings are taken from pauses in the voiceover (ffmpeg silencedetect),
snapped to a character-length estimate so caption changes follow the speech.
"""
import json, re, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FONT_XB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FONT_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
TEAL = (0, 119, 130)
YELLOW = (255, 214, 0)


def duration(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "default=nw=1:nk=1", path])
    return float(out)


def silences(path):
    p = subprocess.run(["ffmpeg", "-i", path, "-af", "silencedetect=noise=-35dB:d=0.25", "-f", "null", "-"],
                       capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", p.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", p.stderr)]
    return [((s + e) / 2, e - s) for s, e in zip(starts, ends)]


def timings(segs, total, sil):
    lens = [max(len(s["text"]), 8) for s in segs]
    tot = sum(lens)
    bounds, acc = [], 0
    # speech region: skip leading/trailing silence
    lead = sil[0][0] * 0 if not sil else 0
    for L in lens[:-1]:
        acc += L
        bounds.append(total * acc / tot)
    snapped, used = [], set()
    for b in bounds:
        cands = [(abs(m - b), i, m) for i, (m, d) in enumerate(sil) if i not in used and abs(m - b) < 2.5]
        if cands:
            _, i, m = min(cands)
            used.add(i)
            snapped.append(m)
        else:
            snapped.append(b)
    snapped = sorted(snapped)
    edges = [0.0] + snapped + [total]
    return [(edges[i], edges[i + 1]) for i in range(len(segs))]


def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(text, size, color, maxw, stroke=0, font_path=FONT_XB, spacing=1.15):
    font = ImageFont.truetype(font_path, size)
    tmp = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    lines = wrap(tmp, text, font, maxw)
    lh = int(size * spacing)
    img = Image.new("RGBA", (maxw + 2 * stroke + 20, lh * len(lines) + 2 * stroke + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        x = (img.width - d.textlength(ln, font=font)) / 2
        d.text((x, 10 + stroke + i * lh), ln, font=font, fill=color, stroke_width=stroke, stroke_fill=(0, 0, 0))
    return img


def bubble(text):
    inner = text_block(text, 76, (20, 20, 20), 800, font_path=FONT_B)
    pad = 40
    img = Image.new("RGBA", (inner.width + 2 * pad, inner.height + 2 * pad + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, img.width - 1, img.height - 31], radius=48, fill=(255, 255, 255))
    d.polygon([(70, img.height - 32), (130, img.height - 32), (60, img.height - 1)], fill=(255, 255, 255))
    img.alpha_composite(inner, (pad, pad))
    sh = Image.new("RGBA", (img.width + 60, img.height + 60), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 120), (30, 40), img.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    sh.alpha_composite(img, (30, 30))
    return sh


def background(title, badge):
    bg = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(bg)
    for y in range(H):
        t = y / H
        c = tuple(int(a * (1 - t) + b * t) for a, b in zip((8, 32, 44), (0, 95, 104)))
        d.line([(0, y), (W, y)], fill=c)
    # subtle grid "office monitor" texture
    for x in range(0, W, 60):
        d.line([(x, 0), (x, H)], fill=(255, 255, 255, 8))
    bg = bg.convert("RGBA")
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(over)
    f = ImageFont.truetype(FONT_XB, 38)
    tw = od.textlength(badge, font=f)
    od.rounded_rectangle([(W - tw) / 2 - 30, 150, (W + tw) / 2 + 30, 214], radius=32, fill=(255, 255, 255, 235))
    od.text(((W - tw) / 2, 160), badge, font=f, fill=TEAL)
    tb = text_block(title, 56, (255, 255, 255), 900, stroke=4)
    over.alpha_composite(tb, ((W - tb.width) // 2, 240))
    f2 = ImageFont.truetype(FONT_B, 40)
    h = "@vintedtips8"
    od.text(((W - od.textlength(h, font=f2)) / 2, H - 470), h, font=f2, fill=(255, 255, 255, 200))
    bg.alpha_composite(over)
    return bg


EMOJI = re.compile("[\U0001F000-\U0001FFFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F]")


def seg_image(seg):
    seg = dict(seg, text=EMOJI.sub("", seg["text"]).strip())
    k = seg.get("kind", "line")
    if k == "quote":
        return bubble(seg["text"])
    if k == "hook":
        return text_block(seg["text"], 92, YELLOW, 960, stroke=7)
    if k == "cta":
        return text_block(seg["text"], 80, YELLOW, 940, stroke=6)
    return text_block(seg["text"], 84, (255, 255, 255), 940, stroke=6)


def main(script_path, voice, out):
    sc = json.load(open(script_path))
    total = duration(voice)
    segs = sc["segments"]
    wpath = voice.replace("_voice.mp3", "_words.json")
    import os
    if os.path.exists(wpath):
        words = json.load(open(wpath))
        import difflib, unicodedata
        def norm(t):
            t = unicodedata.normalize("NFKD", t.lower())
            return "".join(c for c in t if c.isalnum())
        script_tok, seg_first = [], []
        for sg in segs:
            seg_first.append(len(script_tok))
            script_tok += [norm(x) for x in sg.get("say", sg["text"]).split() if norm(x)]
        trans_tok = [norm(w[0]) for w in words]
        sm = difflib.SequenceMatcher(None, script_tok, trans_tok, autojunk=False)
        mapping = {}
        for a, b, n in sm.get_matching_blocks():
            for j in range(n):
                mapping[a + j] = b + j
        starts = [0.0]
        for i in seg_first[1:]:
            k = i
            while k not in mapping and k < len(script_tok):
                k += 1
            if k in mapping:
                ti = mapping[k] - (k - i)
                ti = max(0, min(len(words) - 1, ti))
                starts.append(max(starts[-1] + 0.3, words[ti][1] - 0.08))
            else:
                starts.append(starts[-1] + 1.0)
        tm = [(starts[i], starts[i + 1] if i + 1 < len(starts) else total) for i in range(len(segs))]
    else:
        tm = timings(segs, total, silences(voice))
    bg = background(sc["title"], sc.get("badge", "BIURO VINTED · PARODIA"))
    imgs = [seg_image(s) for s in segs]
    nframes = int(math.ceil(total * FPS)) + 6
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", voice,
                           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out],
                          stdin=subprocess.PIPE)
    for fi in range(nframes):
        t = fi / FPS
        idx = next((i for i, (a, b) in enumerate(tm) if a <= t < b), len(segs) - 1)
        a, b = tm[idx]
        frame = bg.copy()
        img = imgs[idx]
        p = min(1.0, (t - a) / 0.18)  # pop-in
        s = 0.82 + 0.18 * (1 - (1 - p) ** 3) + 0.04 * min(1, (t - a) / max(b - a, 0.1))  # pop + slow push
        im = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.LANCZOS) if s != 1 else img
        dx = dy = 0
        if segs[idx].get("shake") and t - a < 0.6:
            dx = int(14 * math.sin(t * 90))
            dy = int(8 * math.cos(t * 70))
        x = (W - im.width) // 2 + dx
        y = int(H * 0.53 - im.height / 2) + dy
        frame.alpha_composite(im, (x, y))
        d = ImageDraw.Draw(frame)
        d.rounded_rectangle([90, H - 400, W - 90, H - 386], radius=7, fill=(255, 255, 255, 70))
        d.rounded_rectangle([90, H - 400, 90 + int((W - 180) * min(1, t / total)), H - 386], radius=7, fill=YELLOW)
        ff.stdin.write(frame.convert("RGB").tobytes())
    ff.stdin.close()
    ff.wait()
    print(out, f"{total:.1f}s", [(round(a, 2), round(b, 2)) for a, b in tm])


if __name__ == "__main__":
    main(*sys.argv[1:4])
