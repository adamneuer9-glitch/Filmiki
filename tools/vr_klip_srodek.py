#!/usr/bin/env python3
"""Mem z klipu, w ktorym nasz napis zakrywa stary napis stacji w srodku kadru (klip 576x720)."""
import os, sys, subprocess, tempfile
sys.argv = [sys.argv[0], "ZZZ"]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vr_klipy as V
from PIL import Image, ImageDraw, ImageFont
src = os.path.join(V.ROOT, V.K, "ddtvn_kto_to_bedzie_sprzatal.mp4"); out = os.path.join(V.OUT, "VR333_pomoge_przed_swietami.mp4")
cp = tempfile.mktemp(suffix=".png"); ch = V.cap_png(["Mąż: *pomogę ci*", "*przed świętami* 🎄"], cp); top, d = 280, 12.2
wm = tempfile.mktemp(suffix=".png"); im = Image.new("RGBA", (1080, 60), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 34); t = "vintageroom.pl"
dr.text(((1080 - dr.textlength(t, font=F)) / 2, 8), t, font=F, fill=(255, 255, 255, 170)); im.save(wm)
cy = top + int(406 / 720 * 1125) - ch // 2
fc = (f"color=0x11141c:s=1080x1920:r=30:d={d + 1}[bg];[0:v]delogo=x=48:y=356:w=482:h=100,scale=900:1125:flags=lanczos,tpad=stop_mode=clone:stop_duration=1,setsar=1[v];"
      f"[bg][v]overlay=90:{top}[b];[b][1:v]overlay=0:{cy}[c];[c][2:v]overlay=0:{top + 1125 + 4}[o];[0:a]apad=pad_dur=1[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-loop", "1", "-i", cp, "-loop", "1", "-i", wm, "-filter_complex", fc, "-map", "[o]", "-map", "[a]", "-t", f"{d + 1}",
                "-r", "30", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True, stdin=subprocess.DEVNULL)
print(out, cy, ch)
