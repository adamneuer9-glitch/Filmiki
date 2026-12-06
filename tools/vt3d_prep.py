#!/usr/bin/env python3
"""VintedTips montaż „3D / premium” (Remotion, kompozycja VT3D w remotion/src/VT3D.tsx).
Przygotowuje assety do remotion/public/vt3d/: miniatury produktów (pNN.jpg), karty zamówień (cNN.png),
lektora przyspieszonego 1,1 (klucz.mp3 + słowa) i props JSON dla każdej rolki z rolki/0612h/prompts.json.
Użycie: vt3d_prep.py h4 h5 h6
Render: cd remotion && npx remotion render src/index.ts VT3D out.mp4 --props=public/vt3d/h4_props.json
Muzyka: tools/mix_music.sh out.mp4 rolki/muzyka/bounce_vinted.mp3 final.mp4 -17"""
import json, os, subprocess, sys, unicodedata
from PIL import Image, ImageFilter

R = "/home/user/Filmiki"
Z, O, SRC = f"{R}/rolki/zakupy", f"{R}/remotion/public/vt3d", f"{R}/rolki/0612h"
TEMPO = 1.1
SELL = {"h1": "The North Face tuulitakki", "h2": "Přechodová bunda Peak performance", "h3": "North Face dunvest",
        "h4": "Bluza de barbati Ralph Lauren", "h5": "North face vinterjakke", "h6": "Moncler šilta striukė",
        "h7": "Dior stilīgi", "h8": "Brunello Cucinelli alpaca blend seelik", "h9": "Isabel Marant gröna sneakers"}
PL = {"h1": "wiatrówka north face", "h2": "kurtka peak performance", "h3": "kamizelka north face",
      "h4": "bluza męska ralph lauren", "h5": "kurtka zimowa north face", "h6": "kurtka moncler",
      "h7": "botki dior", "h8": "spódnica brunello", "h9": "sneakersy isabel marant"}
BG = [1, 10, 20, 23, 47, 52, 33, 32, 6, 12, 15, 18, 25, 28]


def nn(x):
    x = unicodedata.normalize("NFKD", x.lower().replace("ł", "l")); return "".join(c for c in x if c.isalnum())


def T(ws, needle, nth=1, after=-1):
    k = 0
    for w, s, e in ws:
        if s >= after and nn(w).startswith(nn(needle)):
            k += 1
            if k == nth:
                return s
    raise KeyError(needle)


def export_photos():
    os.makedirs(O, exist_ok=True)
    for f in sorted(os.listdir(Z)):
        if not f.startswith("zam_"):
            continue
        n = int(f[4:6]); im = Image.open(f"{Z}/{f}").convert("RGB")
        th = im.crop((48, 47, 192, 205)).resize((576, 632), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 120, 2))
        th.save(f"{O}/p{n:02d}.jpg", quality=92); im.save(f"{O}/c{n:02d}.png")
    for s in ("whoosh", "pop", "ding", "tick"):
        subprocess.run(["cp", f"{R}/rolki/sfx/{s}.wav", O], check=True)


def props(k):
    P = json.load(open(f"{SRC}/prompts.json")); v = P[k]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{SRC}/{k}.mp3", "-filter:a", f"atempo={TEMPO}", "-b:a", "192k", f"{O}/{k}.mp3"], check=True)
    ws = [[w, s / TEMPO, e / TEMPO] for w, s, e in json.load(open(f"{SRC}/{k}_words.json"))]
    tw = T(ws, "To", after=T(ws, "Vinted") if v["hook"] != "A" else T(ws, "tytule"))
    t = dict(word=tw, po=T(ws, "Po", after=tw), sp=T(ws, "Sprzedający"), pl=T(ws, "Polacy"), wiec=T(ws, "więc"), dow=T(ws, "Dowód"), cta=T(ws, "Napisz"))
    pr, br = f"{v['price']} ZŁ", v["brand"]
    h1, h2 = {"A": (f"{pr} ZA {br}", "przez 1 słowo w tytule"), "B": ("WPISZ TO 1 SŁOWO", f"{br.title()} za {pr.lower()}"),
              "C": ("NIKT TEGO NIE WPISUJE", f"{br.title()} za {pr.lower()}")}[v["hook"]]
    bg = [f"vt3d/p{n:02d}.jpg" for n in BG if n != v["zam"]][:10]
    d = dict(voice=f"vt3d/{k}.mp3", words=ws, photo=f"vt3d/p{v['zam']:02d}.jpg", card=f"vt3d/c{v['zam']:02d}.png", price=v["price"], brand=br,
             hook1=h1, hook2=h2, word=v["word"], lang=v["lang"], meaning=v["meaning"], seller=SELL[k], pl=PL[k], t=t, bg=bg, total=round(ws[-1][2] + 0.6, 2))
    json.dump(d, open(f"{O}/{k}_props.json", "w"), ensure_ascii=False)


if __name__ == "__main__":
    export_photos()
    for k in sys.argv[1:]:
        props(k)
