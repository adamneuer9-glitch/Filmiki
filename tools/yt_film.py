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
    im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((60, 300), f"CZĘŚĆ {i+1}/{len(parts)}", font=font(40, True), fill=GR)
    t = parts[i][1]; f = 84
    while d.textlength(t, font=font(f, True)) > 520 and f > 40: f -= 4
    d.text((60, 370), t, font=font(f, True), fill=YEL)
    d.text((60, 120), title.upper(), font=font(36, True), fill=WH)
    d.rounded_rectangle([1370, 300, 1870, 800], radius=30, fill=(34, 30, 52, 235), outline=YEL, width=5)
    d.text((1400, 330), "NOTATKA", font=font(40, True), fill=YEL)
    for k, n in enumerate(parts[i][2].split(";")):
        d.text((1400, 410 + k * 80), "• " + n, font=font(34), fill=WH)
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

inputs = []; fc = []
for i, p in enumerate(parts): inputs += ["-i", f"/home/user/Filmiki/rolki/lektury/{p[0]}"]
n = len(parts)
fc.append("".join(f"[{i}:v][{i}:a]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
fc.append("[v]split[v1][v2]")
fc.append("[v1]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=40:10,eq=brightness=-0.25[bg]")
fc.append("[v2]scale=608:1080[fg]")
fc.append("[bg][fg]overlay=656:0[base]")
last = "base"
for i in range(n):
    inputs += ["-loop", "1", "-i", f"{SC}/{slug}_p{i}.png"]
    fc.append(f"[{last}][{n+i}:v]overlay=0:0:shortest=1:enable='between(t,{starts[i]:.2f},{starts[i]+ds[i]:.2f})'[o{i}]"); last = f"o{i}"
fc.append(f"[{last}]drawbox=x=0:y=1068:w='1920*t/{total:.2f}':h=12:color=0xFFD646@1:t=fill[vo]")
# outro
inputs += ["-loop", "1", "-t", str(OUTRO), "-i", f"{SC}/{slug}_outro.png", "-f", "lavfi", "-t", str(OUTRO), "-i", "anullsrc=r=44100:cl=mono"]
oi = n + n
fc.append(f"[vo]fps=30,format=yuv420p[vf];[{oi}:v]fps=30,format=yuv420p,setsar=1[ov];[a]aresample=44100,aformat=channel_layouts=mono[af];[{oi+1}:a]aformat=channel_layouts=mono[oa]")
fc.append("[vf][af][ov][oa]concat=n=2:v=1:a=1[V][A]")
subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fc), "-map", "[V]", "-map", "[A]",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-c:a", "aac", "-b:a", "160k", f"{OUT}/YT_{slug}.mp4"])
ch = [("0:00", "Wstęp")] if False else []
for i, p in enumerate(parts):
    s = int(starts[i]); ch.append(f"{s//60}:{s%60:02d} {p[1]}")
print("\n".join(ch)); print("TOTAL", total + OUTRO)
