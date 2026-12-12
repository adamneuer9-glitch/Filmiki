#!/usr/bin/env python3
"""Vintage Room: rolka-zrzut w stylu wiadomości prywatnych (ciemny czat, awatar przy rozmówcy, „Wyświetlono”).
Cały czat widać od 1. klatki, bez muzyki w pliku: dźwięk dodaje się w aplikacji TikTok.
Tekst w strefie bezpiecznej x 110–860, y 250–1450. Usage: vr_dm.py  (pliki w rolki/vintageroom/)"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
X0, X1 = 110, 860
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "rolki", "vintageroom")
INTER = "/usr/share/fonts/opentype/inter/Inter-%s.otf"


def F(size, w="Regular"):
    return ImageFont.truetype(INTER % w, size)


def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for word in text.split(" "):
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = word
    lines.append(cur)
    return lines


def avatar(d, cx, cy, r=30):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(214, 216, 220))
    d.ellipse((cx - 11, cy - 17, cx + 11, cy + 5), fill=(150, 153, 160))
    d.pieslice((cx - 22, cy + 8, cx + 22, cy + 52), 180, 360, fill=(150, 153, 160))


def frame(spec):
    # tło: ciemny panel czatu u góry, rozmyty „pokój” pod spodem
    im = Image.new("RGB", (W, H), (6, 7, 10))
    blur = Image.new("RGB", (W, H), (6, 7, 10))
    bd = ImageDraw.Draw(blur)
    bd.rectangle((0, 1250, W, H), fill=(30, 30, 32))
    bd.ellipse((150, 1450, 1000, 2100), fill=(96, 96, 98))
    bd.rectangle((250, 1280, 1080, 1420), fill=(4, 4, 5))
    im.paste(blur.filter(ImageFilter.GaussianBlur(60)))
    d = ImageDraw.Draw(im)
    fs = 37
    font = F(fs)
    lh = int(fs * 1.3)
    # najpierw policz wysokość, żeby panel kończył się tuż pod czatem
    rows = []
    for side, text in spec["msgs"]:
        maxw = 560 if side == "them" else 540
        lines = wrap(d, text, font, maxw)
        bw = max(d.textlength(l, font=font) for l in lines) + 56
        bh = lh * len(lines) + 40
        rows.append((side, lines, bw, bh))
    top = 290
    total = sum(r[3] for r in rows) + 30 * (len(rows) - 1)
    d.rectangle((0, 0, W, top + total + 110), fill=(11, 13, 18))
    y = top
    for side, lines, bw, bh in rows:
        if side == "them":
            x = X0 + 84
            avatar(d, X0 + 30, y + bh - 30)
            d.rounded_rectangle((x, y, x + bw, y + bh), radius=42, fill=(0, 0, 0), outline=(44, 46, 52), width=2)
        else:
            x = X1 - bw
            d.rounded_rectangle((x, y, x + bw, y + bh), radius=42, fill=(52, 54, 60))
        for i, l in enumerate(lines):
            d.text((x + 28, y + 19 + i * lh), l, font=font, fill=(245, 245, 247))
        y += bh + 30
    d.text((X1 - 6, y - 8), "Wyświetlono przed chwilą", font=F(26), fill=(128, 132, 142), anchor="ra")
    d.text((X1, 1400), "vintageroom.pl", font=F(30, "Medium"), fill=(150, 150, 156), anchor="ra")
    return im


def build(spec):
    os.makedirs(OUT, exist_ok=True)
    png = os.path.join("/tmp", spec["name"] + ".png")
    frame(spec).save(png)
    out = os.path.join(OUT, spec["name"] + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                    "-t", str(spec["dur"]), "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "17",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], check=True)
    print(out, png)


SPECS = [
    dict(name="VR6_paczka", dur=9.5, msgs=[
        ("them", "Moja dziewczyna chce cię poznać"),
        ("me", "po co xddd"),
        ("them", "Znalazła paczkę z vintage room"),
        ("me", "I co ja mam do tego lol"),
        ("them", "3 swetry Ralph Lauren. Powiedziałem że to prezent dla niej"),
        ("me", "TO BYŁY MĘSKIE XL. POWODZENIA KURWA"),
    ]),
    dict(name="VR8_ostatecznie", dur=10.5, msgs=[
        ("them", "Witam ostatecznie ile"),
        ("me", "Cena jest w opisie"),
        ("them", "a ostatecznie ostatecznie"),
        ("me", "ta sama"),
        ("them", "ok to wezme jak bedzie za pol ceny"),
        ("me", "TO POCZEKAJ 20 LAT. BĘDZIE JESZCZE BARDZIEJ VINTAGE I DROŻSZA"),
    ]),
    dict(name="VR7_szkola", dur=10.0, msgs=[
        ("them", "siema ile kosztuje wysylka"),
        ("me", "14,99 zł, paczkomat"),
        ("them", "a da sie do szkoly"),
        ("me", "po co do szkoły xd"),
        ("them", "bo matka nie moze wiedziec ze znowu kupilem kurtke"),
        ("me", "PANI OD WF JUŻ NAS ZNA. BIERZ PACZKOMAT"),
    ]),
    dict(name="VR11_jajo", dur=11.0, msgs=[
        ("them", "siema macie cos na zime"),
        ("me", "kurtki, polary, swetry"),
        ("them", "a cos zeby nie latalo mi jajo"),
        ("me", "co"),
        ("them", "bo jak ide do rossmanna to czuje"),
        ("me", "KURTKA JEST DO PASA. NA JAJO NIC NIE MAMY. I NIE PISZ DO PREMIERA"),
    ]),
    dict(name="VR14_wycieraczka", dur=12.0, msgs=[
        ("them", "siema szukam prezentu dla dziewczyny"),
        ("me", "jaki rozmiar nosi"),
        ("them", "nie wiem"),
        ("me", "to co o niej wiesz"),
        ("them", "ze jak nic nie kupie to spie na wycieraczce"),
        ("me", "MAMY POLAR. NA WYCIERACZKĘ W SAM RAZ"),
    ]),
]

if __name__ == "__main__":
    import sys
    for s in SPECS:
        if len(sys.argv) < 2 or sys.argv[1] in s["name"]:
            build(s)
