#!/usr/bin/env python3
"""YouTube 16:9: „Lalka w 3 minuty” (LekturyWminute). Ludziki odgrywają sceny w pionowym kadrze (silnik lektury.py),
kadr wklejony w środek 1920x1080; z lewej rozdział, z prawej notatka do zapisania, na dole pasek rozdziałów.
Użycie: lalka3.py [still t1 t2 ...]   (wymaga rolki/lektury/lalka3_voice.mp3 + _words.json)"""
import math, os, sys, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from anim import ease, font, find, words
import lektury as L
from lektury import person, note, label, heart, grad, caption, CX, YEL, WHITE, FLOOR_Y

OUT = "/home/user/Filmiki/rolki/yt_lektury"
VO = "/home/user/Filmiki/rolki/lektury/lalka3_voice.mp3"
YW, YH, FPS = 1920, 1080, 30
WOK, IZA, STA, WYS, RZE, GEI, OCH = (236, 236, 244), (255, 170, 205), (140, 200, 255), (255, 170, 90), (200, 220, 160), (180, 160, 255), (120, 220, 220)
GR = (170, 166, 200)

CHAPTERS = [  # (słowo-klucz, nth, tytuł, notatki)
    ("", 1, "Wstęp", ["fabuła", "postacie", "motywy", "tytuł"]),
    ("Autor", 1, "Autor i epoka", ["Bolesław Prus", "pozytywizm", "Warszawa 1878–1879", "druk w odcinkach w gazecie"]),
    ("Bohater", 1, "Wokulski", ["subiekt w winiarni", "powstanie styczniowe", "zesłanie na Syberię", "sklep po Minclu", "fortuna: wojna rosyjsko-turecka"]),
    ("teatrze", 1, "Izabela", ["Izabela Łęcka – arystokratka", "kamienica Łęckich", "dla niej: „kupiec”"]),
    ("Drugim", 1, "Rzecki", ["Ignacy Rzecki – stary subiekt", "„Pamiętnik starego subiekta”", "romantyk, wiara w Napoleonów"]),
    ("Paryzu", 1, "Paryż i Geist", ["Geist: metal lżejszy od powietrza", "nauka czy Izabela?"]),
    ("proces", 1, "Proces o lalkę", ["baronowa Krzeszowska", "Helena Stawska", "sąd uniewinnia Stawską"]),
    ("pomaga", 1, "Dobro wraca", ["furman Wysocki", "jego brat: dróżnik"]),
    ("pociagu", 1, "Pociąg", ["flirt ze Starskim po angielsku", "tory", "ratuje dróżnik Wysocki"]),
    ("Sklep", 2, "Zakończenie", ["sklep: Szlangbaum", "ruiny w Zasławiu", "Rzecki umiera", "zakończenie otwarte"]),
    ("zapamietaj", 1, "Na maturę", ["romantyk + pozytywista", "3 pokolenia idealistów", "tytuł: Izabela, proces, ludzie-lalki"]),
    ("Zapisz", 1, "Następna lektura", ["Zapisz", "Obserwuj", "Następna: Zbrodnia i kara"]),
]


