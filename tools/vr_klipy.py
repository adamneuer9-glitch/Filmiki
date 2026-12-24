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
# tura 3 (19.12): pozostale klipy z rolki/vintageroom/klipy
JOBS += [
 ("VR111_czarzasty_portfel", "czarzasty_pan_jeszcze_nie_zaczal", ["Ja: mogę zamówić", "*jeszcze jedną* kurtkę? 🥺", "Mój portfel:"], K, 0.3),
 ("VR112_gessler_10_sekund", "gessler_nie_ma_grzanek", ["Zastanawiałem się 10 sekund nad kurtką,", "która była *tylko jedna* ⏳"], K, 0.25),
 ("VR113_kowalski_oczka", "kowalski_sikorski_oczka_puszcza", ["Kurtka North Face w moim rozmiarze,", "jak mam *12 zł* na koncie 😳", "Ja:"], K, 0.22),
 ("VR114_makowka_40_kurtek", "makowka_basen_chce_sie_pic", ["Mam *40 kurtek* w szafie,", "a i tak chcę następną 🧥"], K, 0.2),
 ("VR115_makowka_lustro", "makowka_dziesiec_na_dziesiec", ["Ja do lustra w kurtce", "z *vintageroom.pl* 😎"], K, 0.2),
 ("VR116_makowka_azyl", "makowka_ja_stad_nie_wychodze", ["Ja, jak pierwszy raz wszedłem", "na *vintageroom.pl* 🏠"], K, 0.2),
 ("VR117_dawid_dostawa", "dawid_zalecki_wybil_z_rytmu", ["Ja: w tym miesiącu *nic nie kupuję* 💪", "Powiadomienie: nowa dostawa 🔔", "Ja:"], K, 0),
 ("VR118_zalecki_gust", "zalecki_saszetki_gust", ["Kolega: ja bym nie założył", "*używanej* kurtki 🙄", "Ja:"], K, 0),
 ("VR119_brazil_karma", "brazil_moj_jedyny_komentarz", ["Kolega, co śmiał się z *używanych ubrań,*", "przepłacił w galerii 😌", "Ja:"], K, 0.1),
 ("VR120_burnat_jedzenie", "burnat_wiecej_na_psy_niz_dzieci", ["Mama: wydajesz *więcej na ubrania*", "niż na jedzenie 😤", "Ja:"], K, 0.3),
 ("VR121_czarzasty_opanuj", "czarzasty_okularow_nie_opanuje", ["Ona: *opanuj się*", "z tymi zakupami 😡", "Ja:"], K, 0.3),
 ("VR122_janachowska_jedna_paczka", "janachowska_takze_bomba", ["Ona: kurier przyniósł dziś", "*tylko jedną* paczkę, przeżyjesz? 📦", "Ja:"], K, 0.15),
 ("VR123_tusk_gips", "tusk_gipsu_nie_starczy", ["Ja do kuriera, co niesie po lodzie", "moją *nową kurtkę* 📦❄️"], K, 0.15),
 ("VR124_tusk_demonstracja", "tusk_dziekuje_za_demonstracje", ["Ona rzuca na łóżko *wszystkie moje kurtki*", "i pyta: po co ci tyle? 😡", "Ja:"], K, 0.1),
 ("VR125_lewandowski_metka", "lewandowski_pod_tym_jest_lod", ["Ja, jak widzę *cenę* kurtki", "na vintageroom.pl 😳"], K, 0.3),
 ("VR126_lewandowski_galeria", "lewandowski_pizza_dla_turystow", ["Ja tłumaczę jej,", "czemu *nie kupuję* w galerii 🛍️"], K, 0.3),
 ("VR127_gessler_sieciowka", "gessler_pogrzeb_kultury_jedzenia", ["Ja w sieciówce, jak widzę", "sweter *z plastiku* za 300 zł 🧶"], K, 0.25),
 ("VR128_tusk_ile", "tusk_ile_niemozliwe", ["Ja, jak zobaczyłem cenę", "*nowej* kurtki w galerii 💸"], K, 0.1),
 ("VR129_sadownik_singiel", "sadownik_przytulas_nie", ["Singielka od 2 lat,", "ale za to z *pełną szafą* 🧥"], K, 0.15),
 ("VR130_tusk_koszyk", "tusk_czekam_na_podpis", ["Ja z pełnym koszykiem", "pod drzwiami *taty* 🛒"], K, 0.15),
 ("VR131_tusk_w_koszyku", "tusk_panie_prezesie", ["Ja do kolegi, co chce kupić kurtkę,", "którą mam *w koszyku* 🛒"], K, 0.1),
 ("VR132_makowka_slodycze", "makowka_lista_slodyczy", ["Mama: co kupiłeś za kasę", "*na zimową kurtkę?* 🤨", "Ja:"], K, 0.45),
 ("VR133_margareta_miasto", "margareta_tylko_margareta", ["Ja, jak pierwszy raz wyszedłem", "na miasto *w nowej kurtce* 😎"], K, 0.1),
 ("VR134_szachta_ile", "szachta_sprecyzuj_pytanie", ["Ona: *ile* kosztowała ta kurtka? 🤨", "Ja:"], K, 0),
 ("VR135_stolarski_lumpeks", "stolarski_chce_zolnierzy", ["Ja o 5 rano zbieram ekipę", "na *dostawę* w lumpeksie 🪖"], K, 0.1),
 ("VR136_tusk_9_kurtek", "tusk_jestem_premierem_kaczki", ["Ja, jak tłumaczę,", "czemu mam *9 kurtek* 🧥"], K, 0.2),
 ("VR137_tusk_babcia", "tusk_kieszenie_z_rak", ["Babcia, jak widzi mnie w kurtce", "*za dużej* o dwa rozmiary 🧥"], K, 0.1),
 ("VR138_jablczynska_prawnik", "jablczynska_rozwodow_nie_prowadze", ["Ona: albo ja, albo *te twoje paczki* 📦", "Ja u prawnika:"], K, 0.12),
 ("VR139_katar_geografia", "ebeebe_katar_afryka", ["Nauczycielka: zamiast oglądać kurtki,", "*ucz się* do matury 📚", "Ja na geografii:"], K, 0.15),
 ("VR140_urwal_pol_ceny", "klasyk_ale_urwal", ["Ja, jak upoluję kurtkę", "*za pół ceny* z salonu 🔥"], K, 0),
 ("VR141_makowka_papier", "makowka_swiateczne_kubeczki", ["Ja, jak paczka przyszła", "*bez świątecznego* papieru 🎄"], K, 0),
 ("VR142_szachta_sieciowka", "szachta_natan_nie_ma_podjazdu", ["Ja o kurtkach *z sieciówki*", "przy mojej z vintageroom.pl 😤"], K, 0),
 ("VR143_sterydy_vintage", "ebeebe_czym_sa_sterydy", ["Mama: wytłumacz mi,", "co to jest ten *vintage* 🤨", "Ja:"], K, 0),
 ("VR144_hardkor_bluza", "hardkor_jestem_hardkorem", ["Ja w *-10°C* w samej bluzie,", "bo kurtka jeszcze w paczkomacie 🥶"], K, 0),
 ("VR145_batman_skad", "batman_kolumb_polon_czy_rad", ["Kolega: skąd masz *taką kurtkę?* 🤔", "Ja, jak udaję, że nie wiem:"], K, 0.15),
 ("VR146_zalecki_nowa_uzywana", "zalecki_rudy_czy_to_wazne", ["Kolega: a ta kurtka to", "*nowa czy używana?* 🤨", "Ja:"], K, 0),
 ("VR147_zalecki_wyciag", "zalecki_boje_sie_ciebie", ["Mama: pokaż *wyciąg z konta* 😠", "Ja:"], K, 0),
 ("VR148_waldus_sieciowki", "waldus_pelna_dominacja", ["Kolega: sieciówki są *lepsze* niż vintage", "Ja:"], K, 0),
 ("VR155_wisniewski_skad_kurtka", "wisniewski_narazasz_sie_na_odpowiedz", ["Kolega: skąd masz *taką kurtkę?* 🧥", "Ja:"], K, 0),
 ("VR156_wisniewski_pudla", "wisniewski_mieszkamy_w_pudlach", ["Mama: posprzątałeś pokój", "*po zakupach?* 📦", "Ja:"], K, 0),
 ("VR157_mandaryna_paczki", "mandaryna_pudel_przybywa", ["Mama: w grudniu miało być", "*mniej paczek* 📦", "Ja i kurier:"], K, 0),
 ("VR158_strzala_lombard", "strzala_obraczka_zaginela", ["Ja, jak wracam z lombardu", "w *nowej kurtce* 🧥"], K, 0),
]
# runda 3 symulacji (22.12): sytuacje, ktore zna kazdy, na prawdziwych klipach
JOBS += [
 ("VR211_stolarski_wigilia", "stolarski_chce_zolnierzy", ["Mama *24 grudnia*", "o 6 rano w kuchni 🎄"], K, 0.1),
 ("VR212_ksiazulo_karp", "ksiazulo_niedobry", ["Mama: *spróbuj chociaż* tego karpia 🐟", "Ja:"], K, 0.3),
 ("VR213_labryga_ciocia_dluga", "labryga_dlugi", ["Ciocia: a *kiedy ślub?* 💍", "Ja:"], K, 0),
 ("VR214_gessler_po_swietach", "gessler_jestem_za_gruby", ["Kolega: wychodzisz na miasto?", "Ja *27 grudnia:* 🥟"], K, 0.3),
 ("VR215_burnat_pies", "burnat_wiecej_na_psy_niz_dzieci", ["Ja, jak *pies* dostał pod choinkę", "więcej prezentów niż ja 🐶"], K, 0.3),
 ("VR216_lewandowski_lod", "lewandowski_pod_tym_jest_lod", ["Mama: uważaj, bo *ślisko*", "Ja 5 sekund później na tyłku 🧊"], K, 0.3),
 ("VR217_lubik_kaloryfer", "lubik_musze_uwazac_co_powiem", ["Tata, jak zobaczył kaloryfer", "*na piątce* i otwarte okno 🔥"], K, 0.25),
 ("VR218_jablczynska_konto", "jablczynska_praca_ktora_przynosi_kase", ["Ja *po świętach,*", "jak sprawdzam stan konta 💸"], K, 0.12),
 ("VR219_tusk_zabka", "tusk_gipsu_nie_starczy", ["Mama, jak wychodzę zimą", "*do Żabki* 200 metrów dalej ❄️"], K, 0.15),
 ("VR220_czarzasty_sernik", "czarzasty_nic_mnie_to_nie_interesuje", ["Ona: wiesz, ile *kalorii*", "ma ten sernik? 🍰", "Ja, trzeci kawałek:"], K, 0.12),
]
# runda 4 (23.12): klipy z memow innego konta; ostatnie pole = (gora, wysokosc) samego klipu, bez starego napisu
V4, M5, M6 = "rolki/2312_v4", "rolki/1912_memy5", "rolki/2012_memy6"
JOBS += [
 ("VR221_muranski_prawko", "31_muranski_przewalkowany", ["Kumpel: i co, znowu", "*oblałeś prawko?* 🚗", "Ja:"], V4, 0, (570, 1070)),
 ("VR222_muranski_200zl", "34_muranski_swojego_nie_dam", ["Kolega: kiedy *oddasz mi*", "te 200 zł? 💸", "Ja:"], V4, 0, (545, 1068)),
 ("VR223_muranski_siostra", "32_muranski_uczciwy_sedzia", ["Siostra dała mi *50 zł,*", "żebym nie powiedział mamie 🤫", "Ja:"], V4, 0, (476, 1068)),
 ("VR224_muranski_mechanik", "33_muranski_barterowo", ["Mechanik: to będzie", "*1800 zł* 🔧", "Ja:"], V4, 0, (532, 1068)),
 ("VR225_najman_obrazona", "35_najman_niefart", ["Ona *obrażona,*", "a ja nic nie zrobiłem 😶", "Ja:"], V4, 0, (555, 1068)),
 ("VR226_pudzian_pierogi", "R_111_pudzian_prawnicy_pracuja", ["Ktoś zjadł *moje pierogi*", "z lodówki 🥟", "Ja:"], M6, 0, (686, 800)),
 ("VR227_babcia_juz_jadlem", "R_104_muranski_nie_ze_mna_numery", ["Ja: babciu, *już jadłem*", "Babcia: 👵"], M5, 0, (606, 756)),
 ("VR228_tata_wojsko", "R_107_najlepszy_czas_zycia", ["Tata opowiada,", "jak było *w wojsku* 🪖"], M5, 0, (498, 800)),
 ("VR229_szoste_danie", "R_118_muranski_szesciu_nie_na_moj_wiek", ["Ja przy *szóstym* daniu,", "a babcia niesie następne 🥟"], M6, 0, (560, 800)),
 ("VR230_adidasy_lod", "R_110_pingwin_paczkomat", ["Ja w *adidasach* na lodzie,", "bo „nie jest tak zimno” 🧊"], M6, 0, (545, 1068)),
]
# runda 5 (23.12): klipy z tury 4
JOBS += [
 ("VR231_batman_sylwester", "batman_skad_ksywka", ["Mama: co robiłeś", "*w sylwestra?* 🎆", "Ja:"], K, 0),
 ("VR232_fame_powaznie", "fame_nie_zadawaj_takich_pytan", ["Dziewczyna: traktujesz mnie", "*poważnie?* 💔", "Ja:"], K, 0.25),
 ("VR233_szachta_zielona", "szachta_kermit", ["Kupiłem *zieloną kurtkę* 🐸", "Kolega:"], K, 0),
 ("VR234_zalecki_wybredny", "fame_zalecki_10_na_10", ["Kumpel singiel:", "*nie jestem wybredny* 😇"], K, 0.1),
 ("VR235_podlasia_bmw", "zony_podlasia_nie_jestem_blachara", ["Koleżanka poznała chłopaka", "*z BMW* 🚗"], K, 0.15),
 ("VR236_wojewodzki_imie", "wojewodzki_babcia_fuzja", ["Dziadek *pomylił imię* babci 👵"], K, 0.12),
 ("VR237_ferzauli_czekolada", "ferzauli_solowka_z_mareczkiem", ["Ja kontra *czekolada*", "od 1 stycznia 🍫"], K, 0.0),
 ("VR238_milion_wyplata", "prime_milion_chipsy", ["Wypłata wpadła", "*5 minut temu* 💸", "Ja:"], K, 0.35),
 ("VR239_abus_szef", "abus_spoznienie", ["Szef: czemu", "*znowu spóźniony?* 😅", "Ja:"], K, 0.2),
 ("VR240_doda_ubieram", "doda_totalnie_wywalone", ["Rodzina komentuje,", "*jak się ubieram* 🧥", "Ja:"], K + "/", 0, (900, 1020)),
 ("VR241_kierowca_mama", "kierowca_gdzie_ta_wolnosc", ["Mam 25 lat i dalej", "*mieszkam z mamą* 🏠", "Ja:"], K, 0.35),
]
# runda 6 (23.12): tura 4 partia 2 + poprawione napisy z rundy 5
JOBS += [
 ("VR242_wujek_kieliszek", "fame_pieciu_na_jednego", ["Wujek po *trzecim kieliszku* 🥃"], K, 0),
 ("VR243_tata_milionerzy", "fame_nie_ma_metra", ["Tata ogląda *Milionerów* 📺"], K, 0.45),
 ("VR244_mama_telefon", "ali_9_miliardow", ["Mama: *pokaż telefon* 📱", "Ja:"], K, 0.12),
 ("VR245_ex_sylwester", "polsat_po_co_do_mnie_dzwonisz", ["Ex dzwoni", "*w sylwestra o 00:01* 🎆"], K, 0.15),
 ("VR246_ksiadz_koleda", "rozenek_ksiadz_po_koledzie", ["Ksiądz *puka po kolędzie* 🚪", "Ja:"], K, 0),
 ("VR247_domowka_kolega", "veneloo_on_by_sie_wprosil", ["Robię domówkę na sylwestra 🎉", "*Ten jeden kolega:*"], K, 0.1),
 ("VR248_babcia_100zl", "prime_milion_chipsy", ["Babcia dała mi *100 zł* 💸", "Ja 10 sekund później:"], K, 0.35),
 ("VR249_nie_lece_na_kase", "zony_podlasia_nie_jestem_blachara", ["Koleżanka: *nie lecę na kasę* 🙄", "Też ona na widok BMW:"], K, 0.15),
]
# runda 7 (23.12): poprawione napisy wg uwag widzow
JOBS += [
 ("VR250_pozycz_stowe", "R_104_muranski_nie_ze_mna_numery", ["Kumpel: pożycz stówę,", "*jutro oddam* 💸", "Ja:"], M5, 0, (606, 756)),
 ("VR251_wujek_pieciu", "fame_pieciu_na_jednego", ["Wujek przy stole:", "*jak pokonałem pięciu* 🥃"], K, 0),
 ("VR252_tata_wygralby", "fame_nie_ma_metra", ["Tata: ja bym *wygrał Milionerów* 📺", "Też tata:"], K, 0.45),
 ("VR253_ex_znowu", "polsat_po_co_do_mnie_dzwonisz", ["Ex *znowu dzwoni* 📞", "Ja:"], K, 0.15),
 ("VR254_jak_kermit", "szachta_kermit", ["Kolega: wyglądasz", "*jak Kermit* 🐸", "Ja:"], K, 0),
]
# runda 8 (23.12): tura 4 partia 3 + dwie poprawki
JOBS += [
 ("VR255_znam_sie_na_autach", "mtb_powietrze_zimowe_letnie", ["Ja: *znam się na autach* 🚗", "Też ja u mechanika:"], K, 0.2),
 ("VR256_panstwa_miasta", "fame_panstwa_miasta_na_f", ["Kuzyn: w państwa-miasta", "*nikt mnie nie ogra* 🎲", "Też kuzyn:"], K, 0.1),
 ("VR257_tata_zdanie", "ebeebe_byli_na_ksiezycu", ["Tata *zmienia zdanie,*", "gdy mama spojrzy 👀"], K, 0),
 ("VR258_kumpel_pieciu", "fame_pieciu_na_jednego", ["Kumpel po trzech piwach:", "*było ich pięciu* 🍺"], K, 0),
 ("VR259_nie_jestem_blachara", "zony_podlasia_nie_jestem_blachara", ["Ona: *patrzę tylko na charakter* 🙄", "Też ona na widok BMW:"], K, 0.15),
]
# runda 9 (23.12): wolne klipy, przepis jak w rekordzie (ja, gdy… + kasa/święta)
JOBS += [
 ("VR260_mama_goscie", "gessler_nie_ma_grzanek", ['Mama *5 minut przed*', 'przyjściem gości 🎄', 'Reszta domu:'], K, 0.25),
 ("VR261_konto_po_swietach", "tusk_ile_niemozliwe", ['Ja *27 grudnia,*', 'jak sprawdzam konto 💸'], K, 0.1),
 ("VR262_aplikacja_banku", "zalecki_boje_sie_ciebie", ['Ja, jak otwieram', '*aplikację banku* po świętach 😭'], K, 0),
 ("VR263_mama_piles", "marcon_czy_cos_brales", ['Mama: *piłeś coś?* 🤨', 'Ja, 4 rano:'], K, 0),
 ("VR264_uczylem_sie", "batman_kolumb_polon_czy_rad", ['Kumpel: *uczyłem się całą noc* 📚', 'Też on przy odpowiedzi:'], K, 0.15),
 ("VR265_geografia", "ebeebe_katar_afryka", ['Kolega: z geografii', '*miałem piątkę* 🌍', 'Też on:'], K, 0.15),
 ("VR266_tata_lekcje", "waldus_z_iloma_krajami", ['Tata *pomaga mi*', 'w lekcjach 📖'], K, 0),
 ("VR267_moge_juz_zjesc", "czarzasty_pan_jeszcze_nie_zaczal", ['Ja w Wigilię: *mogę już zjeść?* 🥟', 'Mama:'], K, 0.3),
 ("VR268_bez_majonezu", "gessler_pogrzeb_kultury_jedzenia", ['Ciocia przyniosła sałatkę', '*bez majonezu* 🥗', 'Babcia:'], K, 0.25),
]
# runda 10 (23.12): poprawione napisy z rundy 9
JOBS += [
 ("VR269_mama_goscie2", "gessler_nie_ma_grzanek", ["Mama *10 sekund przed*", "przyjściem gości 🎄"], K, 0.25),
 ("VR270_z_lodowki", "marcon_czy_cos_brales", ["Mama: brałeś coś *z lodówki?* 🥟", "Ja w Wigilię rano:"], K, 0),
 ("VR271_zdolny_leniwy", "batman_kolumb_polon_czy_rad", ["Mama: mój syn jest", "*zdolny, tylko leniwy* 🥰", "Syn:"], K, 0.15),
 ("VR272_wakacje", "ebeebe_katar_afryka", ["Kumpel: spokojnie,", "*ja zaplanuję wakacje* ✈️", "Też on:"], K, 0.15),
 ("VR273_przed_gwiazdka", "czarzasty_pan_jeszcze_nie_zaczal", ["Ja sięgam po pieroga", "*przed pierwszą gwiazdką* ⭐", "Mama:"], K, 0.3),
 ("VR274_salatka2", "gessler_pogrzeb_kultury_jedzenia", ["Babcia, jak widzi sałatkę", "*bez majonezu* 🥗"], K, 0.25),
 ("VR275_saldo", "zalecki_boje_sie_ciebie", ["Ja do *salda na koncie*", "po świętach 😭"], K, 0),
]
# runda 11 (23.12)
JOBS += [
 ("VR276_kupne_pierogi", "gessler_pogrzeb_kultury_jedzenia", ["Babcia, jak widzi", "*kupne pierogi* na stole 🥟"], K, 0.25),
]
# runda 12 (23.12): tura 4, partia 4
JOBS += [
 ("VR277_po_klotni", "margareta_no_bla_bla", ["My *10 minut* po kłótni ❤️"], K, 0.52),
 ("VR278_mama_racja", "wojewodzki_ale_ja_mam_racje", ["Mama, gdy *nie ma racji* 😇"], K, 0.2),
 ("VR279_jaki_dzien", "paradise_jaki_dzien_byl_wczoraj", ["Ja 28 grudnia:", "*jaki dziś dzień?* 🎄"], K, 0.3),
 ("VR280_szef_po_imieniu", "wojewodzki_dobromir_mistrzu", ["Szef: możemy mówić", "*sobie po imieniu* 🤝", "Też szef:"], K, 0.08),
 ("VR281_mam_wiecej_kasy", "gogglebox_ja_mam_pieniadze", ["Kumpel: *zarabiam więcej* 😎", "Ja:"], K, 0.3),
 ("VR282_angielski", "mtb_watch_table", ["W CV: *angielski komunikatywny* 📄", "Na rozmowie o pracę:"], K, 0),
 ("VR283_umiem_oszczedzac", "mtb_100_zl_w_groszach", ["Mąż: spokojnie,", "*ja liczę wydatki* 💸", "Też on:"], K, 0),
]
# runda 13 (23.12): poprawione napisy z rundy 12
JOBS += [
 ("VR284_miedzy_swietami", "paradise_jaki_dzien_byl_wczoraj", ["Każdy *między świętami*", "*a sylwestrem* 🎄"], K, 0.3),
 ("VR285_kolezanka_cv", "mtb_watch_table", ["Koleżanka w CV: *angielski biegły* 📄", "Też ona:"], K, 0),
 ("VR286_umiem_oszczedzac", "mtb_100_zl_w_groszach", ["Kumpel: *ja się znam*", "*na pieniądzach* 💸", "Też on:"], K, 0),
]
# runda 14 (23.12): poprawki + tura 4, partia 5
JOBS += [
 ("VR287_angielski_na_zywo", "mtb_watch_table", ["Angielski *w CV:* biegły 📄", "Angielski *na żywo:*"], K, 0),
 ("VR288_bez_gps", "nadolny_katowice_nad_morzem", ["Kumpel: *ja prowadzę,*", "*nie trzeba GPS-a* 🚗", "Też on:"], K, 0.3),
 ("VR289_sam_gotuje", "kr_kebab_nic_nie_robie_sam", ["Kumpel: w domu", "*gotuję sam* 👨‍🍳", "Też on:"], K, 0),
 ("VR290_szybko_doroslam", "chajzer_ogladalam_minimini", ["Koleżanka: *szybko dorosłam* 💅", "Też ona:"], K, 0.15),
 ("VR291_przed_kawa", "rybka_tylko_zle_odpowiedzi", ["Rozmowa ze mną", "*przed pierwszą kawą* ☕"], K, 0.1),
 ("VR292_mama_nie_kloce", "wojewodzki_ale_ja_mam_racje", ["Mama: ja się *nie kłócę* 😇", "Też mama:"], K, 0.2),
]
# runda 15 (23.12): poprawione napisy
JOBS += [
 ("VR293_szosta_rano", "rybka_tylko_zle_odpowiedzi", ["Ja o *6 rano,*", "gdy ktoś *o coś pyta* ☕"], K, 0.1),
 ("VR294_wszystko_sam", "kr_kebab_nic_nie_robie_sam", ["Kumpel: ja *wszystko*", "*robię sam* 💪", "Też on:"], K, 0),
 ("VR295_jaki_dzien_dzis", "paradise_jaki_dzien_byl_wczoraj", ["Między świętami a sylwestrem:", "*jaki dziś dzień?* 🎄"], K, 0.3),
]
# runda 17 (23.12): klipy z partii 6
JOBS += [
 ("VR296_doswiadczenie", "kr_kucharz_ale_fryzjer", ["Rozmowa o pracę:", "*ma pan doświadczenie?* 💼", "Ja:"], K, 0),
 ("VR297_sasiad_sylwester", "goniec_fajerwerki_ewolucja", ["Mój *sąsiad*", "co roku w *sylwestra* 🎆"], K, 0.25),
 ("VR298_zwiedzila_swiat", "mtb_bialy_dom_pod_straszynem", ["Koleżanka: zwiedziłam", "*cały świat* 🌍", "Też ona:"], K, 0.25),
 ("VR299_tydzien_w_anglii", "mtb_piwnica_under", ["Kumpel po *tygodniu*", "*pracy w Anglii* 😎"], K, 0.55),
 ("VR300_nic_nie_kupuje", "krolowa_buty_za_10_tysiecy", ["Dziewczyna: ja *prawie nic*", "*sobie nie kupuję* 😇", "Też ona:"], K, 0.25),
 ("VR301_stare_zdjecia", "wojewodzki_bylem_brzydki_teraz_przystojny", ["Ja, gdy Facebook pokazuje", "*zdjęcia sprzed 10 lat* 📸"], K, 0.25),
]
# runda 18 (23.12): poprawione napisy po uwagach widzow
JOBS += [
 ("VR302_kocha_zwierzeta", "goniec_fajerwerki_ewolucja", ["Sąsiad: ja *kocham zwierzęta* 🐶", "Też on w *sylwestra:*"], K, 0.25),
 ("VR303_zdjecia_mama", "wojewodzki_bylem_brzydki_teraz_przystojny", ["Ja, gdy *mama* pokazuje", "moje *stare zdjęcia* 📸"], K, 0.25),
 ("VR304_zapomnial_polskiego", "mtb_piwnica_under", ["Kumpel po tygodniu w Anglii:", "*zapomniałem polskiego* 😎"], K, 0.55),
 ("VR305_cv_prawda", "kr_kucharz_ale_fryzjer", ["Gdy w CV *trochę*", "*podkoloryzowałeś* 💼"], K, 0),
]
# runda 19 (23.12): klipy z partii 7
JOBS += [
 ("VR306_nie_zazdrosna", "mohamed_pracowalem_tylko_w_turystyce", ["Kumpel: moja *w ogóle*", "*nie jest zazdrosna* 😇", "Też on:"], K, 0.3),
 ("VR307_12_lat_angielskiego", "mtb_can_i_help_me", ["Angielski po *12 latach*", "*nauki w szkole* 🎓"], K, 0.35),
 ("VR308_dobry_z_geografii", "mtb_nepal_miasto_neapol_panstwo", ["Kumpel: z geografii", "miałem *same piątki* 🌍", "Też on:"], K, 0.4),
 ("VR309_jak_poszlo", "zalecki_byl_lepszy_i_tyle", ["Mama: i *jak poszedł*", "*egzamin?* 📚", "Ja:"], K, 0.2),
 ("VR310_tydzien_silowni", "nasi_w_mundurach_wegle_w_miesie", ["Kumpel po *tygodniu na siłowni*", "uczy mnie *o diecie* 💪"], K, 0.2),
]
# runda 21 (23.12): klipy z partii 8 i poprawiony egzamin
JOBS += [
 ("VR311_tata_obiad", "kr_krupnik_nie_pamietam_kiedy_jadlem", ["Mama: dziś *tata*", "*robi obiad* 🍲", "Tata:"], K, 0.0),
 ("VR312_nocna_zmiana", "kr_swoje_zrobilem_tylko_tyle", ["Ja do szefowej po", "*jednej nocnej zmianie* 😮‍💨"], K, 0.0),
 ("VR313_pod_kebabem", "kr_restauracja_jest_nieczynna", ["Ja o 3 w nocy", "*pod kebabem* 🥙"], K, 0.0),
 ("VR314_mama_na_5_minut", "kr_tam_gdzie_brudno_jest_brudno", ["Mama wpada *na 5 minut*", "*do mojego mieszkania* 🧹"], K, 0.0),
 ("VR315_po_randce", "kr_najmilsza_czesc_wieczoru", ["Ona po", "*pierwszej randce* 😬"], K, 0.0),
 ("VR316_egzamin_oblany", "zalecki_byl_lepszy_i_tyle", ["Mama: i *jak egzamin?* 📚", "Ja, który *właśnie oblałem*:"], K, 0.2),
]
# runda 23 (tura 5, partia 1)
JOBS += [
("VR317_caly_rok", "kr_grazynka_umiem_upadac", ["Mój *cały 2026 rok*", "w 10 sekund 🫠"], K, 0.0),
("VR318_glupi_pomysl", "kr_nie_byly_glupie_byly_kretynskie", ["Mąż: miałem *głupi pomysł* 🤦", "Żona:"], K, 0.15),
("VR319_od_stycznia_zdrowo", "kr_schab_schab_schab_beda_ryby", ["Ja: *od stycznia dieta* 🥗", "Też ja:"], K, 0.0),
("VR320_zrobisz_mine", "kr_zmien_twarz", ["Mama, gdy przy stole", "*zrobisz minę* 🙄"], K, 0.0),
("VR321_od_stycznia_biegamy", "taskmaster_bieganie_bez_celu", ["Kumpela: *od stycznia*", "*biegamy!* 🏃 Ja:"], K, 0.0),
("VR322_umylem_naczynia", "kr_nie_uzywasz_plynu_w_zyciu", ["Mąż: kochanie,", "*umyłem naczynia* 🍽️"], K, 0.0),
]
# runda 24: te same klipy, prostsze napisy
JOBS += [
("VR323_dzis_ryba", "kr_schab_schab_schab_beda_ryby", ["Mama: dziś na obiad", "*ryba* 🐟 Ja:"], K, 0.0),
("VR324_szefowa_mina", "kr_zmien_twarz", ["Szefowa, gdy w pracy", "*zrobisz minę* 🙄"], K, 0.0),
("VR325_mamo_umylem", "kr_nie_uzywasz_plynu_w_zyciu", ["Ja: mamo,", "*umyłem naczynia* 🍽️"], K, 0.0),
]
# runda 25 (tura 5, partia 2)
JOBS += [
("VR326_nie_dopinam", "pns_to_nie_nadwaga", ["Ja po świętach, gdy", "*nie dopinam kurtki* 🥟"], K, 0.0),
("VR327_mily_dla_zony", "player_zona_dobrze_wyglada_i_madra", ["Kiedy chciałeś być", "*miły dla żony* 😬"], K, 0.0),
("VR328_rozmowa_z_kotem", "gogglebox_kot_opowie_na_dzielnicy", ["Każdy, kto *rozmawia*", "*ze swoim kotem* 🐈"], K, 0.1),
("VR329_moge_cos_powiedziec", "pns_nikogo_nie_interesuje_twoje_zdanie", ["On: *mogę coś powiedzieć?*", "Ona:"], K, 0.0),
("VR330_ogrzewanie", "kr_za_zimno_tylek_marznie", ["Goście, odkąd *sam płacę*", "*za ogrzewanie* 🥶"], K, 0.0),
]
# runda 26: poprawki po rundzie 25
JOBS += [
("VR331_zimno_u_mnie", "kr_za_zimno_tylek_marznie", ["Mama u mnie, odkąd *sam*", "*płacę za ogrzewanie* 🥶"], K, 0.0),
("VR332_kot_oglada", "gogglebox_kot_opowie_na_dzielnicy", ["Gdy przy kocie leci", "*coś dla dorosłych* 🙈"], K, 0.1),
]
# runda 28: klipy z tury 5, partia 3 (wyciete kadry bez napisow stacji)
JOBS += [
("VR334_tata_zima", "tusk_gipsu_kadr", ["Tata, gdy *wychodzisz*", "*z domu zimą* 🥶"], K, 0),
("VR335_kasa_grudzien", "wellman_leje_kadr", ["Kasa *z mojego konta*", "*w grudniu* 💸"], K, 0),
("VR336_nakrzyczal_na_psa", "ddtvn_edward_kadr", ["Tata, jak *nakrzyczy*", "*na psa* 🐶"], K, 0),
]
# runda 29: poprawione napisy po rundzie 28
JOBS += [
("VR337_piec_sekund_po", "ddtvn_edward_kadr", ["Tata *5 sekund* po tym,", "jak *nakrzyczał na psa* 🐶"], K, 0),
("VR338_wydatki_kapie_leje", "wellman_leje_kadr", ["Moje wydatki w grudniu:", "*kapie, kapie…* 💸"], K, 0),
]
# runda 30: tura 6, partia 1
JOBS += [
("VR339_mama_cena", "goralka_torebka_za_7_i_pol_tysiaca", ["Mama, jak zobaczy,", "*ile to kosztuje* 💸"], K, 0.15),
("VR340_wujek_talent", "pns_talent_kadr", ["Wujek *po trzecim*", "*kieliszku* 🕺"], K, 0),
("VR341_uczylem_sie", "mtb_kontynenty_zadnych", ["Kumpel: *uczyłem się*", "*całą noc* 📚"], K, 0.1),
("VR342_tak_samo", "gogglebox_dziecko_polknie_5_zlotych", ["Mama: *kocham was*", "*wszystkich tak samo* 🥰"], K, 0.48),
("VR343_babcia_co_u_mnie", "po_70_znalazlam_chlopaka", ["Babcia: co u mnie?", "*nic nowego* 👵"], K, 0.32),
("VR344_mozg_laduje", "paradise_barberka_prawniczka_odmiana", ["Kiedy *mózg się zawiesi*", "w połowie zdania 🧠"], K, 0.32),
]
# runda 31: poprawione napisy
JOBS += [
("VR345_wujek_karate", "pns_talent_kadr", ["Wujek: kiedyś", "*trenowałem karate* 🥋"], K, 0),
("VR346_cena_w_galerii", "goralka_torebka_za_7_i_pol_tysiaca", ["Ja, jak zobaczę *cenę*", "*w galerii* 💸"], K, 0.15),
]
# runda 32: tura 6, partie 2 i 3
JOBS += [
("VR348_nie_przytylem", "ddtvn_stroj_pasuje_do_ksztaltu_glowy", ["Ja po świętach:", "*nic nie przytyłem* 😌"], K, 0.35),
("VR349_komplement", "ddtvn_delikatne_dlonie_odsniezam_w_rekawiczkach", ["Facet, jak dostanie", "*jeden komplement* 😳"], K, 0.5),
("VR350_umiem_zagadac", "ddtvn_jak_tam_tygrysico_elegantko", ["Kumpel: *ja umiem*", "*zagadać do kobiet* 😎"], K, 0.3),
("VR351_drugi_dzien_swiat", "pns_ile_sie_nazarlas_pizzy", ["Małżeństwo", "*w drugi dzień świąt* 🎄"], K, 0.42),
]
# runda 33: poprawiony napis
JOBS += [
("VR352_tata_flirt", "ddtvn_jak_tam_tygrysico_elegantko", ["Tata myśli, że", "*nadal umie flirtować* 😎"], K, 0.3),
]
# runda 34: klipy z tury 7; szosty element = (y, wysokosc wycinka, szerokosc na ekranie)
JOBS += [
("VR353_sylwester_30", "viki_sylwester_kadr", ["Sylwester", "*po trzydziestce* 🎆"], K, 0.0, (0, 700, 760)),
("VR354_listonosz", "wisniewski_na_pana_trzeba_zasluzyc", ["Mówisz listonoszowi", "*„dzień dobry panu”* 📬"], K, 0.0, (80, 780, 720)),
("VR355_babcia_kuchnia", "kr_vegeta_wiecej_niz_grzech", ["Babcia ocenia", "*twoją kuchnię* 👵"], K, 0.12, (100, 740, 760)),
]
# runda 35: poprawione napisy
JOBS += [
("VR358_obciach_klasa", "viki_sylwester_kadr", ["Sylwester:", "*obciach czy klasa?* 🎆"], K, 0.0, (0, 700, 760)),
("VR359_tesciowa_u_ciebie", "kr_vegeta_wiecej_niz_grzech", ["Teściowa *pierwszy raz*", "*w twojej kuchni* 😬"], K, 0.12, (100, 740, 760)),
]
# runda 36
JOBS += [
("VR360_dieta_od_stycznia", "kr_jedzenie_po_20_konieczne", ["Moja *dieta*", "*od stycznia* 🥗"], K, 0.12, (100, 740, 760)),
]
# runda 38 (tura 8 klipow)
JOBS += [
("VR361_nie_zmuszaj_mnie", "pulkownik_kto_cie_zmusil_do_wloska", ["Mama, gdy mówię:", "*nie zmuszaj mnie* 😤"], K, 0.12, (20, 740, 760)),
("VR362_obiad_z_tiktoka", "kr_toskania_kadr", ["Mama próbuje", "*mój obiad z TikToka* 🍝"], K, 0.12, (60, 740, 760)),
("VR363_ja_1_stycznia", "kr_golonka_kadr", ["Ja *1 stycznia* 🥴"], K, 0.12, (0, 590, 860)),
("VR364_dorobic_sie_2027", "tvn_pierwszy_milion_po_ciotce", ["Jak *dorobić się*", "w 2027 roku 💸"], K, 0.12, (50, 740, 760)),
("VR365_tata_prawko", "milionerzy_zdawalem_w_czasach_heraklesa", ["Tata, gdy *oblałem*", "egzamin na prawko 🚗"], K, 0.12, (0, 545, 860)),
("VR366_juz_wychodze", "eska_malzenstwo_zawsze_5_minutek", ["Dziewczyna:", "*już wychodzę!* 🙄"], K, 0.12, (60, 740, 760)),
]
# runda 39: poprawione napisy
JOBS += [
("VR367_ona_juz_wychodze", "eska_malzenstwo_zawsze_5_minutek", ["Ona: *już wychodzę!*", "Też ona: 🙄"], K, 0.12, (60, 740, 760)),
("VR368_motywacja", "kr_golonka_kadr", ["Moja *motywacja*", "*w styczniu* 🥴"], K, 0.12, (0, 590, 860)),
("VR369_plan_na_milion", "tvn_pierwszy_milion_po_ciotce", ["Mój plan na", "*pierwszy milion* 💸"], K, 0.12, (50, 740, 760)),
("VR370_tata_zdawal", "milionerzy_zdawalem_w_czasach_heraklesa", ["Tata opowiada, jak", "*on zdawał prawko* 🚗"], K, 0.12, (0, 545, 860)),
]
# runda 40 (tura 9 klipow)
JOBS += [
("VR371_maz_szuka_masla", "ddtvn_polka_kadr", ["Mąż szuka *masła*", "*w lodówce* 🧈"], K, 0.12, (0, 498, 860)),
("VR372_od_stycznia_oszczedzam", "eska_kto_wydaje_na_glupoty_lubie_zakupy", ["Ona: od stycznia", "*oszczędzam!* 🤡"], K, 0.12, (60, 740, 760)),
("VR373_pierwszy_dzien_w_pracy", "tvn_udawaj_ze_to_czesc_planu", ["Ja, *pierwszy dzień*", "w nowej pracy 🫡"], K, 0.12, (100, 740, 760)),
("VR374_idziemy_na_spacer", "dama_nie_mam_butow_na_takie_miejsca", ["Ona, gdy mówisz:", "*chodź na spacer* 🥾"], K, 0.12, (60, 740, 760)),
("VR375_obiad_u_tesciowej", "eska_tesciowa_to_kupne_czy_mrozone", ["Pierwszy obiad", "*u teściowej* 😬"], K, 0.12, (20, 740, 760)),
]
# runda 41: poprawione napisy
JOBS += [
("VR376_smakuje", "eska_tesciowa_to_kupne_czy_mrozone", ["Teściowa: *smakuje?*", "Zięć: 😬"], K, 0.12, (20, 740, 760)),
("VR377_na_wies", "dama_nie_mam_butow_na_takie_miejsca", ["*Zabierz ją na wieś*,", "mówili 👠"], K, 0.12, (60, 740, 760)),
("VR378_szef_pyta", "tvn_udawaj_ze_to_czesc_planu", ["Szef pyta, czy *ogarniam*.", "Ja: 🫡"], K, 0.12, (100, 740, 760)),
("VR379_kto_wydaje", "eska_kto_wydaje_na_glupoty_lubie_zakupy", ["Gdzie *znika*", "*nasza wypłata* 💸"], K, 0.12, (60, 740, 760)),
]
# 24.12: wzor z prawdziwego hitu (krotko, ciuchy + wyplata), bez symulacji
JOBS += [
("VR380_cala_wyplata_na_kurtke", "tvn_udawaj_ze_to_czesc_planu", ["Ja, gdy *cała wypłata*", "poszła na *kurtkę* 🧥"], K, 0.12, (100, 740, 760)),
("VR381_piec_minut_po_wyplacie", "eska_kto_wydaje_na_glupoty_lubie_zakupy", ["Ona *5 minut*", "*po wypłacie* 💸"], K, 0.12, (60, 740, 760)),
]
# 24.12: tura 10 klipow, ciuchy i pieniadze
JOBS += [
("VR382_ile_za_kurtke", "glen_ile_wydales_pytanie_do_banku", ["Mama: *ile dałeś*", "*za tę kurtkę?* 🧥"], K, 0.12, (60, 700, 800)),
("VR383_nic_mi_nie_kupuj", "wieniawa_bizuteria_ubrania_torebki", ["Ona: *nic mi*", "*nie kupuj* 🙄"], K, 0.12, (60, 740, 760)),
("VR384_konto_zero", "burnat_lubie_shopping_all_the_time", ["Na koncie: *0 zł*", "Ja: 🛍"], K, 0.12, (0, 466, 860)),
]
sel = sys.argv[1] if len(sys.argv) > 1 else ""
for job in JOBS:
    name, src, caps = job[:3]
    if sel not in name: continue
    if os.environ.get('VR_ONLY') and name.split('_')[0] not in os.environ['VR_ONLY'].split(','): continue
    sp = os.path.join(ROOT, job[3], src + ".mp4") if len(job) > 3 else os.path.join(SRC, src + ".mp4")
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", sp], capture_output=True, text=True).stdout)
    pre = None
    if len(job) > 3 and job[3] == K:
        W0, H0 = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", sp], capture_output=True, text=True).stdout.strip().split(",")[:2])
        if len(job) > 5:
            y0, hh, w = job[5]; h = int(hh * w / W0 / 2) * 2; x = y = 0; pre = f"crop={W0}:{hh}:0:{y0},scale={w}:{h}"
        elif H0 > W0 * 1.1:
            w = h = 900; x = y = 0; pre = f"crop={W0}:{W0}:0:{int((H0 - W0) * job[4])},scale=900:900"
        else:
            w = 900 if H0 > W0 * 0.8 else 1080; h = int(H0 * w / W0 / 2) * 2; x = y = 0; pre = f"scale={w}:{h}"
    elif len(job) > 5:
        cy, chh = job[5]; w = 900 if chh > 1000 else 1080; h = int(chh * w / 1080 / 2) * 2; x = y = 0; pre = f"crop=1080:{chh}:0:{cy},scale={w}:{h}"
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
