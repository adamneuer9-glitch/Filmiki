#!/usr/bin/env python3
"""Rolka ze zrzutow prawdziwego czatu AI: kawalki pojawiaja sie po kolei, bez dzwieku."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
X0, X1, Y0, Y1 = 110, 860, 250, 1450
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Z = os.path.join(ROOT, "rolki/vintageroom/zrzuty")

# (plik, y_od, y_do, y_podzialu) w pikselach oryginalu; czasy trwania kolejnych stanow
SPECS = dict(
    VR17_tata_wifi=dict(
        parts=[("tata_1.jpg", 70, 672, 390), ("tata_2.jpg", 60, 520, 290), ("tata_3.jpg", 40, 450, 265)],
        durs=[1.3, 2.6, 1.3, 1.3, 1.6, 3.2],
    ),
)

def build(name, spec):
    bw = X1 - X0
    pieces = []
    for f, a, b, s in spec["parts"]:
        im = Image.open(os.path.join(Z, f)).convert("RGB")
        ImageDraw.Draw(im).rectangle((im.width - 40, 0, im.width, im.height), fill=(0, 0, 0))  # pasek przewijania
        for (p, q) in ((a, s), (s, b)):
            c = im.crop((0, p, im.width, q))
            pieces.append(c.resize((bw, round(c.height * bw / c.width)), Image.LANCZOS))
    total = sum(p.height for p in pieces)
    assert total <= Y1 - Y0 - 50, total
    y = Y0 + (Y1 - Y0 - 50 - total) // 2
    font = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 30)
    tmp = tempfile.mkdtemp()
    lst = []
    assert len(spec["durs"]) == len(pieces)
    for n in range(1, len(pieces) + 1):
        fr = Image.new("RGB", (W, H), (0, 0, 0))
        yy = y
        for p in pieces[:n]:
            fr.paste(p, (X0, yy)); yy += p.height
        d = ImageDraw.Draw(fr)
        t = "vintageroom.pl"
        d.text((X1 - d.textlength(t, font=font), Y1 - 40), t, font=font, fill=(120, 120, 120))
        fp = os.path.join(tmp, f"{n}.png"); fr.save(fp)
        lst += [f"file '{fp}'", f"duration {spec['durs'][n-1]}"]
    lst.append(f"file '{fp}'")
    lp = os.path.join(tmp, "l.txt"); open(lp, "w").write("\n".join(lst))
    out = os.path.join(ROOT, "rolki/vintageroom", name + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lp,
                    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "17",
                    "-c:a", "aac", "-shortest", "-movflags", "+faststart", out], check=True)
    fr.save(os.path.join(tmp, "last.jpg")); print(out, os.path.join(tmp, "last.jpg"))

for k, v in SPECS.items():
    if len(sys.argv) < 2 or sys.argv[1] in k:
        build(k, v)
