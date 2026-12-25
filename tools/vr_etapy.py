#!/usr/bin/env python3
"""Dluzsze rolki (13-21 s): jedna historia w 4 etapach, kazdy etap to polska reakcja z klipu. Naglowek stoi caly czas.
Uzycie: python3 tools/vr_etapy.py [VR399]"""
import os, sys, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = R + "/rolki/vintageroom/klipy/"; O = R + "/rolki/vintageroom/"
FP = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109); CX = 485
# scena: klip, [(od, do[, x kadru])], filtr zrodla, y0 (None = caly ekran), y napisu
C = {
 "lump": ("ksiazulo_niedobry", [(0.65, 5.08)], "", None, 1130),
 "kumpel": ("margareta_no_bla_bla", [(10.35, 13.2)], "delogo=x=45:y=150:w=630:h=135,", None, 1130),
 "talent": ("pns_nie_chwale_sie_mam_talent", [(12.32, 15.2)], "", None, 1130),
 "konto": ("zalecki_byl_lepszy_i_tyle", [(0.95, 2.45), (6.2, 8.25)], "", None, 1180),
 "gwiazda": ("pns_mnie_znaja_wszyscy", [(0, 4.35)], "delogo=x=120:y=150:w=350:h=44,", None, 1130),
 "zdjecie": ("kr_na_zywo_wyglada_pani_lepiej", [(0, 4.4)], "crop=576:628:0:0,", 430, 1290),
 "chipsy": ("prime_milion_chipsy", [(2.35, 7.85)], "", None, 1090),
 "raty": ("marcon_czy_cos_brales", [(4.2, 5.2, 700), (9.2, 10.3, 640), (10.6, 11.75, 150)], "", None, 1130),
 "tata": ("ddtvn_ide_po_prostu_na_masaz", [(0, 6.2)], "delogo=x=425:y=492:w=60:h=42,", None, 870),
 "mama": ("ddtvn_kto_to_bedzie_sprzatal", [(3.3, 7.45)], "delogo=x=55:y=362:w=475:h=94,", 400, 1082),
 "babcia": ("ddtvn_jak_tam_tygrysico_elegantko", [(4.7, 8.28)], "", None, 1130),
 "wyplata": ("strzala_obraczka_zaginela", [(2.8, 9.25)], "crop=653:816:110:0,", 430, 1290),
 "nie": ("sadownik_przytulas_nie", [(2.6, 5.1)], "", None, 1130),
 "shopping": ("burnat_lubie_shopping_all_the_time", [(0.75, 2.95), (4.65, 5.95)], "", 400, 1200),
 "pytanie": ("szachta_ciezkie_pytanie", [(0, 3.15)], "crop=520:300:100:0,", 440, 1090),
 "praca": ("jablczynska_praca_ktora_przynosi_kase", [(5.95, 9.95)], "", None, 1130),
 "torebki": ("wieniawa_bizuteria_ubrania_torebki", [(3.4, 4.3), (5.1, 7.35)], "", None, 1130),
 "24tys": ("doda_rachunek_24_tysiace", [(5.75, 8.3)], "", None, 1190),
 "pudla": ("wisniewski_mieszkamy_w_pudlach", [(3.95, 5.95)], "", 300, 1250),
 "okurde": ("przybysz_ile_kosztowal_dom_o_kurde", [(4.65, 6.0)], "", None, 1130),
 "kwota": ("skolim_taka_ktorej_nie_posiadam", [(0, 4.2)], "", 400, 1200),
 "odpowiedz": ("wisniewski_narazasz_sie_na_odpowiedz", [(0.45, 6.1)], "", 300, 1250),
 "uwazac": ("lubik_musze_uwazac_co_powiem", [(1.35, 4.2)], "", None, 960),
 "przystojny": ("wojewodzki_bylem_brzydki_teraz_przystojny", [(9.85, 13.35)], "", None, 1130),
}
J = [
 ("VR399_lumpeks_po_swietach", "Lumpeks po świętach:", [("lump", ["1. Szukam czegoś dla siebie"]), ("kumpel", ["2. Kumpel: idziemy już?"]), ("talent", ["3. Znajduję coś przed nim 😎"]), ("konto", ["4. Sprawdzam konto 💸"])]),
 ("VR400_nowa_kurtka", "Nowa kurtka na zimę:", [("gwiazda", ["1. Pierwszy raz na mieście"]), ("zdjecie", ["2. Kumpel robi mi zdjęcie 📸"]), ("chipsy", ["3. Dziewczyna: na co ci", "poszła cała wypłata?"]), ("raty", ["4. Minęło „zapłać za 30 dni” 💳"])]),
 ("VR401_paczki_rodzina", "Paczki po świętach:", [("tata", ["1. Tata widzi trzecią", "w tym tygodniu 📦"]), ("mama", ["2. Mama widzi mój pokój", "po przymierzaniu 👕"]), ("babcia", ["3. Babcia w mojej kurtce 🐯"]), ("wyplata", ["4. – Gdzie twoja wypłata? 💸"])]),
 ("VR402_nic_nie_kupuje", "Po świętach nic nie kupuję:", [("nie", ["Dzień 1: kusi cię coś?"]), ("shopping", ["Dzień 2: widzę promocję 👀"]), ("pytanie", ["Dzień 3: mama pyta,", "co to za paczka 📦"]), ("praca", ["Dzień 4: sprawdzam konto 💸"])]),
 ("VR403_ona_na_zakupach", "Ona idzie na zakupy:", [("torebki", ["Ja: co chcesz kupić?"]), ("24tys", ["Ja: ile wydałaś? 💸"]), ("pudla", ["Ja: i gdzie to schowasz?"]), ("okurde", ["Ona: a teraz idziemy", "po buty 👠"])]),
 ("VR404_droga_kurtka", "Kupuję nową kurtkę:", [("kwota", ["1. Ustalam budżet 💰"]), ("odpowiedz", ["2. Mama: po co ci trzecia?"]), ("uwazac", ["3. Dziewczyna: ładniejsza", "ode mnie?"]), ("przystojny", ["4. Ja w lustrze 😎"])]),
]
def box(d, im, lines, y, top, fg, bg):
    lh = 86; parts = lambda t: (t[:-1].rstrip(), t[-1]) if ord(t[-1]) > 0x2600 else (t, "")
    for size in range(top, 43, -1):
        F = ImageFont.truetype(FP, size); W = [d.textlength(parts(t)[0], font=F) + (76 if parts(t)[1] else 0) for t in lines]
        if max(W) <= 702: break
    else: raise SystemExit(f"za dlugie: {lines}")
    for i, w in enumerate(W): d.rounded_rectangle((CX - w/2 - 26, y + i*lh, CX + w/2 + 26, y + (i+1)*lh + 6), 18, fill=bg)
    for i, (t, w) in enumerate(zip(lines, W)):
        a, e = parts(t); d.text((CX - w/2, y + i*lh + lh/2 + 3), a, font=F, fill=fg, anchor="lm")
        if e:
            g = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(g).text((0, 0), e, font=EMO, embedded_color=True)
            g = g.crop(g.getbbox()); k = 62/max(g.size); g = g.resize((int(g.width*k), int(g.height*k)), Image.LANCZOS); im.alpha_composite(g, (int(CX + w/2 - 62), int(y + i*lh + 46 - g.height/2)))
