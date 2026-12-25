#!/usr/bin/env python3
"""Polskie wersje amerykanskich hitow (rozbior w rolki/vintageroom/RESEARCH_usa.md): jedno zdanie + polska reakcja, 3-6 s.
Uzycie: python3 tools/vr_usa.py [VR388]"""
import os, sys, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = R + "/rolki/vintageroom/klipy/"; O = R + "/rolki/vintageroom/"
FP = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109); CX = 485
# nazwa, klip, wycinki [(od, do[, x kadru 608 px])], filtr zrodla, y0 (None = caly ekran, liczba = klip na cala szerokosc od y0), napis, y napisu, y podpisu
J = [
 ("VR388_szybko_w_lumpie", "ksiazulo_niedobry", [(0.65, 5.08)], "", None, ["Jak szybko wiem, czy", "w lumpie jest coś dla mnie 👀"], 1130, 1420),
 ("VR389_kurtka_trenera", "stolarski_chce_zolnierzy", [(0, 3.55)], "", None, ["Ja, gdy jest -5 i wyciągam", "kurtkę trenera 🥶"], 1075, 1440),
 ("VR390_konto_po_zakupach", "zalecki_byl_lepszy_i_tyle", [(0.95, 2.45), (6.2, 8.25)], "", None, ["Ja sprawdzam konto po", "„tylko popatrzę” 💸"], 1180, 1420),
 ("VR391_kumpel_robi_zdjecie", "kr_na_zywo_wyglada_pani_lepiej", [(0, 4.4)], "crop=576:628:0:0,", 440, ["Kumpel robi mi zdjęcie.", "Też kumpel: 📸"], 250, 1400),
 ("VR392_na_co_idzie_wyplata", "prime_milion_chipsy", [(2.35, 7.85)], "", None, ["Dziewczyna: nie kupujesz", "kosmetyków, to na co", "ci idzie wypłata? Ja:"], 1090, 1420),
 ("VR393_trzecia_paczka", "ddtvn_ide_po_prostu_na_masaz", [(0, 6.2)], "", None, ["Mój tata na widok trzeciej", "paczki w tym tygodniu 📦"], 870, 1400),
 ("VR394_zaplac_za_30_dni", "marcon_czy_cos_brales", [(4.2, 5.2, 700), (9.2, 10.3, 640), (10.6, 11.75, 150)], "", None, ["Wybrałem „zapłać za 30 dni”.", "Minęło 30 dni. Ja: 💳"], 1130, 1420),
 ("VR395_idziemy_juz", "margareta_no_bla_bla", [(10.35, 13.3)], "delogo=x=45:y=150:w=630:h=135,", None, ["Kumpel po 10 minutach", "w lumpie: idziemy już? Ja:"], 250, 1420),
 ("VR396_gdzie_wyplata", "strzala_obraczka_zaginela", [(2.8, 9.25)], "crop=653:816:110:0,", 440, ["– Gdzie się podziała", "twoja wypłata? 💸"], 250, 1420),
 ("VR397_pol_szafy", "ddtvn_kto_to_bedzie_sprzatal", [(3.3, 7.45)], "delogo=x=55:y=362:w=475:h=94,", 330, ["Przymierzyłem pół szafy", "i wyszedłem. Mama: 👕"], 1008, 1420),
 ("VR398_babcia_w_kurtce", "ddtvn_jak_tam_tygrysico_elegantko", [(4.7, 8.28)], "", None, ["Babcia pierwszy raz", "w mojej kurtce. Ja: 🐯"], 1130, 1420),
]
def cap(lines, y, ym, path):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); lh = 86
    parts = lambda t: (t[:-1].rstrip(), t[-1]) if ord(t[-1]) > 0x2600 else (t, "")
    for size in range(57, 45, -1):
        F = ImageFont.truetype(FP, size); W = [d.textlength(parts(t)[0], font=F) + (76 if parts(t)[1] else 0) for t in lines]
        if max(W) <= 702: break
    else: raise SystemExit(f"za dlugie: {lines}")
    for i, w in enumerate(W): d.rounded_rectangle((CX - w/2 - 26, y + i*lh, CX + w/2 + 26, y + (i+1)*lh + 6), 18, fill="white")
    for i, (t, w) in enumerate(zip(lines, W)):
        a, e = parts(t); d.text((CX - w/2, y + i*lh + lh/2 + 3), a, font=F, fill="black", anchor="lm")
        if e:
            g = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(g).text((0, 0), e, font=EMO, embedded_color=True)
            g = g.crop(g.getbbox()); k = 62/max(g.size); g = g.resize((int(g.width*k), int(g.height*k)), Image.LANCZOS); im.alpha_composite(g, (int(CX + w/2 - 62), int(y + i*lh + 46 - g.height/2)))
    d.text((CX, ym), "vintageroom.pl", font=ImageFont.truetype(FP, 36), fill="white", anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 170)); im.save(path)
for n, src, segs, pre, y0, lines, y, ym in J:
    if len(sys.argv) > 1 and sys.argv[1] not in n: continue
    c = tempfile.mktemp(suffix=".png"); cap(lines, y, ym, c); N = len(segs); cx = [f"crop=608:1080:{g[2]}:0," if len(g) > 2 else "" for g in segs]; segs = [g[:2] for g in segs]; tot = sum(b - a for a, b in segs) + 0.4
    f = "".join(f"[0:v]trim={a}:{b},{cx[i]}setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.03:.2f}:d=0.03[a{i}];" for i, (a, b) in enumerate(segs))
    f += "".join(f"[v{i}][a{i}]" for i in range(N)) + f"concat=n={N}:v=1:a=1[vc][ac];[vc]{pre}setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=0.6"
    if y0 is None: f += ",scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920[v];"
    else: f += f",split[p][q];[p]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:3,eq=brightness=-0.15[bg];[q]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:{y0}[v];"
    f += "[v][1:v]overlay=0:0[o];[ac]loudnorm=I=-15:TP=-1.5,aresample=44100,apad=pad_dur=0.6[a]"
    out = O + n + ".mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", K + src + ".mp4", "-loop", "1", "-i", c, "-filter_complex", f, "-map", "[o]", "-map", "[a]", "-t", f"{tot:.2f}",
        "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True, stdin=subprocess.DEVNULL); print(n, round(tot, 2))
