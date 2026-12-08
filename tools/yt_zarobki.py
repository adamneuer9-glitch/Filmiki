#!/usr/bin/env python3
"""Seria YouTube „zarabianie na Vinted” (@vint3dziaarzz) – Remotion `Zarobki` + lektor Azure (jak YT1–YT5).
Teksty: scenariusze z 7.12.2026; zdania z polami [UZUPEŁNIJ] wycięte, kwoty tylko ze zrzutów w rolki/ekrany_wlasne.
Usage: yt_zarobki.py portfel gucci top5 zarobki"""
import json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import yt_azure as AZ

ROOT = "/home/user/Filmiki"
RM = f"{ROOT}/remotion"
PUB = f"{RM}/public/zarobki"
OUT = f"{ROOT}/rolki/yt"
E = f"{ROOT}/rolki/ekrany_wlasne"
GAP = 0.28
RED, YEL, GREEN, WHITE = "#e11d2e", "#ffd400", "#16a34a", "white"

# skrót -> plik zrzutu (P = iPhone 5.12, A = Android 6.12)
SHOTS = {
    "P02": "0512_portfel_zakupy/02_profil_portfel_4995zl.png",
    "P03": "0512_portfel_zakupy/03_portfel_potwierdz_tozsamosc.png",
    "P04": "0512_portfel_zakupy/04_zamowienia_kupione_w_toku_a.png",
    "P11": "0512_portfel_zakupy/11_polo_rl_sweter_karmel_20zl.png",
    "P16": "0512_portfel_zakupy/16_sprzedane_zakonczone_massimo_gucci_polo.png",
    "P17": "0512_portfel_zakupy/17_sprzedane_zakonczone_prada_polo.png",
    "P19": "0512_portfel_zakupy/19_sprzedane_zakonczone_vagabond_dg_prada.png",
    "P20": "0512_portfel_zakupy/20_sprzedane_polo_bear_399zl.png",
    "A02": "0612_android_zakupy_sprzedaze/02_kupione_w_toku_patagonia_northface_stussy.jpg",
    "A06": "0612_android_zakupy_sprzedaze/06_sprzedane_zakonczone_prada_400_northface_450_500zl.jpg",
    "A08": "0612_android_zakupy_sprzedaze/08_kupione_raf_simons_42zl.jpg",
    "A09": "0612_android_zakupy_sprzedaze/09_kupione_missoni_kamizelka_4zl.jpg",
    "A13": "0612_android_zakupy_sprzedaze/13_kupione_gucci_kurtka_49zl.jpg",
    "A19": "0612_android_zakupy_sprzedaze/19_portfel_553zl_oczekujace_2758zl.jpg",
    "A20": "0612_android_zakupy_sprzedaze/20_sprzedane_zakonczone_lv_479_rl_339_northface_500_550zl.jpg",
    "A21": "0612_android_zakupy_sprzedaze/21_sprzedane_zakonczone_780_stone_island_310_prada_225zl.jpg",
    "A23": "0612_android_zakupy_sprzedaze/23_sprzedane_zakonczone_magma_649_plecak_170_northface_426_applewatch_300zl.jpg",
    "A24": "0612_android_zakupy_sprzedaze/24_sprzedane_zakonczone_iphone12_480_stone_island_746zl.jpg",
    "A25": "0612_android_zakupy_sprzedaze/25_wlasne_ogloszenia_wyswietlenia_polubienia.jpg",
    "A26": "0612_android_zakupy_sprzedaze/26_spor_kupujacy_odrzucil_zwrot_90zl.jpg",
}


def prep():
    os.makedirs(f"{PUB}/shots", exist_ok=True)
    from PIL import Image, ImageFilter
    for k, f in SHOTS.items():
        out = f"{PUB}/shots/{k}.jpg"
        if os.path.exists(out):
            continue
        im = Image.open(f"{E}/{f}").convert("RGB")
        if k == "A25":  # login konta na górze ekranu – zamazać
            w, h = im.size
            box = (int(w * 0.12), int(h * 0.04), int(w * 0.85), int(h * 0.105))
            im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(22)), box[:2])
        im.save(out, quality=92)
    if not os.path.exists(f"{PUB}/music.mp3"):
        shutil.copy(f"{ROOT}/rolki/muzyka/lofi_vs_2.mp3", f"{PUB}/music.mp3")


def B(text, shot=None, focus=None, big=None, tag=None, sub=None, color=None, fx=None):
    d = {"text": text}
    if shot: d["shot"] = f"zarobki/shots/{shot}.jpg"
    for k, v in (("focus", focus), ("fx", fx), ("big", big), ("tag", tag), ("sub", sub), ("color", color)):
        if v is not None: d[k] = v
    return d