def build(ws):
    bg = grad()
    K = lambda w, n=1, dflt=None: find(ws, w, n, dflt)
    ch_t = []
    last = 0.0
    for kw, n, title, notes in CHAPTERS:
        a = K(kw, n, None) if kw else 0.0
        a = a if a is not None else last + 5
        ch_t.append(a)
        last = a
    T = {}
    for k in ["odcinkach", "Akcja", "Zaczynal", "Walczyl", "zeslany", "ozenil", "Majatek", "kupuje", "Izabela", "Napoleonow",
              "waha", "uniewinnia", "bratu", "Zalamany", "Ratuje", "Zaslawiu", "Rzecki", "otwarte", "pierwsze", "drugie", "trzecie"]:
        T[k] = K(k, 1, None)
    T["Izabela2"] = K("Izabela", 2, None)
    T["Rzecki2"] = K("Rzecki", 2, None)

    def at(k, t):
        return T.get(k) is not None and t >= T[k]

    def chap(t):
        i = 0
        for j, a in enumerate(ch_t):
            if t >= a - 0.05:
                i = j
        return i

    def vertical(t):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        i = chap(t)
        t0 = ch_t[i]
        d.text((CX, 330), "LALKA · Bolesław Prus", font=font(34, True), fill=GR, anchor="mm")
        if i == 0:
            L.hook_card(d, t, "LALKA", "w 3 minuty")
            note(d, "wszystko na maturę", 680, 46, (200, 200, 220))
            person(d, 300, t, "WOKULSKI", WOK)
            person(d, 620, t, "IZABELA", IZA, ncol=IZA)
        elif i == 1:
            if not at("Akcja", t):
                note(d, "Bolesław Prus · pozytywizm", 500, 50)
                d.rectangle([180, 640, 740, 1180], fill=(236, 230, 210))
                d.text((460, 700), "KURIER", font=font(64), fill=(40, 36, 30), anchor="mm")
                for y in range(780, 1160, 40):
                    d.line([(220, y), (700, y)], fill=(150, 140, 120), width=8)
            else:
                note(d, "Warszawa, 1878–1879", 500, 52)
                for bx, bh in [(70, 260), (180, 360), (300, 220), (640, 300), (760, 400)]:
                    d.rectangle([bx, FLOOR_Y - bh, bx + 95, FLOOR_Y], fill=(40, 38, 60))
                    for yy in range(FLOOR_Y - bh + 30, FLOOR_Y - 30, 50):
                        d.rectangle([bx + 20, yy, bx + 36, yy + 22], fill=(240, 200, 100))
                        d.rectangle([bx + 58, yy, bx + 74, yy + 22], fill=(240, 200, 100))
        elif i == 2:
            if at("Majatek", t):
                note(d, "fortuna: dostawy dla wojska (wojna rosyjsko-turecka)", 500, 42)
                person(d, 260, t, "WOKULSKI", WOK, pose=dict(ra=-2.4, la=2.4))
                n = int(min(12, (t - T["Majatek"]) * 6))
                for k in range(n):
                    cx, cy = 620 + (k % 3) * 70 - 70, 1220 - (k // 3) * 60
                    d.rectangle([cx - 30, cy - 26, cx + 30, cy + 26], fill=(160, 110, 60), outline=(90, 60, 30), width=4)
            elif at("ozenil", t):
                note(d, "żona: wdowa po kupcu Minclu → sklep", 500, 44)
                d.rectangle([560, 760, 860, FLOOR_Y], fill=(70, 64, 96))
                d.rectangle([580, 780, 840, 850], fill=(30, 28, 44))
                d.text((710, 815), "SKLEP", font=font(44), fill=YEL, anchor="mm")
                person(d, 300, t, "WOKULSKI", WOK)
            elif at("zeslany", t):
                note(d, "zesłanie na Syberię", 500, 50, (180, 220, 255))
                for k in range(40):
                    x = (k * 97 + 30) % 800 + 70
                    y = (k * 151 + t * 160) % 760 + 560
                    d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(230, 240, 255))
                person(d, CX, t, "WOKULSKI", WOK, pose=dict(torso=0.15))
            elif at("Walczyl", t):
                note(d, "powstanie styczniowe (1863)", 500, 50)
                person(d, CX - 40, t, "WOKULSKI", WOK, pose=dict(ra=-2.6, la=0.6), walk=True)
                d.line([(CX + 60, 700), (CX + 60, 560)], fill=(200, 200, 210), width=8)
                d.rectangle([CX + 64, 560, CX + 190, 610], fill=(240, 240, 248))
                d.rectangle([CX + 64, 610, CX + 190, 660], fill=(220, 50, 60))
            elif at("Zaczynal", t):
                note(d, "subiekt w winiarni, nocami nauka", 500, 46)
                person(d, CX, t, "WOKULSKI", WOK, pose=dict(ra=-1.6))
                d.rectangle([CX - 270, 760, CX - 130, 776], fill=(200, 200, 210))
                d.rectangle([CX + 120, 1180, CX + 260, 1230], fill=(120, 80, 60))
                d.rectangle([CX + 130, 1140, CX + 250, 1180], fill=(80, 110, 160))
            else:
                note(d, "Stanisław Wokulski, kupiec", 500, 50)
                person(d, CX, t, "WOKULSKI", WOK)
        elif i == 3:
            if at("Izabela", t) and T["Izabela"] > t0 + 2:
                note(d, "dla Izabeli to tylko „kupiec”", 500, 48, IZA)
                person(d, 280, t, "WOKULSKI", WOK, pose=dict(ra=-1.3))
                person(d, 640, t, "IZABELA", IZA, ncol=IZA, pose=dict(torso=-0.1))
                d.rounded_rectangle([520, 600, 840, 690], radius=30, fill=(250, 250, 252))
                d.text((680, 645), "kupiec…", font=font(46), fill=(40, 30, 40), anchor="mm")
            elif at("kupuje", t):
                note(d, "kupuje kamienicę Łęckich, wchodzi do salonów", 500, 42)
                d.rectangle([560, 720, 840, FLOOR_Y], fill=(70, 64, 96))
                d.polygon([(545, 720), (700, 640), (855, 720)], fill=(90, 80, 120))
                for yy in (770, 880, 990, 1100):
                    for xx in (590, 670, 750):
                        d.rectangle([xx, yy, xx + 50, yy + 60], fill=(240, 200, 100))
                person(d, 260, t, "WOKULSKI", WOK, pose=dict(ra=-1.3))
            else:
                note(d, "w teatrze: Izabela Łęcka", 500, 50, IZA)
                d.rectangle([60, 560, 860, 620], fill=(150, 30, 50))
                d.polygon([(60, 620), (200, 620), (60, 1250)], fill=(150, 30, 50))
                d.polygon([(860, 620), (720, 620), (860, 1250)], fill=(150, 30, 50))
                person(d, 300, t, "WOKULSKI", WOK)
                person(d, 620, t, "IZABELA ŁĘCKA", IZA, ncol=IZA)
                heart(d, 460 + 6 * math.sin(t * 8), 860, 40)
        elif i == 4:
            note(d, "Ignacy Rzecki: „Pamiętnik starego subiekta”", 500, 42, RZE)
            person(d, 330, t, "RZECKI", RZE, ncol=RZE, pose=dict(ra=-1.2, rae=0.6))
            d.rectangle([420, 860, 520, 940], fill=(240, 236, 224))
            if at("Napoleonow", t):
                d.polygon([(560, 760), (840, 760), (700, 640)], fill=(30, 30, 40))
                d.ellipse([680, 690, 720, 730], fill=(220, 50, 60))
                label(d, 700, 820, "NAPOLEON", (230, 230, 240), 32)
        elif i == 5:
            note(d, "Paryż: wynalazca Geist", 500, 50, GEI)
            label(d, 700, 600, "PARYŻ", YEL, 40)
            person(d, 280, t, "WOKULSKI", WOK)
            person(d, 640, t, "GEIST", GEI, ncol=GEI, pose=dict(ra=-2.5))
            y = 760 + 30 * math.sin(t * 2)
            d.rectangle([700, y - 30, 760, y + 30], fill=(210, 220, 240), outline=(255, 255, 255), width=4)
            if at("waha", t):
                label(d, 160, 1180, "NAUKA?", GEI, 36)
                heart(d, 440, 640, 36)
                label(d, 440, 720, "IZABELA?", IZA, 36)
        elif i == 6:
            note(d, "proces o lalkę", 500, 52, YEL)
            d.rectangle([330, 640, 590, 760], fill=(110, 80, 60))
            label(d, 460, 600, "SĄD", WHITE, 34)
            person(d, 200, t, "KRZESZOWSKA", (200, 160, 220), ncol=(200, 160, 220), pose=dict(ra=-1.6))
            person(d, 720, t, "STAWSKA", (255, 210, 170), ncol=(255, 210, 170))
            d.ellipse([440, 1120, 480, 1160], fill=(255, 220, 200))
            d.polygon([(430, 1160), (490, 1160), (500, 1230), (420, 1230)], fill=(230, 120, 160))
            if at("uniewinnia", t):
                d.text((460, 920), "UNIEWINNIONA", font=font(56), fill=(90, 210, 130), anchor="mm", stroke_width=4, stroke_fill=(10, 10, 16))
        elif i == 7:
            note(d, "Wokulski pomaga Wysockiemu", 500, 48, WYS)
            person(d, 260, t, "WOKULSKI", WOK, pose=dict(ra=-1.4))
            person(d, 560, t, "WYSOCKI · furman", WYS, ncol=WYS, pose=dict(la=1.4))
            d.text((410, 760), "$", font=font(70), fill=YEL, anchor="mm")
            if at("bratu", t):
                person(d, 780, t, "BRAT · dróżnik", (255, 200, 140), ncol=(255, 200, 140), s=0.85)
        elif i == 8:
            if at("Ratuje", t):
                note(d, "ratuje go dróżnik Wysocki", 500, 48, WYS)
                L_rails(d)
                k = ease((t - T["Ratuje"]) / 0.8)
                person(d, 380 - 60 * k, t, "WOKULSKI", WOK, pose=dict(torso=math.pi / 2 * (1 - k), la=1.0))
                person(d, 720 - 120 * k, t, "WYSOCKI", WYS, ncol=WYS, pose=dict(la=1.5, ra=1.2), walk=k < 1)
            elif at("Zalamany", t):
                note(d, "załamany kładzie się na torach", 500, 46)
                L_rails(d)
                person(d, 560, t, "", WOK, pose=dict(torso=math.pi / 2, la=1.4, ra=1.6, ll=1.5, rl=1.7), y=1150)
                label(d, 420, 1060, "WOKULSKI", YEL, 30)
            else:
                note(d, "pociąg do Krakowa: flirt po angielsku", 500, 44)
                for k in range(8):
                    x = (k * 140 - t * 400) % 1000 - 60
                    d.line([(x, 600), (x - 60, 600)], fill=(80, 76, 110), width=6)
                d.rounded_rectangle([60, 660, 860, 1240], radius=40, fill=(56, 52, 84))
                person(d, 230, t, "WOKULSKI", WOK, pose=dict(torso=-0.15))
                person(d, 560, t, "IZABELA", IZA, ncol=IZA)
                person(d, 740, t, "STARSKI", STA, ncol=STA, pose=dict(la=0.9))
                for k, (bx, by) in enumerate([(560, 640), (740, 600)]):
                    if int(t * 2 + k) % 2 == 0:
                        d.rounded_rectangle([bx - 60, by - 40, bx + 60, by + 30], radius=20, fill=(255, 255, 255))
                        d.text((bx, by - 5), "EN", font=font(40), fill=(30, 30, 40), anchor="mm")
        elif i == 9:
            if at("Rzecki2", t):
                note(d, "Rzecki umiera · zakończenie otwarte", 500, 44)
                d.rectangle([440, 980, 480, 1200], fill=(240, 236, 224))
                fl = 6 * math.sin(t * 9)
                d.polygon([(460, 900 + fl), (440, 980), (480, 980)], fill=(255, 190, 60))
                d.text((700, 900), "?", font=font(200), fill=YEL, anchor="mm")
            elif at("Zaslawiu", t):
                note(d, "Zasław: ruiny zamku wylatują w powietrze", 500, 42)
                k = (t - T["Zaslawiu"]) * 2
                for (x0, h) in [(150, 300), (300, 220), (520, 340), (690, 180)]:
                    d.rectangle([x0, FLOOR_Y - h, x0 + 110, FLOOR_Y], fill=(90, 86, 104))
                for j, c in enumerate([(255, 220, 90), (255, 150, 60), (235, 70, 60)]):
                    rr = min(330, 60 + 120 * k * (1 - j * 0.2))
                    d.ellipse([CX - rr, 940 - rr, CX + rr, 940 + rr], fill=c)
            else:
                note(d, "sklep przejmuje Szlangbaum, Wokulski znika", 500, 44)
                d.rectangle([520, 760, 860, FLOOR_Y], fill=(70, 64, 96))
                d.rectangle([540, 780, 840, 850], fill=(30, 28, 44))
                d.text((690, 815), "SZLANGBAUM", font=font(38), fill=YEL, anchor="mm")
                k = ease((t - t0) / 1.5)
                person(d, 300 - 260 * k, t, "WOKULSKI", WOK, walk=True)
        elif i == 10:
            d.rounded_rectangle([70, 520, 850, 1260], radius=40, fill=(34, 30, 52), outline=YEL, width=6)
            d.text((CX, 600), "NA MATURĘ:", font=font(52), fill=YEL, anchor="mm")
            if at("trzecie", t):
                note(d, "3. TYTUŁ", 720, 60)
                note(d, "Izabela – piękna lalka", 830, 44, IZA)
                note(d, "proces o lalkę", 900, 44, (200, 200, 220))
                note(d, "ludzie grają role jak lalki", 970, 44, (200, 200, 220))
                for k, x in enumerate((300, 460, 620)):
                    d.line([(x, 1060), (x, 1110)], fill=(200, 200, 210), width=3)
                    person(d, x, t + k, "", (200, 200, 215), s=0.35, y=1215, pose=dict(la=1.6, ra=-1.6))
            elif at("drugie", t):
                note(d, "2. TRZY POKOLENIA IDEALISTÓW", 720, 48)
                for k, (x, n, c, w) in enumerate([(220, "RZECKI", RZE, "polityka"), (460, "WOKULSKI", WOK, "miłość i praca"), (700, "OCHOCKI", OCH, "nauka")]):
                    person(d, x, t, n, c, ncol=c, s=0.5, y=1080)
                    label(d, x, 1200, w, c, 28)
            elif at("pierwsze", t):
                note(d, "1. Wokulski =", 760, 60)
                note(d, "romantyk + pozytywista", 860, 56, YEL)
        else:
            L.end_cards(d, t, "cta", "", "")
            note(d, "Następna: Zbrodnia i kara", 1100, 50, YEL)
        caption(img, ws, t)
        return img, i

    tl = ch_t

    RBG = grad().crop((990, 260, 1080, 1340)).resize((840, 1080))

    def frame(t):
        # PEŁNY EKRAN 16:9: scena 1080x1080 z lewej (bez skalowania), prawa kolumna: tytuł, rozdział, notatka, napisy
        v, i = vertical(t)
        out = Image.new("RGB", (YW, YH), (14, 13, 22))
        out.paste(v.crop((0, 260, 1080, 1340)), (0, 0))
        out.paste(RBG, (1080, 0))
        d = ImageDraw.Draw(out)
        X = 1120
        tt = "LALKA W 3 MINUTY"
        d.rounded_rectangle([X, 50, X + d.textlength(tt, font=font(34, True)) + 32, 104], radius=10, fill=YEL)
        d.text((X + 16, 58), tt, font=font(34, True), fill=(14, 12, 22))
        title = CHAPTERS[i][2]
        d.text((X, 150), f"ROZDZIAŁ {i + 1}/{len(CHAPTERS)}", font=font(38, True), fill=GR)
        f = 88
        while d.textlength(title, font=font(f, True)) > 760 and f > 40:
            f -= 4
        d.text((X, 200), title, font=font(f, True), fill=YEL, stroke_width=4, stroke_fill=(10, 10, 16))
        d.rounded_rectangle([X, 330, 1880, 770], radius=28, fill=(34, 30, 52), outline=YEL, width=5)
        d.text((X + 30, 352), "NOTATKA NA MATURĘ", font=font(36, True), fill=YEL)
        notes = CHAPTERS[i][3]
        step = 330 / max(4, len(notes))
        for k, n in enumerate(notes):
            ff = 38
            while d.textlength("• " + n, font=font(ff)) > 690 and ff > 24:
                ff -= 2
            d.text((X + 30, 420 + k * step), "• " + n, font=font(ff), fill=WHITE)
        cap = v.crop((10, 1335, 910, 1465)).resize((760, 110), Image.LANCZOS)
        d.rectangle([X, 810, X + 780, 940], fill=(24, 22, 42), outline=YEL, width=4)
        out.paste(cap, (X + 10, 820))
        # pasek rozdziałów na całą szerokość
        total = tl[-1] + 6
        for k, a in enumerate(tl):
            b = tl[k + 1] if k + 1 < len(tl) else total
            x0, x1 = 1920 * a / total, 1920 * b / total - 4
            col = YEL if k < i else ((255, 236, 160) if k == i else (60, 56, 84))
            d.rectangle([x0, 1066, x1, 1080], fill=col)
            if k == i:
                p = max(0.0, min(1, (t - a) / max(0.1, b - a)))
                d.rectangle([x0, 1066, x0 + (x1 - x0) * p, 1080], fill=YEL)
        return out
    return frame


