#!/usr/bin/env python3
"""Vintage Room: satyra z politykami w ukladzie vr_kom.py (30.12). "(PARODIA)" zawsze w opisie posta, na obrazku nie (decyzja uzytkownika 30.12), prawdziwe zdjecia profilowe (zyczenie uzytkownika), bez odznak,
bez kodu rabatowego na obrazku. Bez Makowki i bez sportowcow jako piszacych. Uzycie: python tools/vr_parodia.py [katalog na podglad]"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); src = open(H + "/vr_kom.py", encoding="utf8").read().split('if __name__ == "__main__":')[0]
if os.name == "nt": src = src.replace("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", "C:/Windows/Fonts/seguiemj.ttf")
g = {"__file__": H + "/vr_kom.py", "__name__": "vr_kom"}; src = src.replace("IW = 250 if", "IW = 215 if").replace("else 380;", "else 330;"); exec(compile(src, "vr_kom", "exec"), g); VR, font = g["VR"], g["font"]
O = g["R"] + "/rolki/vintageroom/parodia/"; os.makedirs(O, exist_ok=True)
T, NA, ME, MO, KA, HO, KK, SI = "Donald Tusk", "Karol Nawrocki", "Sławomir Mentzen", "Mateusz Morawiecki", "Jarosław Kaczyński", "Szymon Hołownia", "Władysław Kosiniak-Kamysz", "Radosław Sikorski"
FOTO = {T: "tusk", NA: "nawrocki", ME: "mentzen", MO: "morawiecki", KA: "kaczynski", HO: "holownia", KK: "kosiniak", SI: "sikorski"}  # kom/img/av/p_*.jpg
stary = g["avatar"]
def avatar(kto, bg, e, s):
    if kto not in FOTO: return stary(kto, bg, e, s)
    k = s*4; a = Image.open(g["I"] + "av/p_" + FOTO[kto] + ".jpg").convert("RGB").resize((k, k), Image.LANCZOS)
    m = Image.new("L", (k, k), 0); ImageDraw.Draw(m).ellipse((0, 0, k-1, k-1), fill=255); a.putalpha(m); return a.resize((s, s), Image.LANCZOS)
g["avatar"] = avatar
KOT, P1, P2 = ["kot_cc0"], ["pies"], ["pies2"]
JAJ = ["jajko"]
W = {
 "R01_zabka": [(MO, "jestem w rossmannie i nic nie lata", []), (VR, "mati wyjdź i sprawdź szyld", JAJ), (MO, "żabka", [])],
 "R02_wina": [(KA, "od świąt lata mi jajo, komu to zgłosić", []), (VR, "jarek to z piosenki", JAJ), (KA, "wina tuska", []), (T, "potwierdzam", [])],
 "R03_vat_jajo": [(ME, "jak jajo lata to jest spożywka czy lotnictwo", []), (VR, "sławek idź spać", JAJ), (ME, "pytam bo inny vat", [])],
 "R04_weta": [(NA, "od rana coś mi lata", []), (VR, "karol jajo?", JAJ), (T, "długopis", []), (NA, "tego nie używam", [])],
 "R05_konto": [(KA, "jak usunąć konto", []), (VR, "jarek w ustawieniach, a czemu chcesz odejść", KOT), (KA, "nie moje. mateusza", [])],
 "R06_kurtka": [(KA, "mateusz wracaj do domu", []), (MO, "mieszkam już sam", []), (VR, "mati ubierz chociaż kurtkę", P2), (KA, "kurtka jest partyjna", [])],
 "R07_paczkomat": [(T, "zostawiłem 100 konkretów w paczkomacie", []), (VR, "donek po dwóch dniach wracają do nadawcy", P1), (T, "ciszej", [])],
 "R08_blokada": [(T, "karol odblokuj mnie", []), (NA, "weto", []), (VR, "panowie to jest sklep z ciuchami", KOT), (T, "siedzi obok i udaje że nie widzi", [])],
 "R09_skarbowka": [(ME, "urząd skarbowy zaczął mnie obserwować", []), (VR, "sławek na tiktoku?", P2), (ME, "a to jest też na tiktoku?", [])],
 "R10_wladek": [(KK, "donek mogę coś powiedzieć", []), (T, "nie teraz", []), (VR, "donek on pyta od 2023", KOT), (KK, "mogę poczekać", [])],
 "R11_szymon": [(HO, "kto pamięta kim ja teraz jestem", []), (VR, "szymon sprawdź na wikipedii", P1), (HO, "też nie wiedzą", [])],
 "R12_dlugopis": [(T, "karol kiedy to podpiszesz", []), (NA, "długopis mi się wypisał", []), (VR, "karol wysłać ci nowy?", P2), (NA, "ani mi się waż", [])],
 "S01_grupa": [(KA, "czemu na grupie nikt nie pisze", []), (VR, "jarek wszyscy są na drugiej", KOT), (KA, "jakiej drugiej", []), (MO, "żadnej", [])],
 "S02_radek": [(SI, "please send me this sweater", []), (VR, "radek możesz po polsku", P1), (SI, "proszę please", [])],
 "S03_wysylka": [(ME, "ile kosztuje wysyłka", []), (VR, "sławek tyle co u wszystkich", P2), (ME, "a bez państwa", [])],
 "S04_netflix": [(T, "kto zmienił hasło do netflixa", []), (NA, "ja", []), (VR, "panowie macie wspólne konto?", KOT), (T, "konstytucja każe", [])],
 "S05_tygrys": [(KK, "jestem tygrysem", []), (VR, "władek pokaż pazur", KOT), (KK, "muszę zapytać donka", [])],
 "S06_fotel": [(HO, "oddam fotel, mało używany", []), (VR, "szymon jaki to model", P1), (HO, "rotacyjny", [])],
 "S07_pierogi": [(NA, "kto zjadł moje pierogi z lodówki", []), (VR, "donek oddaj", P2), (T, "to była decyzja rządu", [])],
 "S08_msz": [(SI, "jajo lata nad ministerstwem", []), (VR, "radek spokojnie, to z piosenki", JAJ), (SI, "nasze czy ich", [])],
 "S09_partia": [(MO, "nazwę partię latające jajo", []), (VR, "mati logo już masz", JAJ), (KA, "jajo zostaje u nas", [])],
 "S10_smieci": [(VR, "sławek twoja kolej wynieść śmieci", P1), (ME, "niech zrobi to rynek", []), (VR, "sławek to stoi od wtorku", []), (ME, "rynek się zastanawia", [])],
 "S11_dieta": [(T, "od jutra dieta, obiecuję", []), (VR, "donek trzymamy kciuki", P2), (KA, "słyszę to od 2007", [])],
 "S12_wifi": [(KA, "jak się włącza wifi", []), (VR, "jarek wpisz hasło z routera", KOT), (KA, "hasło ma mateusz", []), (MO, "miałem", [])],
 "S13_kapcie": [(NA, "zgubiłem kapcie w pałacu", []), (VR, "karol a ile tam jest pokoi", P1), (NA, "jeszcze nie doszedłem do końca", [])],
 "S14_slajdy": [(MO, "oddam prezentację, stan idealny", []), (VR, "mati ile slajdów", P2), (MO, "milion", []), (KA, "i żaden nie jeździ", [])],
 "S15_cebula": [(HO, "płaczę", []), (VR, "szymon co się stało", KOT), (HO, "kroję cebulę", []), (HO, "ona też miała marzenia", [])],
 "S16_pizza": [(ME, "piątek, kto idzie na pizzę", []), (KK, "ja mogę", []), (VR, "władek a donek wie?", P2), (KK, "to ja nie mogę", [])],
 "S17_niedziela": [(KA, "czemu sklep zamknięty", []), (VR, "jarek jest niedziela", KOT), (KA, "kto to wymyślił", []), (MO, "my", [])],
 "S18_samolot": [(SI, "lecę do waszyngtonu", []), (NA, "ja też", []), (VR, "panowie jednym samolotem?", P1), (SI, "zajął mi okno", [])],
 "U01_ludzie": [(MO, "szukam ludzi do partii", []), (VR, "mati ilu już masz", P2), (MO, "siebie", []), (T, "to już frakcja", [])],
 "U02_haslo": [(MO, "partia gotowa, brakuje hasła", []), (VR, "mati musi wpadać w ucho", JAJ), (MO, "lata mi jajo", []), (KA, "zajęte", [])],
 "U03_zebranie": [(KA, "kto przyjdzie na zebranie partii", []), (VR, "jarek a mateusz będzie?", KOT), (MO, "mam swoje zebranie", []), (KA, "sam ze sobą?", [])],
 "V01_podatek": [(ME, "jajo nadal lata", []), (VR, "sławek tylko go nie opodatkuj", JAJ), (ME, "za późno", []), (T, "ile nam z tego?", [])],
 "V02_czlonek": [(MO, "moja partia ma już członka", []), (VR, "mati gratulacje, kto to", P2), (MO, "ja", []), (KA, "wypisz się", [])],
 "V03_popcorn": [(T, "mateusz jak się nazywa ta twoja partia", []), (MO, "jeszcze nie wiem", []), (VR, "donek chcesz dołączyć?", KOT), (T, "chcę popcorn", [])],
 # 2.01: plan 11-17.01
 "W01_zdanie": [(KK, "mam własne zdanie", []), (VR, "władek jakie?", KOT), (KK, "zapytam donka", [])],
 "W02_monday": [(KA, "co to jest blue monday", []), (VR, "jarek taki smutny poniedziałek", P1), (KA, "od 2023 mam", [])],
 "W03_dlugopis": [(NA, "zgubiłem długopis", []), (VR, "karol ten od weta?", P2), (T, "nie szukaj", []), (NA, "weto", [])],
 "W04_postanowienie": [(T, "mam nowe postanowienie", []), (VR, "donek jakie?", KOT), (T, "nie mówić o poprzednikach", []), (T, "ale oni zaczęli", [])],
 "W05_silownia": [(KA, "zapisałem się na siłownię", []), (VR, "jarek co ćwiczysz?", P1), (KA, "wyrzucanie z partii", [])],
 "W06_kolejka": [(MO, "w mojej partii jest kolejka", []), (VR, "mati po co stoją?", P2), (MO, "myśleli że lidl", [])],
 "W07_pilot": [(T, "kto wziął pilota", []), (NA, "ja", []), (VR, "karol oddaj", KOT), (NA, "prawo weta", [])],
 "W08_jajko": [(ME, "jajko podrożało", []), (VR, "sławek to lataj bez", JAJ), (ME, "bez vatu?", [])],
 "W09_snieg": [(ME, "odśnieżyłem tylko swoje", []), (VR, "sławek a chodnik?", P1), (ME, "niewidzialna ręka", []), (VR, "leży w zaspie", [])],
 "W10_podcast": [(HO, "założyłem podcast", []), (VR, "szymon kto słucha?", KOT), (HO, "ja", []), (HO, "czasem zasypiam", [])],
 "W11_praca": [(HO, "szukam pracy", []), (VR, "szymon co umiesz?", P2), (HO, "wzruszać się", []), (VR, "na pełen etat?", [])],
 "W12_ladowarka": [(T, "mateusz oddaj ładowarkę", []), (MO, "potrzebuję na partię", []), (VR, "mati ile masz procent?", P1), (MO, "trzy", [])],
 "W13_szuflada": [(T, "ile konkretów mieści się w szufladzie", []), (VR, "donek jaka to szuflada?", KOT), (T, "ta na kiedyś", [])],
 "W14_koleda": [(NA, "kolęda u mnie w środę", []), (VR, "karol koperta gotowa?", P2), (NA, "ksiądz przyniósł ustawę", []), (T, "i tak nie podpisze", [])],
 "W15_sweter": [(KA, "mateusz oddaj sweter", []), (MO, "który", []), (VR, "jarek ten z logo?", P1), (KA, "wszystkie", [])],
 "W16_czlonek": [(MO, "moja partia ma dwóch członków", []), (VR, "mati kto drugi?", KOT), (MO, "konto mamy", [])],
 "W17_biuro": [(MO, "otworzyłem biuro partii", []), (VR, "mati gdzie?", P2), (MO, "w samochodzie", []), (KA, "w moim", [])],
 "W18_english": [(SI, "how are you, sweter", []), (VR, "radek metka jest po polsku", P1), (SI, "impossible", [])],
 "W19_narty": [(SI, "lecę na narty do davos", []), (NA, "ja też", []), (VR, "panowie jednym wyciągiem?", KOT), (SI, "zabrał mi kijki", [])],
 # 2.01: 18-19.01 (jeszcze niezaplanowane)
 "W20_poniedzialek": [(NA, "wetuję poniedziałek", []), (VR, "karol tak się da?", P1), (T, "nie da się", []), (NA, "wetuję", [])],
 "W21_kaloryfer": [(ME, "w domu mam szesnaście stopni", []), (VR, "sławek odkręć kaloryfer", P2), (ME, "i płacić vat od ciepła?", []), (VR, "to załóż sweter", [])],
 "W22_grupa": [(MO, "zakładam nową grupę na czacie", []), (VR, "mati jak się nazywa?", KOT), (MO, "bez jarka", []), (KA, "widzę to", [])],
 # 2.01: 19-20.01 (jeszcze niezaplanowane)
 "W23_budzik": [(HO, "ustawiłem pięć budzików", []), (VR, "szymon i wstałeś?", P1), (HO, "wygłosiłem im przemówienie", [])],
 "W24_podwozka": [(KK, "gdzie ja zaparkowałem", []), (VR, "władek czym przyjechałeś?", KOT), (KK, "z donkiem", []), (T, "nie odwiozę", [])],
 "W25_paragon": [(ME, "dostałem paragon na metr", []), (VR, "sławek co kupiłeś?", P2), (ME, "bułkę", [])],
 # 2.01: 21-22.01 (jeszcze niezaplanowane)
 "W26_babcia": [(T, "zapomniałem o dniu babci", []), (VR, "donek dzwoń teraz", P1), (T, "i co powiem?", []), (T, "że to wina poprzedników", [])],
 "W27_rekawiczka": [(NA, "zgubiłem rękawiczkę", []), (VR, "karol którą?", KOT), (NA, "lewą", []), (NA, "lewej nie szukam", [])],
 "W28_glosowka": [(KA, "nagrałem pierwszą głosówkę", []), (VR, "jarek długa?", P2), (KA, "czterdzieści minut", []), (MO, "odsłuchałem dwa razy", [])],
 # 2.01: 23.01 (jeszcze niezaplanowane)
 "W29_sobota": [(T, "sobota, a ja wstałem o szóstej", []), (VR, "donek po co?", P1), (T, "nie wiem", []), (KK, "ja go obudziłem", [])],
 "W30_obiad": [(KK, "co bym dziś zjadł", []), (VR, "władek a co lubisz?", KOT), (KK, "donek co lubię?", []), (T, "schabowego", [])],
 "W31_pranie": [(ME, "sweter prałem w 90 stopniach", []), (VR, "sławek i jaki teraz?", P2), (ME, "na chomika", [])],
 "W32_owce": [(KA, "nie mogę spać, liczę owce", []), (VR, "jarek ile już?", P1), (KA, "dwie się odłączyły", []), (MO, "to nie ja", [])],
}
CZ = ["8 godz. temu", "7 godz. temu", "3 godz. temu", "1 godz. temu"]
def obraz(i, w):
    n = len(w); p = g["panel"]([(k, "#555", "🙂", t, z, "10 min temu" if j == n-1 else CZ[j], [84, 141, 103, 127, 168][j] + i*3) for j, (k, t, z) in enumerate(w)])
    y0 = max(230, (1920 - p.height)//2 - 110); assert y0 + p.height <= 1480, (w, y0 + p.height)
    b = p.resize((1080, 1920)).filter(ImageFilter.GaussianBlur(95)); b.paste(p, (0, y0)); return b
if __name__ == "__main__":
    I = []
    for i, (n, w) in enumerate(W.items()):
        if os.path.exists(O + n + ".jpg"): continue  # juz opublikowane/zaplanowane, nie ruszac
        im = obraz(i, w); im.save(O + n + ".jpg", quality=94); I.append(im)
    if len(sys.argv) > 1:
        for s in range(0, len(I), 4):  # numery tylko na arkuszu, pod obrazkiem
            S = Image.new("RGB", (2010, 2*1420), "white"); d = ImageDraw.Draw(S)
            for j, im in enumerate(I[s:s+4]):
                x, y = j % 2*1020, j//2*1420; S.paste(im.crop((0, 190, 990, 1500)), (x, y)); d.text((x+495, y+1355), f"nr {s+j+1}", font=font(58, 700), fill="black", anchor="mm")
            S.save(f"{sys.argv[1]}/nowe_{s+1}-{min(s+4, len(I))}.jpg", quality=90)
