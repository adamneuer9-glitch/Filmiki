#!/usr/bin/env python3
"""Memy na cudzych klipach z postaciami (decyzja właściciela 12.12): zakrywa stary napis i znak wodny TikToka,
ucina końcówkę z logo, dokleja nasz napis. Współrzędne w pikselach źródła 576x1024."""
import sys, os, subprocess, json, textwrap
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__)); from anim import font
U = "/root/.claude/uploads/4823958a-0f90-53ee-a2d2-a09c5f598f73"
OUT = "/home/user/Filmiki/rolki/1212_postacie"; S = 1080/576
JOBS = [
 dict(name="P1_ziomek_paczka_3_tygodnie", src="1fa59d8a", end=14.05,
      black=[(0,575,576,725),(390,735,576,905)], blur=[(0,450,175,575)], box=None,
      caps=[(0, "pov: ziomek tłumaczy ci, czemu paczka z Vinted szła do ciebie 3 tygodnie", 600)]),
 dict(name="P2_gangster_vinted_pyta", src="316fe440", end=6.05,
      black=[(0,660,576,835),(390,735,576,905)], blur=[(0,450,180,660)], box=None,
      caps=[(0, "pov: Vinted pyta, czemu masz 150 sprzedaży w miesiąc i nie masz firmy", 680)]),
 dict(name="P3_odblokowane_2776zl", src="b546c699", end=14.15,
      black=[(390,750,576,905)], blur=[], box=(0,462,576,588),
      caps=[(0, "Jak się czuję, kiedy Vinted w końcu odblokował mi 2776 zł", 470)]),
 dict(name="P4_obiad_przed_po_wstrzymaniu", src="d5f2e180", end=10.28,
      black=[], blur=[(390,740,576,905)], box=(0,448,576,612),
      caps=[(0, "Obiad, kiedy portfel Vinted wypłacił środki", 480), (5.8, "Obiad, kiedy Vinted wstrzymał środki „do wyjaśnienia”", 480)]),
]
def cap_png(text, path):
    im = Image.new("RGBA", (1080, 400), (0,0,0,0)); d = ImageDraw.Draw(im); f = font(54, True)
    lines = textwrap.wrap(text, 30); y = 0
    for ln in lines:
        d.text((540, y), ln, font=f, fill="white", anchor="ma", stroke_width=5, stroke_fill=(0,0,0)); y += 66
    im.save(path); return y
for j in JOBS:
    src = [f for f in os.listdir(U) if f.startswith(j["src"])][0]; src = f"{U}/{src}"
    inputs = ["-i", src]; fc = ["[0:v]scale=1080:1920,setsar=1[v0]"]; last = "v0"; k = 0
    for (x0,y0,x1,y1) in j["blur"]:
        X,Y,W,H = [int(v*S) for v in (x0,y0,x1-x0,y1-y0)]
        fc.append(f"[{last}]split[a{k}][b{k}];[b{k}]crop={W}:{H}:{X}:{Y},gblur=sigma=25[c{k}];[a{k}][c{k}]overlay={X}:{Y}[v{k+1}]"); last=f"v{k+1}"; k+=1
    for (x0,y0,x1,y1) in j["black"]:
        X,Y,W,H = [int(v*S) for v in (x0,y0,x1-x0,y1-y0)]
        fc.append(f"[{last}]drawbox=x={X}:y={Y}:w={W}:h={H}:color=black:t=fill[v{k+1}]"); last=f"v{k+1}"; k+=1
    if j["box"]:
        x0,y0,x1,y1 = j["box"]; X,Y,W,H = [int(v*S) for v in (x0,y0,x1-x0,y1-y0)]
        fc.append(f"[{last}]split[a{k}][b{k}];[b{k}]crop={W}:{H}:{X}:{Y},gblur=sigma=30,drawbox=color=black@0.55:t=fill[c{k}];[a{k}][c{k}]overlay={X}:{Y}[v{k+1}]"); last=f"v{k+1}"; k+=1
    caps = j["caps"]
    for i,(t0,txt,y) in enumerate(caps):
        p = f"{OUT}/_cap{i}.png"; cap_png(txt, p); inputs += ["-i", p]
        t1 = caps[i+1][0] if i+1 < len(caps) else 99
        fc.append(f"[{last}][{i+1}:v]overlay=0:{int(y*S)}:enable='between(t,{t0},{t1-0.001})'[v{k+1}]"); last=f"v{k+1}"; k+=1
    fc.append(f"[0:a]afade=t=out:st={j['end']-0.35}:d=0.35[au]")
    out = f"{OUT}/{j['name']}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[{last}]","-map","[au]",
        "-t",str(j["end"]),"-r","30","-c:v","libx264","-crf","19","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",out],check=True)
    print(out)
for f in os.listdir(OUT):
    if f.startswith("_cap"): os.remove(f"{OUT}/{f}")
