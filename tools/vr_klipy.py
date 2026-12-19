#!/usr/bin/env python3
"""Memy Vintage Room na gotowych klipach z rolki/1312_postacie: wycina sam klip (bez starego napisu),
doklada nowy napis w stylu TikToka, zostawia dzwiek klipu, dodaje 1 s stopklatki na koncu."""
import os, sys, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "rolki/1312_postacie"); OUT = os.path.join(ROOT, "rolki/vintageroom")
# wlasny styl napisow Vintage Room: butelkowa zielen, kremowe wersaliki (Anton), wyroznienie na zloto
from PIL import ImageFilter
EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
GREEN, CREAM, GOLD = (24, 66, 48), (246, 238, 220), (226, 186, 96)
def is_emo(ch): return ord(ch) > 0x2600 and ch not in "\u201e\u201d"
def draw_line(line, F, size):
    """Styl 3 (15.12): biale litery Inter Black z czarnym obrysem i cieniem, wyroznienie zolte, bez ramek."""
    pieces = []
    for k, part in enumerate(line.split("*")):
        buf = ""
        for ch in part:
            if is_emo(ch):
                if buf: pieces.append(("t", buf, k % 2)); buf = ""
                pieces.append(("e", ch, 0))
            else: buf += ch
        if buf: pieces.append(("t", buf, k % 2))
    d0 = ImageDraw.Draw(Image.new("RGB", (1, 1))); es = int(size * 1.0); st = max(6, size // 8)
    W = sum(d0.textlength(t, font=F) if k == "t" else es + 10 for k, t, _ in pieces)
    pad, h = st + 14, int(size * 1.42)
    im = Image.new("RGBA", (int(W) + 2 * pad, h), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); d = ImageDraw.Draw(im); x = pad
    for k, t, hl in pieces:
        if k == "t":
            ds.text((x + 4, h // 2 + 7), t, font=F, fill=(0, 0, 0, 210), anchor="lm", stroke_width=st, stroke_fill=(0, 0, 0, 210))
            d.text((x, h // 2), t, font=F, fill=YELLOW if hl else (255, 255, 255), anchor="lm", stroke_width=st, stroke_fill=(0, 0, 0))
            x += d0.textlength(t, font=F)
        else:
            e = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(e).text((0, 0), t, font=EMO, embedded_color=True)
            e = e.crop(e.getbbox()).resize((es, es), Image.LANCZOS); im.alpha_composite(e, (int(x) + 5, (h - es) // 2)); x += es + 10
    sh = sh.filter(ImageFilter.GaussianBlur(5)); sh.alpha_composite(im); return sh
YELLOW = (255, 221, 51)
def cap_png(lines, path):
    size = 68; mk = lambda: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", size)
    ims = [draw_line(l, mk(), size) for l in lines]
    while max(i.width for i in ims) > 1000 and size > 40:
        size -= 3; ims = [draw_line(l, mk(), size) for l in lines]
    gap = -6; H = sum(i.height for i in ims) + gap * (len(ims) - 1)
    im = Image.new("RGBA", (1080, H + 30), (0, 0, 0, 0)); y = 0
    for i in ims: im.alpha_composite(i, ((1080 - i.width) // 2, y)); y += i.height + gap
    im.save(path); return H
CAP_Y = 330
JOBS = [
 ("VR66_pudzian_skora", "M09_pudzian_tanio_skory_nie_sprzedam", ["Klient: *20 zł* za skórzaną", "kurtkę i biorę od ręki 🤝", "Ja:"]),
 ("VR67_najman_statystyki", "M03_najman_tu_nikogo_nie_ma", ["Ja: mam *sklep internetowy* 😎", "Mój sklep o 3 w nocy:"]),
 ("VR68_adamek_kolacja", "M11_adamek_chleb_z_szynka_jest", ["Ona: zabierzesz mnie *na kolację?* 🥺", "Ja po zakupach na vintageroom.pl:"]),
 ("VR69_materna_czynsz", "M13_materna_zajebiste_pytanie", ["Mama: a z czego zapłacisz *czynsz,*", "jak kupiłeś trzy kurtki? 🤨", "Ja:"]),
 ("VR70_boxdel_prezent", "M14_boxdel_oczywiscie_ze_tak", ["Ona: serio wydałeś kasę na *mój prezent*", "na sweter dla siebie? 😡", "Ja:"]),
 ("VR71_materna_salon", "M15_materna_boli_mnie_wszystko", ["Ja, jak zobaczę cenę *nowej*", "kurtki North Face w salonie 💸"]),
 ("VR72_simlat_po_bracie", "M18_simlat_godnosc_mi_nie_pozwala", ["Mama: weź kurtkę *po bracie,* za darmo", "Ja, co kupuję używane *od obcych:*"]),
]
def clip_box(path, d):
    tmp = tempfile.mktemp(suffix=".png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(d / 2), "-i", path, "-frames:v", "1", tmp], check=True)
    a = np.asarray(Image.open(tmp).convert("L")).astype(int)
    white = (a > 245).mean(axis=1); ok = (a.mean(axis=1) > 10) & (white < 0.08)
    best = (0, 0); s = None
    for y, v in enumerate(list(ok) + [False]):
        if v and s is None: s = y
        if not v and s is not None:
            if y - s > best[1] - best[0]: best = (s, y)
            s = None
    y0, y1 = best; cols = a[y0:y1].mean(axis=0) > 10; xs = np.where(cols)[0]
    x0, x1 = int(xs.min()), int(xs.max()) + 1
    return x0, y0 + 2, (x1 - x0) // 2 * 2, (y1 - y0 - 4) // 2 * 2
# klipy z rozmytym tlem (rolki/1512_memy4, rolki/1312_memy3): klip ma 1080x810, gora podana recznie
A, B = "rolki/1512_memy4", "rolki/1312_memy3"
JOBS += [
 ("VR73_stanowski_wycena", "R_14_stanowski_warte_6_milionow", ["Kolega: wystawiłeś sweter", "po dziadku *za 20 zł?* 😂", "Ja:"], A, 548),
 ("VR74_ferdek_ostatnia_paczka", "R_16_kiepscy_wodki_do_ust_nie_wezme", ["Ja do niej po *piątej paczce*", "z vintageroom.pl w tym miesiącu 📦"], A, 548),
 ("VR75_pazdzioch_brat", "R_18_kiepscy_pazdzioch_wszystko_powiem", ["Młodszy brat, jak zobaczył,", "że kurier *znowu* przyniósł mi paczkę 👀"], A, 548),
 ("VR76_boczek_wyciag", "R_17_kiepscy_boczek_jest_pan_aresztowany", ["Ona, jak zobaczyła *wyciąg z konta*", "po dostawie na vintageroom.pl 🚨"], B, 602),
 ("VR77_halinka_nie_mam_kasy", "R_19_kiepscy_koperta_jakie_400", ["Ja: nie mam kasy, *nie idę* na miasto 😔", "Ona, co widziała moją nową kurtkę:"], B, 640),
 ("VR78_fame_pacha_pacha", "R_fame01_normalny_dzien_w_biurze", ["Ja o *3 w nocy,* jak mierzę", "czterdziesty sweter *pacha–pacha* 📏"], B, 576),
 ("VR79_fame_ile_za_kurtke", "R_13_fame_tylko_po_milion", ["Klient: ile chcesz", "za tę *kurtkę North Face?* 🤔", "Ja:"], A, 576),
 ("VR80_fame_jedna_sztuka", "R_11_fame_no_to_sie_poplacz", ["Klient: czemu jest *tylko jedna sztuka*", "i akurat nie w moim rozmiarze 😤", "Ja:"], A, 494),
 ("VR81_sejm_oddam_kase", "R_06b_holownia_spor_3_tygodnie", ["Ona: kiedy oddasz mi kasę,", "którą pożyczyłeś *na kurtkę?* 🙄", "Ja:"], A, 504),
]
# surowe klipy z rolki/vintageroom/klipy (spis wypowiedzi: KLIPY.md); pionowe tniemy do kwadratu (ulamek = gdzie w pionie)
K = "rolki/vintageroom/klipy"
JOBS += [
 ("VR82_tusk_rumakowac", "tusk_po_co_rumakowac", ["Ja do siebie, jak po wypłacie zamówiłem", "*trzy kurtki,* a do pierwszego zostało 12 zł 💀"], K, 0.25),
 ("VR83_tusk_powazne_sprawy", "tusk_zamach_stanu", ["Ona: musimy *poważnie* porozmawiać 😠", "Ja, jak właśnie oglądam kurtki", "na vintageroom.pl:"], K, 0.25),
 ("VR84_gessler_po_swietach", "gessler_jestem_za_gruby", ["Ja *po świętach,* jak próbuję", "wejść w sweter w rozmiarze M 🎄"], K, 0.3),
 ("VR85_ksiazulo_sieciowka", "ksiazulo_niedobry", ["Ja, jak przymierzam *nowy* sweter", "z sieciówki za 300 zł 🧶"], K, 0.3),
 ("VR86_zalecki_30_zl", "zalecki_za_marzenia_nie_karaja", ["Klient: dam *30 zł z wysyłką*", "za tę kurtkę North Face 🤝", "Ja:"], K, 0),
 ("VR87_labryga_mama", "labryga_pytac_sie_mozesz", ["Ja: mamo, mogę zamówić", "*jeszcze jedną* kurtkę? 🥺", "Mama:"], K, 0),
 ("VR88_marcon_zamawiales", "marcon_czy_cos_brales", ["Ona: powiedz szczerze, *znowu* coś", "zamówiłeś na vintageroom.pl? 🤨", "Ja:"], K, 0),
 ("VR89_waldus_ile_kurtek", "waldus_z_iloma_krajami", ["Ona: ile ty właściwie", "masz *tych kurtek?* 🧥", "Ja:"], K, 0),
 ("VR90_makowka_szosta_paczka", "makowka_prosze_wyprowadzic_sie", ["Mama, jak kurier przyniósł mi", "*szóstą paczkę* w tym tygodniu 📦"], K, 0.35),
 ("VR91_szachta_oszczedzanie", "szachta_nie_bede_sie_tlumaczyl", ["Ona: mieliśmy *oszczędzać,*", "skąd ta nowa kurtka w szafie? 😡", "Ja:"], K, 0.2),
 ("VR92_szachta_ile_wydales", "szachta_ciezkie_pytanie", ["Mama: a ile ty wydałeś *na ubrania*", "w tym miesiącu? 💸", "Ja:"], K, 0),
]
# tura 2 klipow (15.12, aktualne momenty z grudnia 2026)
JOBS += [
 ("VR93_skolim_kwota", "skolim_taka_ktorej_nie_posiadam", ["Ona: ile *max* wydasz na ciuchy? 🙄", "Ja:"], K, 0),
 ("VR94_czarzasty_oszczedzanie", "czarzasty_nic_mnie_to_nie_interesuje", ["Ona: w tym miesiącu *oszczędzamy* 😤", "Ja, jak zobaczę nową kurtkę:"], K, 0.12),
 ("VR95_czarzasty_kiedy_oddasz", "czarzasty_rok_ma_12_miesiecy", ["Mama: *kiedy oddasz* mi kasę", "za tę kurtkę? 💸", "Ja:"], K, 0.1),
 ("VR96_burnat_pies", "burnat_psy_louis_vuitton", ["Ja, jak w szafie *nie ma już miejsca*", "i zaczynam ubierać psa 🐶"], K, 0.3),
 ("VR97_brazil_do_wyplaty", "brazil_do_zabki_na_kase", ["Ja, gdy widzę *idealną kurtkę*", "tydzień przed wypłatą 😭"], K, 0.15),
 ("VR98_jablczynska_grudzien", "jablczynska_praca_ktora_przynosi_kase", ["Ja, jak policzyłem, ile wydałem", "*na ubrania* w grudniu 🧾"], K, 0.12),
 ("VR99_czarzasty_jedna_sztuka", "czarzasty_troche_sie_spieszymy", ["Klient: zastanowię się *do jutra* 🤔", "Ja, bo ta kurtka jest *tylko jedna:*"], K, 0.42),
 ("VR100_lubik_20_zl", "lubik_musze_uwazac_co_powiem", ["Klient: dam *20 zł* za tę kurtkę", "i wysyłka gratis 🤝", "Ja:"], K, 0.25),
 ("VR101_gozdzialska_uzywane", "gozdzialska_to_jest_moje_zycie", ["Mama: ludzie pomyślą, że", "*nie stać cię* na nowe 😳", "Ja:"], K, 0.2),
 ("VR104_czarzasty_20_zl", "czarzasty_chcialem_byc_dowcipny", ["Ja, jak napisałem sprzedawcy:", "*dam 20 zł* z wysyłką 🤝"], K, 0.1),
 ("VR105_skolim_mniej_ubran", "skolim_kurcze_nie_wiem", ["Ona: w tym roku kupisz", "*mniej ubrań* niż rok temu? 🙄", "Ja:"], K, 0),
 ("VR106_sadownik_ciocia", "sadownik_maz_pod_choinka", ["Ciocia przy wigilii 🎄", "A ja pod choinkę chcę *tylko kurtkę*"], K, 0.15),
]
sel = sys.argv[1] if len(sys.argv) > 1 else ""
for job in JOBS:
    name, src, caps = job[:3]
    if sel not in name: continue
    sp = os.path.join(ROOT, job[3], src + ".mp4") if len(job) > 3 else os.path.join(SRC, src + ".mp4")
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", sp], capture_output=True, text=True).stdout)
    pre = None
    if len(job) > 3 and job[3] == K:
        W0, H0 = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", sp], capture_output=True, text=True).stdout.strip().split(",")[:2])
        if H0 > W0 * 1.1:
            w = h = 900; x = y = 0; pre = f"crop={W0}:{W0}:0:{int((H0 - W0) * job[4])},scale=900:900"
        else:
            w = 900 if H0 > W0 * 0.8 else 1080; h = int(H0 * w / W0 / 2) * 2; x = y = 0; pre = f"scale={w}:{h}"
    elif len(job) > 3: x, y, w, h = 0, job[4] + 4, 1080, 800
    else: x, y, w, h = clip_box(sp, d)
    cp = tempfile.mktemp(suffix=".png"); ch = cap_png(caps, cp); top = CAP_Y + ch + 28
    wm = tempfile.mktemp(suffix=".png"); im = Image.new("RGBA", (1080, 110), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    if os.environ.get("VR_BANNER"):  # duzy podpis: "Nowa dostawa: vintageroom.pl"
        F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 54); a, b = os.environ["VR_BANNER"] + " ", "vintageroom.pl"
        wa, wb = dr.textlength(a, font=F), dr.textlength(b, font=F); bx = (1080 - wa - wb) / 2
        dr.text((bx, 18), a, font=F, fill=(255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0))
        dr.text((bx + wa, 18), b, font=F, fill=YELLOW, stroke_width=6, stroke_fill=(0, 0, 0))
    else:
        F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 34); t = "vintageroom.pl"
        dr.text(((1080 - dr.textlength(t, font=F)) / 2, 8), t, font=F, fill=(255, 255, 255, 170))
    im.save(wm)
    tot = d + 1.0
    fc = (f"color=0x11141c:s=1080x1920:r=30:d={tot}[bg];[0:v]{pre or f"crop={w}:{h}:{x}:{y}"},tpad=stop_mode=clone:stop_duration=1,setsar=1[v];"
          f"[bg][v]overlay={(1080 - w) // 2}:{top}[b];[b][1:v]overlay=0:{CAP_Y}[c];[c][2:v]overlay=0:{top + h + 24}[o];[0:a]apad=pad_dur=1[a]")
    out = os.path.join(OUT, name + os.environ.get("VR_SUFFIX", "") + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sp, "-loop", "1", "-i", cp, "-loop", "1", "-i", wm, "-filter_complex", fc, "-map", "[o]", "-map", "[a]",
                    "-t", f"{tot:.2f}", "-r", "30", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    print(out, round(tot, 1), (x, y, w, h), top + h)