def scene(head, key, lines, out):
    src, segs, pre, y0, y = C[key]; im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    box(d, im, [head], y - 92 if y0 is None else 250, 57, "white", "#c4161c"); box(d, im, lines, y, 57, "black", "white")
    d.text((CX, 1430), "vintageroom.pl", font=ImageFont.truetype(FP, 36), fill="white", anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 170))
    c = out + ".png"; im.save(c); N = len(segs); tot = sum(g[1] - g[0] for g in segs) + 0.12
    f = "".join(f"[0:v]trim={g[0]}:{g[1]},{f'crop=608:1080:{g[2]}:0,' if len(g) > 2 else ''}setpts=PTS-STARTPTS[v{i}];[0:a]atrim={g[0]}:{g[1]},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={g[1]-g[0]-0.03:.2f}:d=0.03[a{i}];" for i, g in enumerate(segs))
    f += "".join(f"[v{i}][a{i}]" for i in range(N)) + f"concat=n={N}:v=1:a=1[vc][ac];[vc]{pre}setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=0.5"
    if y0 is None: f += ",scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920[v];"
    else: f += f",split[p][q];[p]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=108:192,boxblur=6:2,scale=1080:1920,eq=brightness=-0.15[bg];[q]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:{y0}[v];"
    f += "[v][1:v]overlay=0:0[o];[ac]loudnorm=I=-15:TP=-1.5,aresample=44100,aformat=channel_layouts=stereo,apad=pad_dur=0.5[a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", K + src + ".mp4", "-loop", "1", "-i", c, "-filter_complex", f, "-map", "[o]", "-map", "[a]", "-t", f"{tot:.2f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", out], check=True, stdin=subprocess.DEVNULL)
for n, head, sc in J:
    if len(sys.argv) > 1 and sys.argv[1] not in n: continue
    with tempfile.TemporaryDirectory() as T:
        P = [f"{T}/{i}.mkv" for i in range(len(sc))]
        with ThreadPoolExecutor(2) as ex: list(ex.map(lambda a: scene(head, a[1][0], a[1][1], P[a[0]]), enumerate(sc)))
        cmd = ["ffmpeg", "-v", "error", "-y"] + [x for p in P for x in ("-i", p)]
        fc = "".join(f"[{i}:v][{i}:a]" for i in range(len(P))) + f"concat=n={len(P)}:v=1:a=1[v][a]"
        subprocess.run(cmd + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", O + n + ".mp4"], check=True, stdin=subprocess.DEVNULL)
    print(n)
