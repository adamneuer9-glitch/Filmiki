#!/usr/bin/env python3
"""Props VT3D3 (montaż v8) dla rolek 9–10.12 z rolki/0912h/prompts.json (hook C). Użycie: vt3d_prep_0912.py"""
import json, subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from vt3d_prep import T, BG, O
SRC = "/home/user/Filmiki/rolki/0912h"; TEMPO = 1.1
P = json.load(open(f"{SRC}/prompts.json"))
for k, v in P.items():
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{SRC}/{k}.mp3", "-filter:a", f"atempo={TEMPO}", "-b:a", "192k", f"{O}/{k}.mp3"], check=True)
    ws = [[w, float(s) / TEMPO, float(e) / TEMPO] for w, s, e in json.load(open(f"{SRC}/{k}_words.json"))]
    tw = T(ws, "To", after=T(ws, "Vinted"))
    t = dict(word=tw, po=T(ws, "Po", after=tw), sp=T(ws, "Sprzedający"), pl=T(ws, "Polacy"), wiec=T(ws, "więc"), dow=T(ws, "Dowód"), cta=T(ws, "Napisz"))
    br, pr = v["brand"], v["price"]
    d = dict(voice=f"vt3d/{k}.mp3", words=ws, photo=f"vt3d/p{v['zam']:02d}.jpg", card=f"vt3d/c{v['zam']:02d}.png", price=pr, brand=br,
             hook1="NIKT TEGO NIE WPISUJE", hook2=f"{br.title()} za {pr} zł", word=v["word"], lang=v["lang"], meaning=v["meaning"],
             seller=v["seller"], pl=v["pl"], t=t, bg=[f"vt3d/p{n:02d}.jpg" for n in BG if n != v["zam"]][:10], total=round(ws[-1][2] + 0.6, 2),
             say=T(ws, v["word"][:4], after=tw), l1="NIKT TEGO NIE WPISUJE", l2=f"{br.replace('THE ', '')} ZA {pr} ZŁ")
    json.dump(d, open(f"{O}/{k}_props3.json", "w"), ensure_ascii=False)
    print(k, round(d["say"], 2), {a: round(b, 2) for a, b in t.items()})