def L_rails(d):
    d.line([(60, 1150), (860, 1150)], fill=(150, 150, 170), width=10)
    d.line([(60, 1210), (860, 1210)], fill=(150, 150, 170), width=10)
    for x in range(80, 860, 70):
        d.rectangle([x, 1140, x + 26, 1222], fill=(110, 80, 50))


if __name__ == "__main__":
    ws = words(VO)
    dur = ws[-1][2] + 0.6
    frame = build(ws)
    if len(sys.argv) > 1 and sys.argv[1] == "still":
        ts = [float(x) for x in sys.argv[2:]]
        sheet = Image.new("RGB", (480 * 4, 270 * ((len(ts) + 3) // 4)))
        for k, t in enumerate(ts):
            sheet.paste(frame(t).resize((480, 270)), (480 * (k % 4), 270 * (k // 4)))
        sheet.save("/tmp/claude-0/-home-user-Filmiki/62fa47c8-e52f-5625-8e1f-5cbe8459c56b/scratchpad/l3.png")
        print("dur", dur)
        sys.exit()
    raw = f"{OUT}/lalka3_raw.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{YW}x{YH}", "-r", str(FPS),
                           "-i", "-", "-i", VO, "-af", "apad", "-t", f"{dur:.2f}", "-c:v", "libx264", "-preset", "medium", "-crf", "21",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", raw], stdin=subprocess.PIPE)
    for fi in range(int(dur * FPS)):
        ff.stdin.write(frame(fi / FPS).tobytes())
    ff.stdin.close()
    ff.wait()
    mixed = f"{OUT}/lalka3_mix.mp4"
    subprocess.run(["bash", os.path.join(os.path.dirname(__file__), "mix_music.sh"), raw,
                    "/home/user/Filmiki/rolki/muzyka/phonk_glodsukcesu.mp3", mixed, "-19"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mixed, "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/YT_lalka_3min_full.mp4"], check=True)
    os.remove(raw)
    os.remove(mixed)
    print("ok", dur)
