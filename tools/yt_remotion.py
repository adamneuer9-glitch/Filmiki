#!/usr/bin/env python3
"""Filmy YouTube 16:9 renderowane w Remotion (remotion/src/Explainer.tsx) z lektorem Azure (pl-PL-Grant:MAI-Voice-2.1).
Python: TTS zdań -> czasy -> props JSON -> `npx remotion render`. Ekrany: prawdziwe nagrania właściciela (oczyszczone).
Usage: yt_remotion.py dac7 oszustwa spor"""
import json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import yt_azure as AZ

ROOT = "/home/user/Filmiki"
RM = f"{ROOT}/remotion"
PUB = f"{RM}/public"
SRC = os.environ.get("SRC", "/tmp/claude-0/-home-user-Filmiki/ee26e793-17ca-545e-964e-6f6ce45050cc/scratchpad")
OUT = f"{ROOT}/rolki/yt"
GAP = 0.3
YEL, RED, GREEN, BLUE, PURPLE = "#ffd600", "#e8202c", "#3cd278", "#4aa3ff", "#a96eff"

# czyste wersje nagrań (1080x1920, stare napisy zamazane)
SOURCES = {
    "blokada_konto": ("sr/blokada.mp4", 0.0, 6.0, True),
    "blokada_wyplata": ("sr/blokada.mp4", 7.0, 13.0, True),
    "portfel": ("sr/portfel_home3.mp4", 0.0, 4.4, False),
    "kupione": ("sr/kupione.mp4", 0.0, 9.0, False),
    "sprzedane": ("sr/jpg.mp4", 3.5, 9.2, False),
    "profil": ("sr/home2_profil.mp4", 0.0, 7.0, False),
}


def prep_sources():
    os.makedirs(f"{PUB}/src", exist_ok=True)
    for name, (f, a, b, blur) in SOURCES.items():
        out = f"{PUB}/src/{name}.mp4"
        if os.path.exists(out):
            continue
        vf = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30"
        if blur:
            vf += ",split[a][b];[b]crop=1080:400:0:1130,boxblur=25:3[bl];[a][bl]overlay=0:1130"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a}", "-t", f"{b - a}", "-i", f"{SRC}/{f}", "-an",
                        "-filter_complex", vf + ",format=yuv420p", "-c:v", "libx264", "-crf", "21", out], check=True)
    # anonimizowane screeny (czat z grupy, weryfikacja)
    from PIL import Image, ImageDraw, ImageFilter
    if not os.path.exists(f"{PUB}/src/czat_zwrot.png"):
        im = Image.open(f"{SRC}/screeny/s4_audiovin_1.jpg").convert("RGB")
        d = ImageDraw.Draw(im)
        for b in [(170, 90, 400, 150), (165, 372, 330, 425), (165, 650, 335, 712), (295, 1012, 455, 1068), (165, 1705, 345, 1762)]:
            im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(14)), b[:2]); d.rounded_rectangle(b, radius=10, fill=(150, 30, 38))
        im.save(f"{PUB}/src/czat_zwrot.png")
    if not os.path.exists(f"{PUB}/src/weryfikacja.png"):
        im = Image.open(f"{SRC}/screeny/s3_fb_kyc_prog_platnosci.png").convert("RGB").crop((0, 1390, 1179, 2000))
        im.save(f"{PUB}/src/weryfikacja.png")
    if not os.path.exists(f"{PUB}/music.mp3"):
        shutil.copy(f"{ROOT}/rolki/muzyka/lofi_vs_1.mp3", f"{PUB}/music.mp3")


def V(n):
    return {"src": f"src/{n}.mp4", "kind": "video", "dur": SOURCES[n][2] - SOURCES[n][1]}
def I(n): return {"src": f"src/{n}.png", "kind": "image"}


