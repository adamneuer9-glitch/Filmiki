#!/usr/bin/env python3
"""Składa kilka rolek-lektur w film 16:9 (1920x1080) na YouTube: pion 608x1080 w środku, panele rozdziałów/notatek, pasek postępu, outro.
Użycie: yt_film.py <slug> "<Tytuł>" "<Podtytuł miniatury>" part1.mp4|Rozdział|n1;n2;n3 part2.mp4|..."""
import sys, os, subprocess, json
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from anim import font
OUT = "/home/user/Filmiki/rolki/yt_lektury"
SC = "/tmp/claude-0/-home-user-Filmiki/62fa47c8-e52f-5625-8e1f-5cbe8459c56b/scratchpad"
YEL, WH, GR = (255, 214, 70), (240, 240, 248), (170, 166, 200)
slug, title, sub = sys.argv[1:4]
parts = [p.split("|") for p in sys.argv[4:]]
dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())
ds = [dur(f"/home/user/Filmiki/rolki/lektury/{p[0]}") for p in parts]
starts = [sum(ds[:i]) for i in range(len(ds))]
total = sum(ds)
OUTRO = 6.0

def panel(i):
    # prawa kolumna 1080..1920 (840 px): tytuł filmu, rozdział, notatka; napisy wklejane z rolki niżej
    im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    X = 1120
    d.rounded_rectangle([X, 50, X + d.textlength(title.upper(), font=font(34, True)) + 32, 104], radius=10, fill=YEL)
    d.text((X + 16, 58), title.upper(), font=font(34, True), fill=(14, 12, 22))
    d.text((X, 150), f"CZĘŚĆ {i+1}/{len(parts)}", font=font(38, True), fill=GR)
    t = parts[i][1]; f = 92
    while d.textlength(t, font=font(f, True)) > 760 and f > 40: f -= 4
    d.text((X, 200), t, font=font(f, True), fill=YEL, stroke_width=4, stroke_fill=(10, 10, 16))
    d.rounded_rectangle([X, 340, 1880, 760], radius=28, fill=(34, 30, 52, 230), outline=YEL, width=5)
    d.text((X + 30, 365), "NOTATKA NA MATURĘ", font=font(36, True), fill=YEL)
    for k, n in enumerate(parts[i][2].split(";")):
        nf = 40
        while d.textlength("• " + n, font=font(nf)) > 690 and nf > 26: nf -= 2
        d.text((X + 30, 440 + k * 95), "• " + n, font=font(nf), fill=WH)
    return im
for i in range(len(parts)): panel(i).save(f"{SC}/{slug}_p{i}.png")
# outro
o = Image.new("RGB", (1920, 1080), (18, 16, 28)); d = ImageDraw.Draw(o)
d.text((960, 380), "SUBSKRYBUJ", font=font(140, True), fill=YEL, anchor="mm")
d.text((960, 540), "Lektury w minutę – nowa lektura codziennie", font=font(56), fill=WH, anchor="mm")
d.text((960, 650), "Zapisz film przed sprawdzianem", font=font(46), fill=GR, anchor="mm")
o.save(f"{SC}/{slug}_outro.png")
# miniatura
t = Image.new("RGB", (1280, 720), (18, 16, 28)); d = ImageDraw.Draw(t)
d.rectangle([0, 0, 1280, 14], fill=YEL)
d.text((70, 90), "LEKTURY W MINUTĘ", font=font(44, True), fill=GR)
f = 150
while d.textlength(title.upper(), font=font(f, True)) > 1140 and f > 60: f -= 6
d.text((70, 260), title.upper(), font=font(f, True), fill=YEL, stroke_width=4, stroke_fill=(10, 10, 16))
d.text((70, 470), sub, font=font(64, True), fill=WH)
d.rounded_rectangle([70, 590, 520, 665], radius=36, fill=YEL); d.text((295, 628), "FABUŁA · MOTYWY · KONIEC", font=font(26, True), fill=(18, 16, 28), anchor="mm")
t.save(f"{OUT}/{slug}_miniatura.jpg", quality=92)

import lektury
lektury.grad().crop((990, 260, 1080, 1340)).resize((840, 1080)).save(f"{SC}/{slug}_rbg.png")
inputs = []; fc = []
for i, p in enumerate(parts): inputs += ["-i", f"/home/user/Filmiki/rolki/lektury/{p[0]}"]
n = len(parts)
RBG = 2 * n + 2
fc.append("".join(f"[{i}:v][{i}:a]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
fc.append("[v]split=2[v1][v3]")
fc.append("[v1]crop=1080:1080:0:260[left]")           # scena z ludzikami, bez skalowania
fc.append("[v3]crop=900:130:10:1335,scale=760:110,pad=780:130:10:10:color=0x18162A,drawbox=x=0:y=0:w=iw:h=ih:color=0xFFD646@1:t=4[cap]")    # napisy słowo po słowie
fc.append("color=c=black:s=1920x1080:r=30[cv]")
fc.append("[cv][left]overlay=0:0:shortest=1[c1]")
fc.append(f"[c1][{RBG}:v]overlay=1080:0:shortest=1[c2]")
fc.append("[c2][cap]overlay=1120:810[base]")
last = "base"
for i in range(n):
    inputs += ["-loop", "1", "-i", f"{SC}/{slug}_p{i}.png"]
    fc.append(f"[{last}][{n+i}:v]overlay=0:0:shortest=1:enable='between(t,{starts[i]:.2f},{starts[i]+ds[i]:.2f})'[o{i}]"); last = f"o{i}"
fc.append(f"[{last}]drawbox=x=0:y=1068:w='1920*t/{total:.2f}':h=12:color=0xFFD646@1:t=fill[vo]")
# outro
inputs += ["-loop", "1", "-t", str(OUTRO), "-i", f"{SC}/{slug}_outro.png", "-f", "lavfi", "-t", str(OUTRO), "-i", "anullsrc=r=44100:cl=mono"]
oi = n + n
inputs += ["-loop", "1", "-i", f"{SC}/{slug}_rbg.png"]
fc.append(f"[vo]fps=30,format=yuv420p[vf];[{oi}:v]fps=30,format=yuv420p,setsar=1[ov];[a]aresample=44100,aformat=channel_layouts=mono[af];[{oi+1}:a]aformat=channel_layouts=mono[oa]")
fc.append("[vf][af][ov][oa]concat=n=2:v=1:a=1[V][A]")
subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fc), "-map", "[V]", "-map", "[A]",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-c:a", "aac", "-b:a", "160k", f"{OUT}/YT_{slug}.mp4"])
ch = [("0:00", "Wstęp")] if False else []
for i, p in enumerate(parts):
    s = int(starts[i]); ch.append(f"{s//60}:{s%60:02d} {p[1]}")
print("\n".join(ch)); print("TOTAL", total + OUTRO)