FILMS = {
    # Film 5 – zablokowany portfel (najmocniejszy temat, publikacja jako pierwszy)
    "portfel": dict(out="YTZ1_portfel_4995_zablokowany", lines=[
        B("Prawie pięć tysięcy złotych w portfelu na Vinted.", "P02", 0.27, "4 995,88 zł", "Portfel Vinted", fx=1),
        B("I jeden komunikat. Potwierdź swoją tożsamość.", "P03", 0.47, "ZABLOKOWANE", "Komunikat", color=RED),
        B("Dopóki tego nie zrobisz, nie wypłacisz ani złotówki."),
        B("Pokażę, dlaczego tak się dzieje i jak ustawić konto, żeby ciebie to nie spotkało.", tag="Zostań do końca"),
        B("A na końcu powiem, czego nigdy nie robić, bo można stracić wszystko."),
        B("Najpierw dlaczego. Vinted nie robi tego złośliwie.", tag="Dlaczego?", big="WERYFIKACJA", color=YEL),
        B("Pieniędzmi w portfelu zarządza operator płatności. Przy większych kwotach musi sprawdzić, kim jesteś."),
        B("Im więcej sprzedajesz, tym szybciej o to zapyta."),
        B("Jest też druga pułapka. Kwota, którą widzisz, to nie zawsze kwota, którą możesz wypłacić.", "A19", 0.24, "553 zł", "Dostępne"),
        B("Tu dostępne jest pięćset pięćdziesiąt trzy złote."),
        B("A oczekujące to dwa tysiące siedemset pięćdziesiąt osiem złotych.", focus=0.14, fx=1, big="2 758,80 zł", tag="Oczekujące", color=YEL),
        B("Te pieniądze czekają, aż kupujący odbierze paczkę i potwierdzi, że wszystko jest w porządku."),
        B("Teraz trzy rzeczy, które robisz od razu.", "P02", 0.27, "3 KROKI", "Co robić", fx=1),
        B("Jeden. Potwierdź tożsamość, zanim uzbierasz dużą kwotę. Wtedy nic cię nie zaskoczy.", big="1", sub="Potwierdź od razu"),
        B("Dwa. Imię, nazwisko i konto bankowe muszą się zgadzać z dowodem osobistym.", big="2", sub="Dane jak w dowodzie"),
        B("Trzy. Wypłacaj regularnie. Nie trzymaj wszystkiego w portfelu.", "A19", 0.52, "3", sub="Wypłacaj regularnie"),
        B("I obiecana rzecz. Nie zakładaj drugiego konta, żeby to obejść.", "P03", 0.47, "NIE", "Nigdy", sub="Drugie konto", color=RED),
        B("Vinted może połączyć konta po urządzeniu i danych. Wtedy możesz stracić oba, razem z pieniędzmi."),
        B("Masz teraz zablokowany portfel? Napisz w komentarzu, jaki widzisz komunikat. Odpiszę, co z tym zrobić.", "P02", 0.27, "NAPISZ", "W komentarzu", fx=1, sub="Jaki masz komunikat", color=YEL),
        B("A w następnym filmie pokażę, jak kupuję markowe rzeczy za kilkadziesiąt złotych."),
    ]),
    # Film 1 – okazje (Gucci 49 zł)
    "gucci": dict(out="YTZ2_kurtka_gucci_49zl_okazje", lines=[
        B("Kurtka Gucci. Czterdzieści dziewięć złotych.", "A13", 0.90, "49 zł", "Kurtka Gucci"),
        B("Kupiona na Vinted. I to nie jest fart."),
        B("Kamizelka Missoni za cztery złote pięćdziesiąt.", "A09", 0.92, "4,53 zł", "Missoni"),
        B("Raf Simons za czterdzieści dwa.", "A08", 0.92, "42,20 zł", "Raf Simons"),
        B("Sweter Ralph Lauren za dwadzieścia.", "P11", 0.78, "20 zł", "Ralph Lauren"),
        B("Pokażę cztery zasady, dzięki którym znajdziesz takie okazje.", big="4 ZASADY", tag="Zostań do końca", color=YEL),
        B("Czwarta jest najważniejsza, bo bez niej kupisz podróbkę."),
        B("Zasada pierwsza. Nie szukaj po polsku.", "P04", 0.25, "1", "Zasada", sub="Nie szukaj po polsku"),
        B("Zobacz tytuły tych zakupów. To nie jest polski."),
        B("Po polsku każdy wpisuje: bluza Ralph Lauren. Tam jest największa konkurencja."),
        B("Sprzedający z innych krajów piszą w swoim języku. Wpisz markę i słowo w ich języku, a trafisz na oferty, których prawie nikt nie widzi.", "A02", 0.67, sub="Marka + obce słowo"),
        B("Na przykład kurtka to po szwedzku jacka, po duńsku jakke, a po fińsku takki.", big="jacka · jakke · takki", color=YEL),
        B("Zasada druga. Sortuj od najnowszych.", "P04", 0.25, "2", "Zasada", sub="Od najnowszych"),
        B("Dobra okazja wisi kilka minut. Jeśli ogłoszenie ma już dwadzieścia polubień, ktoś był szybszy."),
        B("Zasada trzecia. Słabe zdjęcie to często dobra cena.", "A09", 0.40, "3", "Zasada", sub="Słabe zdjęcia"),
        B("Ciemne zdjęcie, krótki opis. Ktoś sprząta szafę i nie sprawdza, ile to jest warte."),
        B("I zasada czwarta, najważniejsza. Zanim kupisz, poproś o zdjęcie metki i wszywki.", "A13", 0.45, "4", "Najważniejsza", sub="Metka i wszywka", color=RED),
        B("Jeśli sprzedający nie chce ich pokazać, odpuść. Tania podróbka to nie okazja, tylko strata."),
        B("W następnym filmie pokażę, za ile takie rzeczy potem schodzą.", "A21", 0.26, "780 zł", "W następnym filmie"),
        B("A teraz napisz w komentarzu MARKI, a podeślę listę marek, których warto szukać.", big="MARKI", tag="Napisz w komentarzu", color=YEL),
    ]),
    # Film 4 – co schodzi drogo (780 zł)
    "top5": dict(out="YTZ3_sprzedane_780zl_top5", lines=[
        B("Siedemset osiemdziesiąt złotych. Jedna rzecz, jedna paczka.", "A21", 0.26, "780 zł", "Sprzedane"),
        B("Pokażę pięć rzeczy, które sprzedały się najdrożej, i co mają wspólnego.", big="TOP 5", color=YEL),
        B("A na końcu kurtkę, która sprzedała się trzy razy.", tag="Zostań do końca"),
        B("Numer pięć. Sweter Ralph Lauren z misiami, nowy z metką. Trzysta dziewięćdziesiąt dziewięć złotych.", "P20", 0.78, "399 zł", "#5 Ralph Lauren"),
        B("Numer cztery. Trampki Louis Vuitton z pudełkiem. Czterysta siedemdziesiąt dziewięć.", "A20", 0.32, "479 zł", "#4 Louis Vuitton"),
        B("Numer trzy. Kurtka The North Face Magma. Sześćset czterdzieści dziewięć.", "A23", 0.34, "649 zł", "#3 The North Face"),
        B("Numer dwa. Kurtka Stone Island. Siedemset czterdzieści sześć.", "A24", 0.45, "746,10 zł", "#2 Stone Island"),
        B("I numer jeden. Siedemset osiemdziesiąt złotych za jedną rzecz.", "A21", 0.26, "780 zł", "#1"),
        B("Co je łączy? Trzy rzeczy.", big="3 RZECZY", tag="Co je łączy?", color=YEL),
        B("Po pierwsze marka, którą ludzie wpisują w wyszukiwarkę po nazwie.", "A23", 0.34, "1", sub="Marka"),
        B("Po drugie stan. Nowe z metką albo prawie nowe.", "P20", 0.35, "2", sub="Stan"),
        B("Po trzecie sezon. Puchowe kurtki najlepiej schodzą jesienią i zimą, a nie w maju.", "A06", 0.65, "3", sub="Sezon"),
        B("Zobacz też różnicę w ogłoszeniach.", "A25", 0.65, tag="Ogłoszenia"),
        B("To za pięćset czterdzieści dziewięć złotych ma trzysta czterdzieści sześć wyświetleń i dziewięćdziesiąt polubień.", big="346", tag="Ogłoszenie 549 zł", sub="Wyświetleń"),
        B("To za sto dziewięćdziesiąt dziewięć ma tylko dwadzieścia cztery wyświetlenia.", focus=0.25, big="24", tag="Ogłoszenie 199 zł", color=RED),
        B("Tańsze nie znaczy lepsze. Liczy się marka i to, czego ludzie szukają."),
        B("I obiecana kurtka. The North Face Nuptse.", "A06", 0.65, "3×", "The North Face Nuptse", sub="Ten sam model"),
        B("Czterysta pięćdziesiąt. Pięćset. Czterysta dziewięćdziesiąt dziewięć. Ten sam model, trzy sprzedaże.", big="450 · 500 · 499 zł"),
        B("Napisz w komentarzu LISTA, a podeślę marki, które sprzedają się najdrożej.", big="LISTA", tag="Napisz w komentarzu", color=YEL),
    ]),
    # Film 2 – portfel: sprzedaż to nie zysk (bez kwot dziennych/miesięcznych – brak danych)
    "zarobki": dict(out="YTZ4_portfel_sprzedaz_to_nie_zysk", lines=[
        B("Cztery tysiące dziewięćset dziewięćdziesiąt pięć złotych. Tyle mam w portfelu na Vinted.", "P02", 0.27, "4 995,88 zł", "Mój portfel Vinted", fx=1),
        B("Pokażę, skąd się to wzięło. I czego ludzie od tysiąca złotych dziennie ci nie mówią."),
        B("Na końcu powiem, dlaczego ta liczba to nie jest zysk.", tag="Zostań do końca"),
        B("To są moje zakończone sprzedaże. Płaszcz Massimo Dutti za trzysta czterdzieści trzy złote.", "P16", 0.42, "343,17 zł", "Massimo Dutti"),
        B("Kurtka Prada za czterysta trzydzieści jeden.", "P19", 0.71, "431,08 zł", "Kurtka Prada"),
        B("Sweter Ralph Lauren za sto pięćdziesiąt.", "P17", 0.79, "150 zł", "Ralph Lauren"),
        B("Przy każdej ten sam dopisek: osoba kupująca przyjęła przedmiot. Dopiero wtedy pieniądze wpadają do portfela.", sub="Kupujący przyjął"),
        B("Teraz druga strona. Żeby coś sprzedać, najpierw to kupuję.", "P04", 0.25, "ZAKUPY", "Druga strona", color=YEL),
        B("Tu siedemdziesiąt złotych. Tu sześćdziesiąt pięć. Tu pięćdziesiąt trzy.", big="70 · 65 · 53 zł", color=YEL),
        B("Portfel pokazuje sprzedaż, a nie zysk. Od każdej kwoty trzeba odjąć cenę zakupu.", big="TO NIE ZYSK", color=RED),
        B("Druga rzecz. Pieniądze, których nie możesz ruszyć.", "A19", 0.24, "553 zł", "Dostępne"),
        B("Dostępne pięćset pięćdziesiąt trzy. Oczekujące dwa tysiące siedemset pięćdziesiąt osiem.", focus=0.14, fx=1, big="2 758,80 zł", tag="Oczekujące", color=YEL),
        B("Oczekujące czekają, aż kupujący odbierze paczkę."),
        B("A czasem Vinted prosi o potwierdzenie tożsamości i wtedy nie wypłacisz nic.", "P03", 0.47, "ZABLOKOWANE", "Weryfikacja", color=RED),
        B("Trzecia rzecz. Spory.", "A26", 0.48, "90 zł", "Zwrot odrzucony", color=RED),
        B("Tu kupujący odrzucił propozycję zwrotu dziewięćdziesięciu złotych. To też jest część tej pracy."),
        B("Więc uczciwie. Da się na tym zarobić. Ale portfel to nie zysk, a Vinted to praca, a nie przycisk.", "P02", 0.27, "TO PRACA", "Uczciwie", fx=1),
        B("Napisz w komentarzu PORTFEL, jeśli chcesz zobaczyć cały miesiąc dzień po dniu.", big="PORTFEL", tag="Napisz w komentarzu", color=YEL),
    ]),
}


