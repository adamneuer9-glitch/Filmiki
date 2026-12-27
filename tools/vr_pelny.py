#!/usr/bin/env python3
"""Krotkie memy na caly ekran (uklad z amerykanskich hitow o vintage: 3-5 s, jedno zdanie, mina w pierwszej klatce).
Napis: biale pole z czarnym tekstem jak w edytorze TikToka, w strefie bezpiecznej. Dzwiek: tylko mowa z klipu.
Uzycie: python3 tools/vr_pelny.py [VR385]"""
import os, sys, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = R + "/rolki/vintageroom/klipy/"; O = R + "/rolki/vintageroom/"
F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 57); EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
CX = 485
# nazwa, klip, poczatek dzwieku, poczatek obrazu, koniec, napis, y napisu, dodatkowy filtr
J = [
 ("VR385_trzy_rzeczy_na_vinted", "kr_wlaczam_telewizor_i_tak_mozna_pracowac", 6.8, 7.16, 10.08, ["Ja, gdy sprzedam", "3 rzeczy na Vinted 💅"], 250, ""),
 ("VR386_w_lumpie_przed_kumplem", "pns_nie_chwale_sie_mam_talent", 12.32, 12.32, 15.2, ["Ja, gdy w lumpie znajdę", "coś przed kumplem 😎"], 1130, ""),
 ("VR387_pierwszy_ralph", "pns_mnie_znaja_wszyscy", 0, 0, 4.35, ["Ja w pierwszym swetrze", "Ralph Lauren 🐎"], 1130, "delogo=x=120:y=150:w=350:h=44,"),
 ("VR430_wyplata_na_kurtke", "tvn_udawaj_ze_to_czesc_planu", 0, 0, 6.12, ["Cała wypłata poszła", "na jedną kurtkę 🧥"], 1080, "crop=400:711:93:140,"),
 ("VR431_w_kazdym_zwiazku", "eska_kto_wydaje_na_glupoty_lubie_zakupy", 0, 0, 6.0, ["W każdym związku 💸"], 1318, ""),
 ("VR432_ona_nic_nie_chce", "wieniawa_bizuteria_ubrania_torebki", 0, 0, 7.4, ["Ona: nic nie chcę 🙄"], 1306, ""),
 ("VR433_tata_milionerzy", "fame_nie_ma_metra", 0, 0, 12.3, ["Tata: ja bym wygrał", "Milionerów 📺"], 262, ""),
 ("VR434_skad_ta_kurtka", "szachta_nie_bede_sie_tlumaczyl", 0, 0, 8.8, ["Ona: znowu nowa", "kurtka w szafie? 😤"], 1210, ""),
]
# y adresu strony, gdy domyslne 1420 nachodzi na napisy z klipu
URL_Y = {"VR430": 1302, "VR431": 1442, "VR433": 480}
def cap(lines, y, path, uy=1420):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); lh = 86
    def parts(t): return (t[:-1].rstrip(), t[-1]) if ord(t[-1]) > 0x2600 else (t, "")
    W = [d.textlength(parts(t)[0], font=F) + (76 if parts(t)[1] else 0) for t in lines]
    for i, w in enumerate(W):
        assert w <= 750 - 48, (lines[i], w); d.rounded_rectangle((CX - w/2 - 26, y + i*lh, CX + w/2 + 26, y + (i+1)*lh + 6), 18, fill="white")
    for i, (t, w) in enumerate(zip(lines, W)):
        a, e = parts(t); d.text((CX - w/2, y + i*lh + lh/2 + 3), a, font=F, fill="black", anchor="lm")
        if e:
            g = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(g).text((0, 0), e, font=EMO, embedded_color=True)
            g = g.crop(g.getbbox()).resize((62, 62), Image.LANCZOS); im.alpha_composite(g, (int(CX + w/2 - 62), y + i*lh + 15))
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 36)
    d.text((CX, uy), "vintageroom.pl", font=f, fill="white", anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 170)); im.save(path)
for n, src, a0, v0, end, lines, y, extra in J:
    if len(sys.argv) > 1 and sys.argv[1] not in n: continue
    c = tempfile.mktemp(suffix=".png"); cap(lines, y, c, URL_Y.get(n[:5], 1420)); hold, tot = v0 - a0, end - a0 + 0.5
    fc = (f"[0:v]trim={v0}:{end},setpts=PTS-STARTPTS,{extra}tpad=start_mode=clone:start_duration={hold:.2f}:stop_mode=clone:stop_duration=0.6,"
          f"scale=1080:1920:flags=lanczos,setsar=1,fps=30[v];[v][1:v]overlay=0:0[o];[0:a]atrim={a0}:{end},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,loudnorm=I=-15:TP=-1.5,aresample=44100,apad=pad_dur=0.6[a]")
    out = O + n + ".mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", K + src + ".mp4", "-loop", "1", "-i", c, "-filter_complex", fc, "-map", "[o]", "-map", "[a]", "-t", f"{tot:.2f}",
        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True, stdin=subprocess.DEVNULL); print(out, round(tot, 2))
