#!/usr/bin/env python3
"""Polskie wersje hitow z USA: sytuacja (nagranie z Mixkit, licencja Stock Video Free) -> ciecie -> polska reakcja.
Napis jak w oryginalach: jedno zdanie, bialy tekst z czarna obwodka. Uzycie: python3 tools/vr_remake.py KATALOG_NA_STOCK [VR410]"""
import os, sys, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = R + "/rolki/vintageroom/klipy/"; O = R + "/rolki/vintageroom/"; ST = sys.argv[1]
FP = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109); CX = 485
# ujecie: (zrodlo, od, do, x kadru 9:16 w pikselach zrodla | None = kadr juz pionowy | "tlo" = na rozmytym tle, napis, y napisu)
A1, A2 = ["ja przez cały miesiąc", "w tej robocie:"], ["ja w dniu wypłaty:"]
B1, B2 = ["ja, gdy sprzedam", "3 rzeczy na Vinted:"], ["zarobek: jedna pizza 🍕"]
C1 = ["gdy jej paczka już przyszła,", "a moja dalej „w drodze”:"]
J = {
 "VR410_dzien_wyplaty": [("s25575", 6.6, 9.4, 520, A1, 1130)] + [("gogglebox_ja_mam_pieniadze", a, b, x, A2 + q, 1130) for a, b, x, q in  # kadr 647x1150: bez dyn na stole
    [(0.12, 1.3, 306, ["– No i co to zmienia?"]), (1.3, 4.6, 306, ["– Ja mam pieniądze, ty nie."]), (5.9, 7.52, 0, ["😂"]), (9.1, 10.16, 330, ["– Ale ja żyję oszczędnie,"]), (10.16, 12.05, 330, ["bez komorników!"])]],
 "VR411_trzy_rzeczy_vinted": [("s42137", 0.6, 2.8, None, B1, 420), ("zona_hollywood_lepiej_miec_wiecej_pieniedzy", 0, 5.4, "tlo", B1, 1180), ("s42137", 10.2, 12.6, None, B2, 420)],
 "VR412_jej_paczka_pierwsza": [("s42130", 5.4, 7.6, 260, C1, 1130), ("s42125", 9.4, 11.2, 60, C1, 1130), ("psycholog_10_na_10_mareczek", 5.55, 8.42, None, C1, 1130)],
}
def cap(lines, y, out):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); lh = 78; parts = lambda t: (t[:-1].rstrip(), t[-1]) if ord(t[-1]) > 0x2600 else (t, "")
    for size in range(62, 43, -1):
        F = ImageFont.truetype(FP, size); W = [d.textlength(parts(t)[0], font=F) + (80 if parts(t)[1] else 0) for t in lines]
        if max(W) <= 740: break
    else: raise SystemExit(f"za dlugie {lines}")
    for i, (t, w) in enumerate(zip(lines, W)):
        a, e = parts(t); d.text((CX - w/2, y + i*lh + lh/2), a, font=F, fill="white", anchor="lm", stroke_width=6, stroke_fill="black")
        if e:
            g = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(g).text((0, 0), e, font=EMO, embedded_color=True); g = g.crop(g.getbbox()); k = 66/max(g.size)
            g = g.resize((int(g.width*k), int(g.height*k)), Image.LANCZOS); im.alpha_composite(g, (int(CX + w/2 - 66), int(y + i*lh + lh/2 - g.height/2)))
    d.text((CX, 1350), "vintageroom.pl", font=ImageFont.truetype(FP, 34), fill="white", anchor="mm", stroke_width=3, stroke_fill="black"); im.save(out)
for n, sc in J.items():
    if len(sys.argv) > 2 and sys.argv[2] not in n: continue
    with tempfile.TemporaryDirectory() as T:
        P = []
        for i, (src, a, b, x, lines, y) in enumerate(sc):
            c, o = f"{T}/{i}.png", f"{T}/{i}.mkv"; P.append(o); cap(lines, y, c); stock = src[0] == "s" and src[1:].isdigit(); f = f"{ST}/{src}.mp4" if stock else K + src + ".mp4"
            v = f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,setsar=1,fps=30,"
            if x == "tlo": v += "split[p][q];[p]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=108:192,boxblur=6:2,scale=1080:1920,eq=brightness=-0.15[bg];[q]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:150[v];"
            else: v += (("crop=608:1080" if stock else "crop=647:1150") + f":{x}:0," if x is not None else "") + "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920[v];"
            v += "[v][1:v]overlay=0:0[o];" + (f"[2:a]atrim=0:{b-a:.2f}[a]" if stock else f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,loudnorm=I=-15:TP=-1.5,aresample=44100,aformat=channel_layouts=stereo,afade=t=in:d=0.02,apad[a]")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-loop", "1", "-i", c, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-filter_complex", v, "-map", "[o]", "-map", "[a]", "-t", f"{b-a:.2f}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", o], check=True, stdin=subprocess.DEVNULL)
        fc = "".join(f"[{i}:v][{i}:a]" for i in range(len(P))) + f"concat=n={len(P)}:v=1:a=1[v][a]"
        subprocess.run(["ffmpeg", "-v", "error", "-y"] + [z for p in P for z in ("-i", p)] + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", O + n + ".mp4"], check=True, stdin=subprocess.DEVNULL)
    print(n)
