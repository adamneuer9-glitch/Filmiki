#!/usr/bin/env python3
"""Mem z klipu, w ktorym nasz napis zakrywa stary napis stacji w srodku kadru (klip szerokosci 576). Uzycie: vr_klip_srodek.py VR333_pomoge_przed_swietami"""
import os, sys, subprocess, tempfile
NAZWA = sys.argv[1]; sys.argv = [sys.argv[0], "ZZZ"]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vr_klipy as V
from PIL import Image, ImageDraw, ImageFont
# nazwa: (klip, napis, wysokosc klipu, delogo x:y:w:h, srodek napisu, dlugosc)
ZAD = {
    "VR333_pomoge_przed_swietami": ("ddtvn_kto_to_bedzie_sprzatal", ["Mąż: *pomogę ci*", "*przed świętami* 🎄"], 720, (48, 356, 482, 100), 406, 12.2),
    "VR347_praca_po_swietach": ("ddtvn_masaz_kadr", ["Praca *po świętach*"], 740, (112, 280, 356, 70), 314, 12.0),
    "VR356_kolega_w_pracy": ("kr_pan_madry_kadr", ["Ty do kolegi, który", "*nic nie robi* 🙃"], 740, (20, 548, 536, 100), 598, 9.6),
    "VR357_zart_mamie": ("kr_leczo_kadr", ["Opowiadasz mamie", "*żart z TikToka* 😐"], 740, (84, 578, 408, 136), 647, 13.1),
}
klip, napis, H, (lx, ly, lw, lh), sr, d = ZAD[NAZWA]
src = os.path.join(V.ROOT, V.K, klip + ".mp4"); out = os.path.join(V.OUT, NAZWA + ".mp4")
cp = tempfile.mktemp(suffix=".png"); ch = V.cap_png(napis, cp); top = 280; HH = int(H * 900 / 576) // 2 * 2
wm = tempfile.mktemp(suffix=".png"); im = Image.new("RGBA", (1080, 60), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 34); t = "vintageroom.pl"
dr.text(((1080 - dr.textlength(t, font=F)) / 2, 8), t, font=F, fill=(255, 255, 255, 170)); im.save(wm)
cy = top + int(sr / H * HH) - ch // 2
fc = (f"color=0x11141c:s=1080x1920:r=30:d={d + 1}[bg];[0:v]delogo=x={lx}:y={ly}:w={lw}:h={lh},scale=900:{HH}:flags=lanczos,tpad=stop_mode=clone:stop_duration=1,setsar=1[v];"
      f"[bg][v]overlay=90:{top}[b];[b][1:v]overlay=0:{cy}[c];[c][2:v]overlay=0:{top + HH + 4}[o];[0:a]apad=pad_dur=1[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-loop", "1", "-i", cp, "-loop", "1", "-i", wm, "-filter_complex", fc, "-map", "[o]", "-map", "[a]", "-t", f"{d + 1}",
                "-r", "30", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True, stdin=subprocess.DEVNULL)
print(out, cy, ch)