def build(name):
    F = FILMS[name]
    d = f"{PUB}/{name}"
    os.makedirs(d, exist_ok=True)
    t, lines = 0.15, []
    for i, b in enumerate(F["lines"]):
        p = f"{d}/l{i}.mp3"
        AZ.tts(b["text"], p)
        du = AZ.dur(p)
        lines.append({**b, "audio": f"zarobki/{name}/l{i}.mp3", "start": round(t, 3), "end": round(t + du, 3)})
        t += du + GAP + (0.35 if any(k in F["lines"][min(i + 1, len(F['lines']) - 1)] for k in ("shot",)) else 0)
    total = round(t + 1.2, 3)
    props = {"lines": lines, "total": total, "music": "zarobki/music.mp3", "handle": os.environ.get("HANDLE", "@vint3dziaarzz")}
    pj = f"{d}/props.json"
    json.dump(props, open(pj, "w"), ensure_ascii=False)
    if os.environ.get("NORENDER"):
        print(name, total); return
    raw = f"{d}/_render.mp4"
    subprocess.run(["npx", "remotion", "render", "src/index.ts", "Zarobki", raw, f"--props={pj}", "--log=error", "--concurrency=4"], cwd=RM, check=True)
    out = f"{OUT}/{F['out']}{os.environ.get('SUFFIX', '')}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    os.remove(raw)
    print(name, f"{total:.1f} s", out)


if __name__ == "__main__":
    prep()
    for n in sys.argv[1:]:
        build(n)