FILMS = {
    "dac7": dict(out="YT3_dac7_skarbowka", intro=("VINTED A SKARBÓWKA", "CO MUSISZ WIEDZIEĆ"), chapters=[
        (("Vinted wysłał", "dane do skarbówki?"), YEL, [V("portfel"), V("sprzedane")], [
            ("Vinted wysłał twoje dane do skarbówki? Spokojnie, to jeszcze nie znaczy, że musisz płacić podatek.", None),
            ("W tym filmie wyjaśnię ci, co to jest DAC7, kiedy płacisz podatek, a kiedy nie, i jak się zabezpieczyć.", None)]),
        (("Co to jest", "DAC7?"), BLUE, [V("sprzedane"), V("portfel")], [
            ("DAC7 to unijne przepisy, przez które platformy takie jak Vinted raportują sprzedających do urzędu skarbowego.", "Unijne przepisy DAC7"),
            ("Vinted zgłasza cię, jeśli w roku masz co najmniej trzydzieści sprzedaży albo ponad dwa tysiące euro przychodu.", "30 sprzedaży lub 2000 €"),
            ("W raporcie są twoje dane, liczba sprzedaży i kwoty.", "Dane, liczba i kwoty"),
            ("Ale uwaga: raport to nie podatek. Urząd po prostu porównuje te dane z twoim PIT-em.", "Raport ≠ podatek")]),
        (("Kiedy NIE płacisz", "podatku?"), GREEN, [V("kupione"), V("sprzedane")], [
            ("Jeśli sprzedajesz swoje używane rzeczy, które masz dłużej niż pół roku, licząc od końca miesiąca zakupu, podatku dochodowego nie ma.", "Własne rzeczy > pół roku"),
            ("Przykład: kupiłeś kurtkę w marcu. Pół roku liczysz od końca marca, więc sprzedajesz bez podatku po trzydziestym września.", "Licz od końca miesiąca zakupu")]),
        (("Kiedy może", "być problem?"), RED, [V("kupione"), V("portfel")], [
            ("Problem jest wtedy, gdy kupujesz rzeczy po to, żeby od razu sprzedać je drożej.", "Kupno pod odsprzedaż"),
            ("Wtedy urząd może uznać, że prowadzisz handel, a nie sprzedajesz prywatne rzeczy.", "Ryzyko: handel"),
            ("I uwaga na mit trzydziestu tysięcy bez podatku. Kwota wolna dotyczy dochodu, a nie całej kwoty ze sprzedaży, i liczy się razem z twoją pensją.", "Mit „30 tys. bez podatku”")]),
        (("Jak się", "zabezpieczyć?"), GREEN, [V("kupione"), V("sprzedane")], [
            ("Trzymaj potwierdzenia zakupu. Paragony, maile, historię zamówień.", "Potwierdzenia zakupu"),
            ("Jeśli nie masz paragonu, zrób zdjęcie rzeczy, na którym widać datę, na przykład w galerii telefonu.", "Zdjęcia z datą"),
            ("Dzięki temu w razie pytań z urzędu pokażesz, że to twoje prywatne rzeczy.", "Dowód, że to prywatne rzeczy")]),
        (("Masz", "pytanie?"), YEL, [V("portfel")], [
            ("To jest informacja ogólna, a nie porada podatkowa. Przy dużej sprzedaży zapytaj księgowego.", None),
            ("Jeśli chcesz, żebym podesłał ci, jak trzymam dowody zakupu, napisz w komentarzu DAC7.", "Napisz w komentarzu: DAC7"),
            ("I zostaw subskrypcję, bo w kolejnych filmach pokażę więcej o Vinted.", "Subskrybuj")]),
    ]),
    "oszustwa": dict(out="YT4_oszustwa_vinted", intro=("5 OSZUSTW NA VINTED", "NIE DAJ SIĘ NABRAĆ"), chapters=[
        (("Oszuści", "na Vinted"), RED, [V("portfel"), V("kupione")], [
            ("Na Vinted działa coraz więcej oszustów i najczęściej celują w sprzedających.", None),
            ("Pokażę ci pięć najczęstszych przekrętów i jak je rozpoznać, zanim stracisz kasę.", None)]),
        (("1. Link do", "odbioru kasy"), RED, [V("portfel"), V("sprzedane")], [
            ("Pierwszy: kupujący pisze, że bierze, i wysyła ci link do odbioru pieniędzy.", "Link „odbierz płatność”"),
            ("Strona wygląda jak bank albo kurier i prosi o dane karty. To fałszywa strona.", "Strona prosi o dane karty"),
            ("Zapamiętaj: na Vinted kasa sama trafia do portfela po zakończeniu zamówienia. Żadnych linków.", "Kasa sama wpada do portfela")]),
        (("2. Napisz", "na WhatsApp"), YEL, [V("portfel"), V("kupione")], [
            ("Drugi: prośba o numer telefonu albo przejście na WhatsAppa.", "Prośba o numer / WhatsApp"),
            ("Poza czatem Vinted nie masz żadnej ochrony, a oszust nie musi się już ukrywać przed moderacją.", "Poza Vinted = zero ochrony")]),
        (("3. SMS", "od kuriera"), YEL, [V("kupione")], [
            ("Trzeci: SMS, że trzeba dopłacić za przesyłkę, na przykład kilka złotych.", "SMS „dopłać za paczkę”"),
            ("Kurierzy nie każą dopłacać SMS-em z linkiem. To wyłudzanie danych.", "Kurier nie każe dopłacać SMS-em")]),
        (("4. Fałszywy", "zwrot"), PURPLE, [I("czat_zwrot"), V("sprzedane")], [
            ("Czwarty: kupujący twierdzi, że rzecz jest uszkodzona i żąda zwrotu, ale nie pokazuje żadnych zdjęć.", "„Uszkodzone”, bez zdjęć"),
            ("Czasem dochodzą wyzwiska i presja. Nie akceptuj zwrotu pod presją, tylko zgłoś spór do Vinted.", "Spór tylko przez Vinted"),
            ("Twoja tarcza to zdjęcia rzeczy przed zapakowaniem i zdjęcie paczki z etykietą.", "Zdjęcia przed wysyłką")]),
        (("5. Płatność", "poza Vinted"), RED, [V("portfel")], [
            ("Piąty: propozycja zapłaty przelewem albo BLIK-iem na telefon, żeby ominąć opłaty.", "Przelew / BLIK poza Vinted"),
            ("Tracisz ochronę, a do tego za płatności poza platformą Vinted może zablokować konto.", "Ryzyko blokady konta")]),
        (("Zapisz", "i udostępnij"), GREEN, [V("portfel")], [
            ("Zapisz ten film i wyślij go komuś, kto sprzedaje na Vinted.", "Wyślij znajomemu"),
            ("A jeśli ktoś próbował cię oszukać, napisz w komentarzu VINTED i opisz, jak to wyglądało.", "Napisz w komentarzu: VINTED")]),
    ]),
    "spor": dict(out="YT5_spor_zwrot_vinted", intro=("KUPUJĄCY CHCE ZWROTU?", "JAK WYGRAĆ SPÓR"), chapters=[
        (("Kupujący", "chce zwrotu?"), PURPLE, [I("czat_zwrot"), V("kupione")], [
            ("Kupujący pisze, że rzecz jest uszkodzona albo niezgodna z opisem i chce zwrotu?", None),
            ("Pokażę ci, jak działa spór na Vinted i co zrobić, żeby nie stracić ani kasy, ani nerwów.", None)]),
        (("Ile czasu", "ma kupujący?"), YEL, [V("kupione"), V("portfel")], [
            ("Kupujący ma tylko dwa dni od doręczenia, żeby zgłosić problem w aplikacji.", "2 dni od doręczenia"),
            ("Jeśli nic nie zgłosi, zamówienie się zamyka, a pieniądze trafiają do sprzedającego.", "Potem kasa do sprzedającego")]),
        (("Co robić", "jako sprzedający?"), GREEN, [I("czat_zwrot"), V("sprzedane")], [
            ("Po pierwsze: nie kłóć się w czacie. Odpisuj krótko i rzeczowo.", "Bez kłótni w czacie"),
            ("Po drugie: poproś o zdjęcia uszkodzeń. Bez dowodu roszczenie jest słabe.", "Poproś o zdjęcia"),
            ("Po trzecie: nie akceptuj zwrotu pod presją. Spór rozstrzyga Vinted, a nie kupujący.", "Nie akceptuj pod presją"),
            ("Po czwarte: jeśli są wyzwiska, zrób zrzuty ekranu i zgłoś użytkownika.", "Wyzwiska: screen i zgłoszenie")]),
        (("Twoje", "dowody"), BLUE, [V("sprzedane"), V("kupione")], [
            ("Zawsze rób zdjęcie rzeczy przed zapakowaniem i zdjęcie paczki z etykietą.", "Zdjęcia przed wysyłką"),
            ("Dobre zdjęcia w ogłoszeniu i dokładny opis wad też są dowodem, że kupujący wiedział, co kupuje.", "Opis wad w ogłoszeniu")]),
        (("Jako", "kupujący"), YEL, [V("kupione")], [
            ("A jeśli to ty kupujesz: odbieraj paczkę od razu, nagrywaj otwieranie i nie klikaj, że wszystko jest w porządku, zanim sprawdzisz rzecz.", "Nagraj otwieranie paczki")]),
        (("Masz", "spór?"), GREEN, [V("portfel")], [
            ("Masz teraz spór z kupującym albo sprzedającym? Napisz w komentarzu VINTED, a podpowiem ci, od czego zacząć.", "Napisz w komentarzu: VINTED"),
            ("I zostaw subskrypcję, bo w kolejnych filmach pokażę więcej prawdziwych przypadków.", "Subskrybuj")]),
    ]),
}


