#!/usr/bin/env python3
"""Czaty Vintage Room jako karuzela 2 zdjęć (1: bez puenty, 2: z puentą) pod automatyczną muzykę TikToka."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import vr_ig as g
OUT = os.path.join(g.ROOT, "rolki/vintageroom/foto"); os.makedirs(OUT, exist_ok=True)
sel = sys.argv[1:] or [""]
for s in g.SPECS:
    if not s.get("reveal") or not any(x in s["name"] for x in sel): continue
    steps = sum(1 for w, _ in s["items"] if w in (g.T, g.M))
    g.frame(s, steps - 1).save(os.path.join(OUT, s["name"] + "_1.jpg"), quality=92)
    g.frame(s, steps).save(os.path.join(OUT, s["name"] + "_2.jpg"), quality=92)
    print(s["name"])
