# -*- coding: utf-8 -*-
"""Zbieracz memów z postaciami. Czyta lista.txt, pobiera i tnie klipy (yt-dlp + ffmpeg),
robi zrzut klatki, pisze LISTA.md i pakuje wszystko do zipów (max ~100 MB każdy).
Nic nie publikuje."""
import os, sys, re, subprocess, zipfile, glob, unicodedata, shutil

TU = os.path.dirname(os.path.abspath(__file__))
DOMYSLNY = os.path.join(os.path.expanduser("~"), "Desktop", "Filmy", "memy_postacie")
OUT = os.environ.get("MEMY_OUT") or DOMYSLNY
ZAPAS, MAKS, LIMIT_ZIP = 0.5, 12.0, 95 * 1024 * 1024

try:
    import yt_dlp  # noqa
    import imageio_ffmpeg
except ImportError:
    print("Brakuje bibliotek – uruchom ZBIERZ.bat (sam je zainstaluje)."); sys.exit(1)
FF = imageio_ffmpeg.get_ffmpeg_exe()

def sek(t):
    t = t.strip().replace(",", ".")
    s = 0.0
    for p in t.split(":"): s = s * 60 + float(p)
    return s

def hms(s):
    m, s = divmod(s, 60)
    return f"{int(m)}:{s:04.1f}"

def slug(t):
    t = unicodedata.normalize("NFKD", t.replace("ł", "l").replace("Ł", "L"))
    t = t.encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:40] or "klip"

def wczytaj():
    wiersze = []
    with open(os.path.join(TU, "lista.txt"), encoding="utf-8-sig") as f:
        for nr, linia in enumerate(f, 1):
            linia = linia.strip()
            if not linia or linia.startswith("#"): continue
            p = [x.strip() for x in linia.split("|")]
            if len(p) < 4:
                print(f"! linia {nr}: za mało pól (potrzeba: link | od | do | postać ...) – pomijam"); continue
            p += [""] * (8 - len(p))
            try: od, do = sek(p[1]), sek(p[2])
            except ValueError:
                print(f"! linia {nr}: zły czas '{p[1]}' / '{p[2]}' – pomijam"); continue
            if do <= od:
                print(f"! linia {nr}: 'do' musi być po 'od' – pomijam"); continue
            wiersze.append(dict(link=p[0], od=od, do=do, postac=p[3], opis=p[4] or p[3],
                                slowa=p[5], napis_zrodlo=p[6] or "?", vinted=p[7]))
    return wiersze

def pobierz(w, cel):
    a = max(0.0, w["od"] - ZAPAS); b = min(w["do"] + ZAPAS, a + MAKS)
    tmp = cel + ".tmp"
    for f in glob.glob(tmp + "*"): os.remove(f)
    cmd = [sys.executable, "-m", "yt_dlp", "--no-playlist", "--quiet", "--no-warnings",
           "--ffmpeg-location", FF, "-f", "bv*+ba/b", "--merge-output-format", "mp4",
           "--download-sections", f"*{a:.2f}-{b:.2f}", "--force-keyframes-at-cuts",
           "-o", tmp + ".%(ext)s", w["link"]]
    przegl = os.environ.get("MEMY_COOKIES", "").strip()
    if przegl: cmd[3:3] = ["--cookies-from-browser", przegl]
    r = subprocess.run(cmd)
    pliki = [f for f in glob.glob(tmp + ".*") if not f.endswith(".part")]
    if r.returncode != 0 or not pliki:
        for f in glob.glob(tmp + "*"): os.remove(f)
        return None
    # ujednolicenie do mp4 H.264/AAC (dobrze się otwiera wszędzie), jakość wysoka
    r2 = subprocess.run([FF, "-y", "-loglevel", "error", "-i", pliki[0], "-t", f"{MAKS:.2f}",
                         "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
                         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", cel])
    for f in pliki: os.remove(f)
    return (a, b) if r2.returncode == 0 and os.path.exists(cel) else None

def zrzut(mp4, jpg, t):
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", mp4,
                    "-frames:v", "1", "-q:v", "2", jpg])

def tabela(gotowe):
    md = ["# Memy z postaciami – lista klipów", "",
          "| Nr | Postać | Słowa z klipu | Źródło | Czas w źródle | Wypalony napis | Propozycje napisu (Vinted) |",
          "|---|---|---|---|---|---|---|"]
    for g in gotowe:
        k = lambda s: (s or "–").replace("|", "/")
        md.append(f"| {g['nr']:02d} | {k(g['postac'])} | {k(g['slowa'])} | {g['link']} | "
                  f"{hms(g['a'])}–{hms(g['b'])} | {k(g['napis_zrodlo'])} | {k(g['vinted'])} |")
    md += ["", "Pliki: `NN_postac_opis.mp4` + zrzut `NN_postac_opis.jpg`. Bez naszych napisów."]
    return "\n".join(md) + "\n"

def spakuj():
    for z in glob.glob(OUT + "*.zip"): os.remove(z)
    pliki = sorted(glob.glob(os.path.join(OUT, "*")))
    lista = os.path.join(OUT, "LISTA.md")
    grupy, biez, rozm = [], [], 0
    for p in pliki:
        if p == lista: continue
        s = os.path.getsize(p)
        if biez and rozm + s > LIMIT_ZIP: grupy.append(biez); biez, rozm = [], 0
        biez.append(p); rozm += s
    if biez: grupy.append(biez)
    nazwy = []
    for i, g in enumerate(grupy, 1):
        z = OUT + (".zip" if len(grupy) == 1 else f"_{i}.zip")
        with zipfile.ZipFile(z, "w", zipfile.ZIP_STORED) as zf:
            zf.write(lista, "memy_postacie/LISTA.md")
            for p in g: zf.write(p, "memy_postacie/" + os.path.basename(p))
        nazwy.append(z)
    return nazwy

def main():
    os.makedirs(OUT, exist_ok=True)
    wiersze = wczytaj()
    if not wiersze:
        print("lista.txt jest pusta – wpisz klipy (instrukcja na górze pliku)."); return
    gotowe, bledy = [], []
    for nr, w in enumerate(wiersze, 1):
        nazwa = f"{nr:02d}_{slug(w['postac'])}_{slug(w['opis'])}"
        mp4 = os.path.join(OUT, nazwa + ".mp4")
        print(f"[{nr}/{len(wiersze)}] {nazwa} ...", flush=True)
        ab = pobierz(w, mp4)
        if not ab:
            print("   NIE UDAŁO SIĘ (link prywatny / wymaga logowania / zły link)"); bledy.append(w["link"]); continue
        zrzut(mp4, os.path.join(OUT, nazwa + ".jpg"), min(ZAPAS + 0.8, (ab[1] - ab[0]) / 2))
        w.update(nr=nr, a=ab[0], b=ab[1]); gotowe.append(w)
        print("   ok")
    with open(os.path.join(OUT, "LISTA.md"), "w", encoding="utf-8") as f: f.write(tabela(gotowe))
    zipy = spakuj()
    print("\n================ GOTOWE ================")
    print(f"Klipów: {len(gotowe)} z {len(wiersze)}")
    print(f"Folder: {OUT}")
    for z in zipy: print(f"Zip:    {z}  ({os.path.getsize(z)/1048576:.0f} MB)")
    if bledy:
        print("Nie pobrane (spróbuj innego źródła albo ustaw PRZEGLADARKA w ZBIERZ.bat):")
        for b in bledy: print("  -", b)
    print("Wyślij zip (albo mp4 + LISTA.md) do czatu w chmurze.")

if __name__ == "__main__":
    main()
