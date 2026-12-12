#!/usr/bin/env python3
"""Vintage Room: śmieszne rolki-zrzuty (czat, DM, uwaga z dziennika). Wiadomości wskakują po kolei, puenta na końcu.
Cały tekst w strefie bezpiecznej x 110–860, y 250–1450. Usage: vr_memy.py [nazwa]  (pliki w rolki/vintageroom/)"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
X0, X1, Y0, Y1 = 110, 860, 250, 1450
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "rolki", "vintageroom")
INTER = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
POP = os.path.join(ROOT, "rolki", "pro", "AUDIO", "sfx_pop.wav")
MUSIC = os.path.join(ROOT, "rolki", "muzyka", "lofi_vs_1.mp3")
GREEN = (38, 84, 62)
CREAM = (238, 230, 212)


def F(size, w="Regular"):
    return ImageFont.truetype(INTER % w, size)


def wrap(d, text, font, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split(" "):
            t = (cur + " " + word).strip()
            if d.textlength(t, font=font) <= maxw:
                cur = t
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def chat_frame(spec, n):
    """n = ile wiadomości widać."""
    dark = spec.get("theme", "dark") == "dark"
    bg = (10, 10, 12) if dark else (244, 242, 238)
    fg = (255, 255, 255) if dark else (20, 20, 22)
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    # nagłówek rozmowy
    d.ellipse((X0, Y0, X0 + 76, Y0 + 76), fill=(70, 70, 76) if dark else (200, 198, 192))
    d.text((X0 + 38, Y0 + 38), spec["title"][0], font=F(40, "SemiBold"), fill=fg, anchor="mm")
    d.text((X0 + 98, Y0 + 2), spec["title"], font=F(40, "SemiBold"), fill=fg)
    d.text((X0 + 98, Y0 + 48), spec.get("sub", "online"), font=F(26), fill=(150, 150, 156))
    d.line((X0, Y0 + 100, X1, Y0 + 100), fill=(48, 48, 54) if dark else (214, 212, 206), width=2)
    y = Y0 + 130
    fs = spec.get("size", 40)
    font = F(fs)
    for side, text in spec["msgs"][:n]:
        ai = side == "ai"
        f2 = F(fs, "SemiBold") if text.isupper() else font
        maxw = (X1 - X0 - 40) if ai else 560
        lines = wrap(d, text, f2, maxw)
        lh = int(fs * 1.32)
        bw = max(d.textlength(l, font=f2) for l in lines) + 56
        bh = lh * len(lines) + 36
        if ai:  # odpowiedź bez dymka, jak w czacie z asystentem
            for i, l in enumerate(lines):
                d.text((X0, y + 10 + i * lh), l, font=f2, fill=fg)
            y += lh * len(lines) + 44
            continue
        if side == "me":
            x = X1 - bw
            col = GREEN if spec.get("me", "green") == "green" else (62, 62, 68)
            tc = (255, 255, 255)
        else:
            x = X0
            col = (40, 40, 46) if dark else (228, 226, 220)
            tc = fg
        d.rounded_rectangle((x, y, x + bw, y + bh), radius=34, fill=col)
        for i, l in enumerate(lines):
            d.text((x + 28, y + 18 + i * lh), l, font=f2, fill=tc)
        y += bh + 22
    assert y <= Y1 - 60, (spec["name"], y)
    d.text((X1, Y1 - 44), "vintageroom.pl", font=F(30, "Medium"), fill=(150, 150, 156), anchor="ra")
    return im


def uwaga_frame(spec, n):
    im = Image.new("RGB", (W, H), (232, 228, 224))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((X0 - 20, Y0, X1 + 20, Y1 - 70), radius=18, fill=(252, 252, 252))
    d.text((X0, Y0 + 24), "←  Uwagi", font=F(38, "SemiBold"), fill=(30, 30, 40))
    d.rectangle((X0 - 20, Y0 + 96, X1 + 20, Y0 + 166), fill=(250, 222, 226))
    d.text((X0, Y0 + 110), "!  Uwaga", font=F(36, "SemiBold"), fill=(196, 40, 60))
    y = Y0 + 196
    for k, v in spec["meta"]:
        d.text((X0, y), k, font=F(27), fill=(120, 120, 130))
        d.text((X0 + 230, y), v, font=F(29, "SemiBold"), fill=(30, 30, 40))
        y += 58
    d.line((X0, y, X1, y), fill=(226, 226, 230), width=2)
    y += 24
    d.text((X0, y), "Treść uwagi", font=F(27), fill=(120, 120, 130))
    y += 52
    font = F(33)
    for para in spec["paras"][:n]:
        for l in wrap(d, para, font, X1 - X0):
            d.text((X0, y), l, font=font, fill=(30, 30, 40))
            y += 45
        y += 24
    assert y <= Y1 - 90, (spec["name"], y)
    d.text((X1, Y1 - 44), "vintageroom.pl", font=F(30, "Medium"), fill=(120, 120, 126), anchor="ra")
    return im


def build(spec):
    os.makedirs(OUT, exist_ok=True)
    kind = spec.get("kind", "chat")
    items = spec["msgs"] if kind == "chat" else spec["paras"]
    start = spec.get("start", 2)
    times = [0.0]
    for g in spec["gaps"]:
        times.append(times[-1] + g)
    assert len(times) == len(items) - start + 1, spec["name"]
    total = times[-1] + spec.get("hold", 3.6)
    tmp = os.path.join("/tmp", "vr_" + spec["name"])
    os.makedirs(tmp, exist_ok=True)
    lst = []
    for i, t in enumerate(times):
        p = os.path.join(tmp, f"{i}.png")
        (chat_frame if kind == "chat" else uwaga_frame)(spec, start + i).save(p)
        dur = (times[i + 1] if i + 1 < len(times) else total) - t
        lst.append(f"file '{p}'\nduration {dur:.3f}\n")
    lst.append(f"file '{p}'\n")
    open(os.path.join(tmp, "l.txt"), "w").write("".join(lst))
    pops = times[1:]
    ins = ["-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "l.txt"), "-ss", str(spec.get("music_at", 8)), "-i", MUSIC]
    fc = [f"[1:a]volume=0.55,afade=t=in:d=0.3,afade=t=out:st={total - 0.8:.2f}:d=0.8[m]"]
    mix = "[m]"
    for i, t in enumerate(pops):
        ins += ["-i", POP]
        fc.append(f"[{i + 2}:a]adelay={int(t * 1000)}:all=1,volume=1.6[p{i}]")
        mix += f"[p{i}]"
    fc.append(f"{mix}amix=inputs={len(pops) + 1}:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=11[a]")
    out = os.path.join(OUT, spec["name"] + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]",
                    "-vf", "fps=30,format=yuv420p", "-t", f"{total:.2f}", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out], check=True)
    print(out, round(total, 1))


SPECS = [
    dict(name="VR1_mama", title="Mama", me="green", gaps=[1.7, 1.5, 1.5, 2.0], msgs=[
        ("me", "mamo kupilem sweter ralph lauren"),
        ("them", "Nowy?"),
        ("me", "uzywany"),
        ("them", "Po kim?"),
        ("me", "nie wiem"),
        ("them", "Kurwa, a po bracie to nie chciałeś nosić."),
    ]),
    dict(name="VR2_babcia", title="Asystent AI", sub="czat", me="grey", size=34, gaps=[2.6, 2.2, 2.0, 2.2, 2.4], hold=4.0, msgs=[
        ("me", "jestem krystyna mam 74 lata wnuczek mowi ze moj sweter jest vintage czy to cos zlego"),
        ("ai", "Witaj, Krystyno! Spokojnie, to komplement. Vintage znaczy: stary, ale modny."),
        ("me", "to dobrze bo powiedzial tez ze dziadek jest vintage"),
        ("ai", "To już trochę mniej komplement."),
        ("me", "i ze wystawi go na vintage room"),
        ("ai", "KRYSTYNO. SWETER CZY DZIADKA?!"),
        ("me", "nie dopytalam a dziadka nie ma w fotelu"),
    ]),
    dict(name="VR3_uwaga", kind="uwaga", start=1, gaps=[3.6, 3.6, 3.4], hold=4.2,
         meta=[("Data", "11.12.2026"), ("Kategoria", "Niewłaściwe zachowanie"), ("Przedmiot", "Wychowanie fizyczne")],
         paras=[
             "Uczeń przyszedł na WF w polówce Ralph Lauren i odmówił ćwiczeń, tłumacząc, że „old money się nie poci”.",
             "Na uwagę, że to lekcja, odpowiedział, że w jego rodzinie od pokoleń nikt nie biega, wszyscy dziedziczą.",
             "Następnie próbował sprzedać mi kurtkę z szatni „w jednym egzemplarzu”.",
             "Kurtka była moja. Proszę o pilny kontakt.",
         ]),
    dict(name="VR4_rozmiar", title="Klient", sub="wiadomość do sklepu", me="green", gaps=[1.6, 1.4, 1.4, 1.8, 1.6, 2.0], hold=3.8, size=35, msgs=[
        ("them", "siema macie te kurtke w L"),
        ("me", "Nie. Każda rzecz jest u nas w jednym egzemplarzu."),
        ("them", "a jutro bedzie"),
        ("me", "Nie."),
        ("them", "a jak ladnie poprosze"),
        ("me", "To dalej będzie jedna. I dalej M."),
        ("them", "dobra to schudne"),
        ("me", "Masz czas, dopóki ktoś inny nie kliknie „kup”."),
    ]),
    dict(name="VR5_tata", title="Tata", me="green", gaps=[1.6, 1.6, 1.4, 1.4, 2.0], msgs=[
        ("me", "tato pamietasz swoja kurtke north face z 98"),
        ("them", "A co"),
        ("me", "bo takie sa teraz modne"),
        ("them", "Wiem."),
        ("me", "skad"),
        ("them", "Bo od tygodnia nie ma jej w szafie."),
        ("them", "ODDAWAJ."),
    ]),
    dict(name="VR9_babcia_sklep", title="Babcia", me="green", size=38, gaps=[1.7, 1.5, 1.7, 1.5, 1.9], hold=3.8, msgs=[
        ("them", "Wnusiu widzialam twoj sklep w internecie"),
        ("me", "i jak babciu"),
        ("them", "Ladne. Ale czemu sprzedajesz stare rzeczy"),
        ("me", "bo to vintage"),
        ("them", "To ja mam cala szafe vintage. I dziadka."),
        ("me", "babciu nie"),
        ("them", "Dziadek tez w jednym egzemplarzu."),
    ]),
    dict(name="VR10_uwaga_matma", kind="uwaga", start=1, gaps=[3.4, 3.4, 3.6], hold=4.2,
         meta=[("Data", "14.12.2026"), ("Kategoria", "Niewłaściwe zachowanie"), ("Przedmiot", "Matematyka")],
         paras=[
             "Uczeń na pytanie, ile to 240 minus 140, odpowiedział, że „zależy od stanu i metki”.",
             "Zadanie o dwóch pociągach rozwiązał stwierdzeniem, że paczkomatem będzie szybciej.",
             "Podczas kartkówki mierzył koledze sweter „pacha–pacha”, twierdząc, że to geometria.",
             "Proszę o rozmowę z synem. Sweter kolegi rzeczywiście miał 56 cm.",
         ]),
    dict(name="VR12_choinka", title="Mama", me="green", gaps=[1.5, 1.5, 2.0], hold=3.8, msgs=[
        ("them", "Co chcesz pod choinkę"),
        ("me", "sweter ralph lauren z vintage room"),
        ("them", "Używany??"),
        ("me", "vintage mamo"),
        ("them", "To dostaniesz po dziadku. Vintage, oversize i jeszcze nim pachnie."),
    ]),
    dict(name="VR13_uwaga_jajo", kind="uwaga", start=1, gaps=[3.2, 3.2, 3.2], hold=4.2,
         meta=[("Data", "15.12.2026"), ("Kategoria", "Niewłaściwe zachowanie"), ("Przedmiot", "Muzyka")],
         paras=[
             "Uczeń podczas próby jasełek zamiast kolędy zaśpiewał „i chodź do Rossmann”.",
             "Na pytanie, co mu lata, odpowiedział zgodnie z prawdą.",
             "Poproszony o powagę oświadczył, że napisze do premiera.",
             "Proszę o pilny kontakt. Pan dyrektor też już to nuci.",
         ]),
    dict(name="VR15_ciocia", title="Ciocia Grażyna", me="green", size=38, gaps=[1.5, 1.4, 1.8, 1.4, 2.2], hold=4.0, msgs=[
        ("them", "A dziewczynę już masz?"),
        ("me", "nie ciociu"),
        ("them", "A pracę?"),
        ("me", "sprzedaje uzywane ubrania w internecie"),
        ("them", "Czyli nie."),
        ("me", "to jest sklep ciociu"),
        ("them", "Syn Krysi też tak zaczynał. Teraz siedzi."),
    ]),
    dict(name="VR16_inwestycja", title="Asystent AI", sub="czat", me="grey", size=36, gaps=[2.4, 1.6, 1.8, 1.8, 2.4], hold=4.0, msgs=[
        ("me", "jak wytlumaczyc mamie ze uzywana kurtka za 200 zl to inwestycja"),
        ("ai", "Powiedz jej, że vintage z czasem zyskuje na wartości."),
        ("me", "powiedzialem"),
        ("ai", "I co odpowiedziała?"),
        ("me", "ze ja z czasem trace"),
        ("ai", "Twoja mama ma bardzo mocne argumenty."),
        ("me", "i ze mam oddac klucze"),
    ]),
]

if __name__ == "__main__":
    for s in SPECS:
        if len(sys.argv) < 2 or sys.argv[1] in s["name"]:
            build(s)
