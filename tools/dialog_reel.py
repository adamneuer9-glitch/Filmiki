#!/usr/bin/env python3
"""Dialogue reel: character stills + TTS lines, sitcom cuts, voice-reactive bounce, subtitles.
Usage: dialog_reel.py spec.json out.mp4   (paths in spec relative to spec file)"""
import json, os, re, subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SR = 1080, 1920, 30, 44100
XB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
YEL = (255, 214, 0)


def load(path):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(raw, np.float32)


def split(wav, n):
    if n == 1:
        return [trim(wav)]
    fr = int(0.02 * SR)
    e = np.array([np.sqrt(np.mean(wav[i:i + fr] ** 2) + 1e-12) for i in range(0, len(wav) - fr, fr)])
    quiet = e < 10 ** (-38 / 20)
    runs, s = [], None
    for i, q in enumerate(quiet):
        if q and s is None: s = i
        if not q and s is not None:
            runs.append((s, i)); s = None
    runs = [r for r in runs if r[0] > 0 and r[1] < len(e) - 1]
    runs = sorted(sorted(runs, key=lambda r: r[1] - r[0], reverse=True)[:n - 1])
    cuts = [0] + [((a + b) // 2) * fr for a, b in runs] + [len(wav)]
    return [trim(wav[cuts[i]:cuts[i + 1]]) for i in range(n)]


def trim(w):
    idx = np.where(np.abs(w) > 0.01)[0]
    if len(idx) == 0: return w
    return w[max(0, idx[0] - int(0.05 * SR)): idx[-1] + int(0.12 * SR)]


EMO = re.compile("[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F]")


def font(sz): return ImageFont.truetype(XB, sz)


def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else:
            if cur: out.append(cur)
            cur = w
    if cur: out.append(cur)
    return out


def draw_center(img, text, y, size, color, maxw=960, stroke=6, box=None):
    d = ImageDraw.Draw(img)
    f = font(size)
    lines = wrap(d, text, f, maxw)
    lh = int(size * 1.15)
    if box:
        wmax = max(d.textlength(l, font=f) for l in lines)
        d.rounded_rectangle([(W - wmax) / 2 - 36, y - 24, (W + wmax) / 2 + 36, y + lh * len(lines) + 16], radius=34, fill=box)
    for i, l in enumerate(lines):
        d.text(((W - d.textlength(l, font=f)) / 2, y + i * lh), l, font=f, fill=color, stroke_width=stroke, stroke_fill=(0, 0, 0))
    return y + lh * len(lines)


def main(spec_path, out):
    base = os.path.dirname(os.path.abspath(spec_path))
    sp = json.load(open(spec_path))
    chars = sp["characters"]
    # split audio files into lines
    pools = {}
    for src, n in sp["audio"].items():
        pools[src] = split(load(os.path.join(base, src)), n)
    used = {k: 0 for k in pools}
    gap = np.zeros(int(0.14 * SR), np.float32)
    lines, t, parts = [], 0.25, [np.zeros(int(0.25 * SR), np.float32)]
    for ln in sp["lines"]:
        w = pools[ln["audio"]][used[ln["audio"]]]; used[ln["audio"]] += 1
        dur = len(w) / SR
        lines.append(dict(ln, start=t, end=t + dur))
        parts += [w, gap]; t += dur + len(gap) / SR
    tail = sp.get("end_card_secs", 2.6)
    parts.append(np.zeros(int(tail * SR), np.float32))
    audio = np.concatenate(parts)
    total = len(audio) / SR
    wavp = out + ".wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", wavp],
                   input=(audio * 0.95).astype(np.float32).tobytes(), check=True)
    hop = SR // FPS
    rms = np.array([np.sqrt(np.mean(audio[i:i + hop] ** 2)) for i in range(0, len(audio), hop)])
    rms = np.convolve(rms / (rms.max() + 1e-9), np.ones(3) / 3, "same")

    # prepare character frames
    prep = {}
    for k, c in chars.items():
        im = Image.open(os.path.join(base, c["image"])).convert("RGB")
        bg = im.resize((int(im.width * H / im.height), H)).crop(((int(im.width * H / im.height) - W) // 2, 0, (int(im.width * H / im.height) - W) // 2 + W, H))
        bg = bg.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.45))
        cw = int(im.height * 0.86)
        cx = int(im.width * c.get("focus_x", 0.5))
        x0 = min(max(0, cx - cw // 2), im.width - cw)
        crop = im.crop((x0, 0, x0 + cw, im.height)).resize((900, int(900 * im.height / cw)), Image.LANCZOS)
        m = Image.new("L", crop.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, crop.width - 1, crop.height - 1], radius=48, fill=255)
        prep[k] = (bg, crop, m)

    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", wavp, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    nf = int(total * FPS)
    for fi in range(nf):
        tt = fi / FPS
        cur = next((l for l in lines if l["start"] <= tt < l["end"] + 0.14), None)
        if cur is None:
            cur = lines[0] if tt < lines[0]["start"] else lines[-1]
        ending = tt > lines[-1]["end"] + 0.15
        k = cur["who"]
        bg, crop, m = prep[k]
        frame = bg.copy()
        r = float(rms[min(fi, len(rms) - 1)])
        since = tt - cur["start"]
        punch = 1.0 + 0.06 * max(0.0, 1 - since / 0.25)
        s = punch * (1.0 + 0.035 * r) * (1 + 0.02 * min(1, since / 4))
        cw, chh = int(crop.width * s), int(crop.height * s)
        ci = crop.resize((cw, chh), Image.BILINEAR); mi = m.resize((cw, chh), Image.BILINEAR)
        dx = dy = 0
        if cur.get("shake") and r > 0.25:
            dx = int(18 * math.sin(tt * 77)); dy = int(10 * math.cos(tt * 61))
        else:
            dy = int(-10 * r)
        frame.paste(ci, ((W - cw) // 2 + dx, 390 + (1050 - chh) // 2 + dy), mi)
        d = ImageDraw.Draw(frame)
        # name tag
        c = chars[k]
        tag = c["name"]
        f = font(46)
        tw = d.textlength(tag, font=f)
        col = tuple(c.get("color", (255, 255, 255)))
        d.rounded_rectangle([110, 350, 110 + tw + 56, 424], radius=37, fill=col)
        d.text((138, 360), tag, font=f, fill=(15, 15, 15))
        # hook title (top)
        draw_center(frame, EMO.sub("", sp["title"]).strip(), 140, 64, YEL, stroke=6)
        # subtitle
        if not ending:
            draw_center(frame, cur["text"], 1455, 62, (255, 255, 255), maxw=900, stroke=0, box=(0, 0, 0, 200))
        # progress bar
        d.rounded_rectangle([90, 300, W - 90, 312], radius=6, fill=(255, 255, 255))
        d.rounded_rectangle([90, 300, 90 + int((W - 180) * tt / total), 312], radius=6, fill=YEL)
        if ending:
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 170))
            frame = Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")
            y = draw_center(frame, sp["end_question"], 620, 96, YEL, stroke=7)
            y += 60
            for opt in sp["end_options"]:
                y = draw_center(frame, opt, y, 72, (255, 255, 255), stroke=0, box=(40, 40, 40)) + 50
            draw_center(frame, "Pisz w komentarzu!", y + 40, 58, (255, 255, 255), stroke=5)
        ff.stdin.write(frame.tobytes())
    ff.stdin.close(); ff.wait(); os.remove(wavp)
    print(out, f"{total:.1f}s", [(l['who'], round(l['start'], 2), round(l['end'], 2)) for l in lines])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