def build(name):
    F = FILMS[name]
    d = f"{PUB}/{name}"
    os.makedirs(d, exist_ok=True)
    t = 0.8
    chapters = []
    for ci, (title, col, media, lines) in enumerate(F["chapters"]):
        c0 = t - 0.3 if ci else 0.0
        L = []
        for si, (txt, pt) in enumerate(lines):
            p = f"{d}/c{ci}_{si}.mp3"
            AZ.tts(txt, p)
            du = AZ.dur(p)
            L.append({"audio": f"{name}/c{ci}_{si}.mp3", "start": round(t, 3), "end": round(t + du, 3), "text": txt, **({"point": pt} if pt else {})})
            t += du + GAP
        t += 0.6
        chapters.append({"title": list(title), "color": col, "start": round(c0, 3), "end": None, "media": media, "lines": L})
    total = t + 0.8
    for i, c in enumerate(chapters):
        c["end"] = round(chapters[i + 1]["start"], 3) if i + 1 < len(chapters) else round(total, 3)
    props = {"chapters": chapters, "total": round(total, 3), "music": "music.mp3", "handle": "@vint3dziaarzz", "intro": list(F["intro"])}
    pj = f"{d}/props.json"
    json.dump(props, open(pj, "w"), ensure_ascii=False)
    out = f"{OUT}/{F['out']}.mp4"
    raw = f"{d}/_render.mp4"
    subprocess.run(["npx", "remotion", "render", "src/index.ts", "Explainer", raw, f"--props={pj}", "--log=error"], cwd=RM, check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    os.remove(raw)
    chap = []
    for i, c in enumerate(chapters):
        m, s = divmod(int(c["start"]), 60)
        chap.append(f"{m}:{s:02d} {c['title'][0]} {c['title'][1]}")
    open(f"{OUT}/{F['out']}_rozdzialy.txt", "w").write("\n".join(chap) + "\n")
    print(name, f"{total:.1f} s"); print("\n".join(chap))


if __name__ == "__main__":
    prep_sources()
    for n in sys.argv[1:]:
        build(n)
