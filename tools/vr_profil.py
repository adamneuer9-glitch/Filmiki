#!/usr/bin/env python3
"""Vintage Room: zdjęcia profilowe 1080x1080 (treść mieści się w kole, bez logo marek)."""
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
OUT = os.path.join(os.path.dirname(__file__), "..", "rolki", "vintageroom", "profilowe")
GREEN, CREAM, NAVY, GOLD = (24, 58, 44), (240, 232, 214), (20, 28, 48), (196, 164, 104)
def fp(name):
    return subprocess.check_output(["fc-match", "-f", "%{file}", name]).decode()
SERIF_B, SERIF = fp("Bitstream Charter:bold"), fp("Bitstream Charter")
ANTON = os.path.join(os.path.dirname(__file__), "fonts", "Anton-PL.ttf")
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
S = 2160  # rysowanie w 2x, potem zmniejszenie
def spaced(d, cx, y, text, font, fill, gap):
    w = sum(d.textlength(c, font=font) for c in text) + gap * (len(text) - 1)
    x = cx - w / 2
    for c in text:
        d.text((x, y), c, font=font, fill=fill)
        x += d.textlength(c, font=font) + gap
def save(im, name):
    im.resize((1080, 1080), Image.LANCZOS).save(os.path.join(OUT, name), quality=95)
def a():  # monogram w pierścieniu, zieleń + krem
    im = Image.new("RGB", (S, S), GREEN); d = ImageDraw.Draw(im)
    d.ellipse((230, 230, S - 230, S - 230), outline=GOLD, width=10)
    d.ellipse((270, 270, S - 270, S - 270), outline=GOLD, width=3)
    d.text((S / 2, S / 2 - 90), "VR", font=ImageFont.truetype(SERIF_B, 760), fill=CREAM, anchor="mm")
    spaced(d, S / 2, 1420, "VINTAGE ROOM", ImageFont.truetype(INTER, 92), GOLD, 26)
    save(im, "profil_A_monogram.jpg")
def b():  # napis blokowy, krem + zieleń
    im = Image.new("RGB", (S, S), CREAM); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(ANTON, 470)
    d.text((S / 2, 800), "VINTAGE", font=f, fill=GREEN, anchor="mm")
    d.text((S / 2, 1290), "ROOM", font=f, fill=GREEN, anchor="mm")
    d.line((620, 1060, S - 620, 1060), fill=GOLD, width=10)
    spaced(d, S / 2, 1570, "SECOND HAND", ImageFont.truetype(INTER, 78), GOLD, 30)
    save(im, "profil_B_napis.jpg")
def c():  # wieszak + nazwa, granat
    im = Image.new("RGB", (S, S), NAVY); d = ImageDraw.Draw(im)
    cx, top = S / 2, 520
    d.arc((cx - 90, top, cx + 90, top + 180), 180, 90, fill=CREAM, width=26)      # haczyk
    d.line((cx, top + 178, cx, top + 290), fill=CREAM, width=26)
    d.line((cx, top + 285, cx - 520, top + 560), fill=CREAM, width=30)
    d.line((cx, top + 285, cx + 520, top + 560), fill=CREAM, width=30)
    d.line((cx - 524, top + 560, cx + 524, top + 560), fill=CREAM, width=30)
    for x in (cx - 520, cx + 520, cx):
        yy = top + 560 if x != cx else top + 285
        d.ellipse((x - 15, yy - 15, x + 15, yy + 15), fill=CREAM)
    f = ImageFont.truetype(SERIF_B, 230)
    d.text((cx, 1330), "Vintage Room", font=f, fill=CREAM, anchor="mm")
    spaced(d, cx, 1500, "1 SZTUKA  =  1 SZANSA", ImageFont.truetype(INTER, 70), GOLD, 16)
    save(im, "profil_C_wieszak.jpg")
a(); b(); c()
# podgląd w kole, jak na TikToku
prev = Image.new("RGB", (1080 * 3 + 80, 1120), (18, 18, 20))
for i, n in enumerate(["profil_A_monogram.jpg", "profil_B_napis.jpg", "profil_C_wieszak.jpg"]):
    im = Image.open(os.path.join(OUT, n)); m = Image.new("L", (1080, 1080), 0)
    ImageDraw.Draw(m).ellipse((0, 0, 1080, 1080), fill=255)
    prev.paste(im, (20 + i * 1100, 20), m)
prev.resize((1660, 560)).save(sys.argv[1])
