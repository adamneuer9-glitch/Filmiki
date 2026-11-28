#!/usr/bin/env python3
"""Sprawdza, czy napisy/dymki/powiadomienia w rolkach night_vs mieszczą się w bezpiecznej strefie TikToka.
Strefa: x 60-900 (prawy margines na przyciski), y 300-1440 (dół zajmuje opis i nick). Usage: safezone_check.py name..."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from anim import font
import night_vs as nv

XMIN, XMAX, YMIN, YMAX = 60, 900, 300, 1440


def check(name):
    spec = nv.SPECS[name]
    dur, draw = nv.make(spec)
    bad, box = [], [9999, 9999, -1, -1]
    t = 0.0
    while t < dur:
        a = np.asarray(draw(t).convert("RGB")).astype(int)
        white = (a.min(axis=2) >= 235)
        yellow = (a[:, :, 0] > 230) & (a[:, :, 1] > 180) & (a[:, :, 2] < 90)
        m = white | yellow
        # ignoruj "zzz" i wąskie artefakty: bierzemy tylko wiersze/kolumny z >=3 pikselami
        ys, xs = np.where(m)
        if len(xs):
            x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
            box = [min(box[0], x0), min(box[1], y0), max(box[2], x1), max(box[3], y1)]
            if x0 < XMIN or x1 > XMAX or y0 < YMIN or y1 > YMAX:
                bad.append((round(t, 1), int(x0), int(y0), int(x1), int(y1)))
        t += 0.2
    f = font(34, True)
    from PIL import Image, ImageDraw
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    wide = [s for s in spec["bubbles"] + spec.get("rbubbles", []) if d.textlength(s, font=f) > 360]
    nf = font(30, True)
    wide_n = [n[2] for n in spec.get("notifs", []) if d.textlength(n[2], font=nf) > 540]
    print(f"{name:10s} bbox x{box[0]}-{box[2]} y{box[1]}-{box[3]} | poza strefą: {len(bad)} klatek {bad[:3]} | za szerokie dymki: {wide} | za szerokie powiadomienia: {wide_n}")
    return not bad and not wide and not wide_n


if __name__ == "__main__":
    ok = all([check(n) for n in sys.argv[1:]])
    sys.exit(0 if ok else 1)
