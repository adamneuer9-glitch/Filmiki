#!/usr/bin/env python3
"""Miniatury YT 1280x720 dla lektur z lektury_dane (scena z ludzikami z rolki po prawej).
Użycie: yt_miniatura2.py <slug>   (dane w TH poniżej)"""
import sys, os
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import yt_miniatura as M
from lektury_d import scene_fn
from anim import font

TH = {  # slug: (TYTUŁ, podtytuł, pigułka, kolor akcentu, scena)
    "ow": ("OPOWIEŚĆ WIGILIJNA", "streszczenie", "JAK DUCHY ZMIENIŁY SKĄPCA?", (200, 40, 50),
           dict(p=[(330, "SCROOGE", "gr", "shrug")], o=[("ghost", 640, 1050, 1.1), ("chain", 640, 1120, 0.9), ("snow", 0, 0)])),
    "makbet": ("MAKBET", "streszczenie", "KORONA ZA CENĘ KRWI", (170, 30, 40),
               dict(o=[("witches", 300, 1250, 0.75), ("dagger", 660, 1000, 1.3)], p=[(660, "MAKBET", "w", "shrug")], o2=[("crown", 660, 742, 0.8)])),
    "ksiaze": ("MAŁY KSIĄŻĘ", "streszczenie", "CZEGO NAUCZYŁ GO LIS?", (210, 130, 30),
               dict(o=[("stars", 0, 0), ("planet", 460, 1000, 0.9), ("rose", 560, 860, 0.8), ("fox", 700, 1250, 0.9)], p=[(360, "", "y", "", 0.6)])),
    "kordian": ("KORDIAN", "streszczenie", "DLACZEGO ZEMDLAŁ?", (60, 110, 190),
                dict(o=[("door", 680, 1250, 1.0), ("crown", 680, 880, 0.8), ("ghost", 450, 1000, 0.7)], p=[(300, "KORDIAN", "w", "lie", 0.8)])),
    "dzuma": ("DŻUMA", "streszczenie", "ZAMKNIĘCI Z ZARAZĄ", (40, 140, 90),
              dict(o=[("gate", 520, 1250, 0.9), ("rat", 300, 1250, 1.2)], p=[(760, "RIEUX", "w", "point")])),
    "kamienie": ("KAMIENIE NA SZANIEC", "streszczenie", "PRAWDZIWA HISTORIA", (190, 40, 50),
                 dict(o=[("anchor", 460, 800, 1.0)], p=[(240, "RUDY", "o", "fight"), (460, "ALEK", "b", "fight"), (680, "ZOŚKA", "w", "fight")])),
    "chlopi": ("CHŁOPI", "streszczenie", "OJCIEC I SYN KONTRA JAGNA", (160, 110, 40),
               dict(p=[(240, "BORYNA", "w", "point"), (460, "JAGNA", "p", ""), (680, "ANTEK", "b", "fight")], o=[("heart", 460, 790, 0.5)])),
    "romeo": ("ROMEO I JULIA", "streszczenie", "DLACZEGO ZGINĘLI?", (200, 50, 90),
              dict(o=[("balcony", 620, 1250, 1.0), ("moon", 260, 700, 0.6)], p=[(620, "JULIA", "p", "", 0.7), (260, "ROMEO", "b", "up")])),
    "ferdy": ("FERDYDURKE", "streszczenie", "GĘBA I PUPA – O CO CHODZI?", (120, 60, 170),
              dict(o=[("mask", 300, 950, 0.9), ("pupa", 640, 960, 0.9)], p=[(460, "JÓZIO", "w", "shrug", 0.8)])),
    "ballad": ("BALLADYNA", "streszczenie", "ZABIŁA SIOSTRĘ ZA MALINY", (190, 30, 60),
               dict(p=[(560, "BALLADYNA", "r", "fight"), (260, "ALINA", "p", "lie", 0.8)], o=[("basket", 760, 1250, 0.9), ("dagger", 680, 960, 0.9)])),
    "tango": ("TANGO", "streszczenie", "KTO PRZEJĄŁ WŁADZĘ?", (200, 80, 30),
              dict(p=[(320, "ARTUR", "w", "fight"), (600, "EDEK", "br", "dance")], o2=[("crown", 600, 742, 0.7)])),
    "dziady": ("DZIADY cz. III", "streszczenie", "WIELKA IMPROWIZACJA", (110, 60, 170),
               dict(o=[("bars", 460, 1250, 0.9), ("ghost", 740, 1000, 0.7)], p=[(460, "KONRAD", "w", "up")])),
}


def make(slug):
    word, sub, pill, acc, sc = TH[slug]
    img = M.base((22, 20, 34), (30, 26, 44), tuple(min(255, int(c * 0.75)) for c in acc), tuple(int(c * 0.3) for c in acc))
    d = ImageDraw.Draw(img)
    M.title_block(d, word, sub, pill, acc, ("FABUŁA", "MOTYWY", "ZAKOŃCZENIE"))
    lay = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    scene_fn(sc)(ImageDraw.Draw(lay), 1.0, 0.0)
    lay = lay.crop((60, 560, 860, 1290)).resize((460, 420))
    M.floor(d, tuple(int(c * 0.25) + 20 for c in acc), acc)
    img.paste(lay, (820, 600 - 420 + 6 + 8), lay)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 706, 1280, 720], fill=acc)
    img.save(f"{M.OUT}/{slug}_miniatura.jpg", quality=93)


if __name__ == "__main__":
    for s in (sys.argv[1:] or TH):
        make(s)
