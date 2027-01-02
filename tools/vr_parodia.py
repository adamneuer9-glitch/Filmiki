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
 # 2.01: 24-30.01 (jeszcze niezaplanowane)
 "W33_rosol": [(T, "koalicja gotuje rosół", []), (VR, "donek i jak wyszedł?", P1), (T, "cztery razy posolony", [])],
 "W34_wiercenie": [(NA, "sąsiad wierci w niedzielę", []), (VR, "karol zapukaj do niego", KOT), (NA, "wysłałem mu weto", [])],
 "W35_karaoke": [(KK, "idę na karaoke", []), (VR, "władek co zaśpiewasz?", P2), (KK, "drugi głos", [])],
 "W36_pamietnik": [(KA, "piszę pamiętnik", []), (VR, "jarek o czym?", P1), (KA, "o mateuszu", []), (MO, "miło mi", [])],
 "W37_okno": [(KA, "otworzyłem okno", []), (VR, "jarek wietrzysz?", KOT), (KA, "wietrzę spisek", [])],
 "W38_winda": [(NA, "utknąłem w windzie", []), (VR, "karol naciśnij przycisk", P2), (NA, "nacisnąłem weto", [])],
 "W39_roslinka": [(HO, "kupiłem roślinkę", []), (VR, "szymon podlewasz?", P1), (HO, "łzami", [])],
 "W40_sen_vat": [(ME, "boję się, że opodatkują sen", []), (VR, "sławek to nie śpij", KOT), (ME, "za czuwanie też wezmą", [])],
 "W41_klucze": [(T, "gdzie są moje klucze", []), (NA, "mam je", []), (VR, "karol oddasz?", P2), (NA, "po kadencji", [])],
 "W42_telefon": [(KA, "telefon się zawiesił", []), (VR, "jarek wyłącz i włącz", P1), (KA, "wyłączyłem mateusza", [])],
 "W43_ikea": [(SI, "zgubiłem się w ikei", []), (VR, "radek idź za strzałkami", KOT), (SI, "negocjuję z nimi", [])],
 "W44_pies_sasiada": [(T, "pies sąsiada mnie nie lubi", []), (VR, "donek co mu zrobiłeś?", P2), (T, "obiecałem mu kość", []), (T, "sto dni temu", [])],
 "W45_lista": [(MO, "mam listę zakupów", []), (VR, "mati ile pozycji?", P1), (MO, "sto", []), (T, "to mój pomysł", [])],
 "W46_drzwi": [(KK, "stoję w drzwiach od godziny", []), (VR, "władek czemu?", KOT), (KK, "czekam, aż donek przejdzie", [])],
 "W47_swiatlo": [(ME, "siedzę po ciemku", []), (VR, "sławek korki wywaliło?", P2), (ME, "nie, ukrywam prąd", [])],
 "W48_jetlag": [(SI, "mam jet lag", []), (VR, "radek skąd wróciłeś?", P1), (SI, "z radomia", [])],
 "W49_herbata": [(NA, "skończyła mi się herbata", []), (VR, "karol kup nową", KOT), (NA, "czekam na ustawę", [])],
 "W50_kanal": [(MO, "zakładam kanał", []), (VR, "mati o czym?", P2), (MO, "o mnie", []), (KA, "nie subskrybuję", [])],
 "W51_urlop": [(HO, "wziąłem urlop od siebie", []), (VR, "szymon i jak?", P1), (HO, "tęsknię", [])],
 "W52_kot": [(KA, "kot mnie nie słucha", []), (VR, "jarek od kiedy?", KOT), (KA, "chyba ma frakcję", [])],
 "W53_obietnice": [(T, "w tym tygodniu bez obietnic", []), (VR, "donek dasz radę?", P2), (T, "obiecuję", [])],
 "W54_bazar": [(ME, "targowałem się na bazarze", []), (VR, "sławek ile urwałeś?", P1), (ME, "jeden grosz", [])],
 "W55_kawa": [(SI, "zamówiłem kawę po angielsku", []), (VR, "radek i co dostałeś?", KOT), (SI, "herbatę", [])],
 "W56_selfie": [(KK, "mam selfie z donkiem", []), (VR, "władek pokaż", P2), (KK, "ucięło mnie", [])],
 "W57_pies_imie": [(MO, "jak nazwać psa", []), (VR, "mati masz psa?", P1), (MO, "jeszcze nie", []), (MO, "ale ma legitymację", [])],
 "W58_mowienie": [(HO, "nie mogę przestać mówić", []), (VR, "szymon od kiedy?", KOT), (HO, "to długa historia", [])],
 "W59_skarbonka": [(ME, "rozbiłem skarbonkę", []), (VR, "sławek ile było?", P2), (ME, "nie powiem państwu", [])],
 "W60_wyplata": [(T, "koniec miesiąca", []), (VR, "donek ile ci zostało?", P1), (T, "dwa złote", []), (KK, "pożyczysz?", [])],
 # 2.01: 31.01-6.02 (jeszcze niezaplanowane)
 "W61_pilka": [(T, "gram dziś w piłkę", []), (VR, "donek na jakiej pozycji?", P1), (T, "na każdej", [])],
 "W62_serial": [(NA, "obejrzałem cały serial", []), (VR, "karol w jedną noc?", KOT), (NA, "zawetowałem finał", [])],
 "W63_krzyzowka": [(KA, "rozwiązuję krzyżówkę", []), (VR, "jarek czego nie wiesz?", P2), (KA, "gdzie jest mateusz", []), (MO, "za tobą", [])],
 "W64_torba": [(HO, "spakowałem się na jutro", []), (VR, "szymon dokąd?", P1), (HO, "jeszcze nie wiem", [])],
 "W65_zus": [(ME, "przyszła wypłata", []), (VR, "sławek ile zostało?", KOT), (ME, "zus był pierwszy", [])],
 "W66_taniec": [(KK, "idę na kurs tańca", []), (VR, "władek jaki taniec?", P2), (KK, "obrotowy", [])],
 "W67_woda": [(SI, "ugotowałem wodę", []), (VR, "radek na co?", P1), (SI, "na zapas", [])],
 "W68_biurko": [(MO, "sprzątam biurko", []), (VR, "mati co znalazłeś?", KOT), (MO, "drugie biurko", [])],
 "W69_odmowa": [(T, "nauczyłem się mówić nie", []), (VR, "donek komu?", P2), (T, "władkowi", []), (KK, "słyszałem", [])],
 "W70_pompki": [(NA, "robię pompki", []), (VR, "karol ile już?", P1), (NA, "sto", []), (T, "widziałem dwie", [])],
 "W71_emotki": [(KA, "uczę się emotek", []), (VR, "jarek wyślij serduszko", KOT), (KA, "komu?", [])],
 "W72_watek": [(HO, "zgubiłem wątek", []), (VR, "szymon który?", P2), (HO, "centrowy", [])],
 "W73_kalkulator": [(ME, "sprzedaję kalkulator", []), (VR, "sławek czemu?", P1), (ME, "pokazywał podatki", [])],
 "W74_impreza": [(KK, "mam zaproszenie na imprezę", []), (VR, "władek z kim idziesz?", KOT), (KK, "z obiema stronami", [])],
 "W75_bieganie": [(MO, "biegam rano", []), (VR, "mati przed czym?", P2), (MO, "przed jarkiem", [])],
 "W76_koszula": [(SI, "wyprasowałem koszulę", []), (VR, "radek ładnie wyszło?", P1), (SI, "very nice", [])],
 "W77_paczek": [(T, "zjadłem jednego pączka", []), (VR, "donek tylko jednego?", KOT), (T, "w tej minucie", [])],
 "W78_paczki_weto": [(NA, "mam dwadzieścia pączków", []), (VR, "karol podzielisz się?", P2), (NA, "weto", [])],
 "W79_lukier": [(KA, "mateusz gdzie mój pączek", []), (MO, "jaki pączek", []), (VR, "mati a ten lukier?", P1), (MO, "to śnieg", [])],
 "W80_paczek_vat": [(ME, "policzyłem vat od pączka", []), (VR, "sławek i smakował?", KOT), (ME, "już mniej", [])],
 "W81_plany": [(HO, "piątek, mam plany", []), (VR, "szymon jakie?", P2), (HO, "opowiadać o nich", [])],
 "W82_mail": [(KK, "odpisałem na maila", []), (VR, "władek tak szybko?", P1), (KK, "z października", [])],
 "W83_spanie": [(T, "dziś idę wcześnie spać", []), (VR, "donek o której?", KOT), (T, "po jednym tweecie", []), (T, "o trzeciej", [])],
 "W84_mecz": [(SI, "oglądam mecz", []), (VR, "radek kto gra?", P2), (SI, "poland, i think", [])],
 "W85_auto": [(ME, "myję auto", []), (VR, "sławek w lutym?", P1), (ME, "deszcz jest za darmo", [])],
 "W86_szafa": [(NA, "robię porządek w szafie", []), (VR, "karol co znalazłeś?", KOT), (NA, "sweter z liceum", [])],
 "W87_spacer": [(KA, "idę na spacer z kotem", []), (VR, "jarek on na smyczy?", P2), (KA, "ja na smyczy", [])],
 "W88_rower": [(MO, "kupiłem rower", []), (VR, "mati jak go nazwiesz?", P1), (MO, "koalicjant", []), (MO, "bo skrzypi", [])],
 # 2.01: 7-13.02 (jeszcze niezaplanowane)
 "W89_kanapa": [(T, "niedziela, leżę na kanapie", []), (VR, "donek cały dzień?", P1), (T, "pełną kadencję", [])],
 "W90_lody": [(ME, "kupiłem loda w lutym", []), (VR, "sławek nie za zimno?", KOT), (ME, "poza sezonem taniej", [])],
 "W91_planszowki": [(KK, "gramy w planszówki", []), (VR, "władek który pionek twój?", P2), (KK, "ten, co zostanie", [])],
 "W92_szachy": [(KA, "gram w szachy z mateuszem", []), (VR, "jarek kto wygrywa?", P1), (KA, "zabrał mi wieżę", []), (MO, "i poszedłem", [])],
 "W93_kurier": [(NA, "kurier stoi pod pałacem", []), (VR, "karol odbierz paczkę", KOT), (NA, "nie podpiszę", [])],
 "W94_nawigacja": [(HO, "kłócę się z nawigacją", []), (VR, "szymon co mówi?", P2), (HO, "żebym zawrócił", [])],
 "W95_kubek": [(MO, "mam nowy kubek", []), (VR, "mati co na nim jest?", P1), (MO, "napis prezes", []), (KA, "oddaj", [])],
 "W96_infolinia": [(SI, "dzwonię na infolinię", []), (VR, "radek długo czekasz?", KOT), (SI, "wybrałem angielski", [])],
 "W97_sledzik": [(T, "kto wpada na śledzika", []), (KK, "ja", []), (VR, "donek ile masz śledzi?", P2), (T, "na papierze sto", [])],
 "W98_autobus": [(ME, "czekam na autobus", []), (VR, "sławek spóźnia się?", P1), (ME, "bo państwowy", [])],
 "W99_ostatki": [(KA, "dziś ostatki, bawimy się", []), (VR, "jarek do której?", KOT), (KA, "do dwudziestej", []), (MO, "szaleństwo", [])],
 "W100_hantle": [(NA, "kupiłem hantle", []), (VR, "karol ile ważą?", P2), (NA, "tyle co konstytucja", [])],
 "W101_wiadomosc": [(HO, "nikt mi nie odpisuje", []), (VR, "szymon a do kogo piszesz?", P1), (HO, "do siebie", [])],
 "W102_kalendarz": [(MO, "zgubiłem kalendarz", []), (VR, "mati co w nim było?", KOT), (MO, "wolne terminy", [])],
 "W103_film": [(SI, "obejrzałem film bez napisów", []), (VR, "radek i zrozumiałeś?", P2), (SI, "był polski", [])],
 "W104_jogurt": [(T, "kto zjadł mój jogurt", []), (VR, "donek był podpisany?", P1), (NA, "nie podpisałem", [])],
 "W105_wieczor": [(KK, "wybieram film na wieczór", []), (VR, "władek i co wybrałeś?", KOT), (KK, "donek jeszcze myśli", [])],
 "W106_zlotowka": [(ME, "znalazłem złotówkę", []), (VR, "sławek masz szczęście", P2), (ME, "ciszej, bo usłyszą", [])],
 "W107_tiktok": [(KA, "zainstalowałem tiktoka", []), (VR, "jarek i jak?", P1), (KA, "wyskoczył mi mateusz", []), (MO, "daj lajka", [])],
 "W108_samolotowy": [(HO, "włączyłem tryb samolotowy", []), (VR, "szymon lecisz gdzieś?", KOT), (HO, "chciałbym", [])],
 "W109_nozyce": [(NA, "kamień, papier, nożyce", []), (VR, "karol co pokazujesz?", P2), (NA, "weto", [])],
 "W110_taksowka": [(MO, "zamówiłem taksówkę", []), (VR, "mati dokąd?", P1), (MO, "do centrum", []), (HO, "nie ma miejsca", [])],
 "W111_offline": [(T, "piątek, wyłączam telefon", []), (VR, "donek na długo?", KOT), (T, "już włączyłem", [])],
 "W112_garnitur": [(SI, "założyłem garnitur", []), (VR, "radek na jaką okazję?", P2), (SI, "wynoszę śmieci", [])],
 "W113_kartka": [(KK, "jutro walentynki", []), (VR, "władek masz kartkę?", P1), (KK, "donek sprawdza błędy", [])],
 "W114_roze": [(ME, "róże podrożały", []), (VR, "sławek to co kupisz?", KOT), (ME, "nasiona", [])],
 "W115_walentynka": [(KA, "dostałem walentynkę", []), (VR, "jarek od kogo?", P2), (KA, "bez podpisu", []), (NA, "to nie ja", [])],
 "W116_wierszyk": [(T, "piszę wierszyk na jutro", []), (VR, "donek pokaż", P1), (T, "róże są czerwone", []), (T, "fiołki obiecałem", [])],
 # 2.01: 14-20.02 (jeszcze niezaplanowane)
 "W117_kolacja": [(T, "obiecałem dziś kolację", []), (VR, "donek komu?", P1), (T, "całej koalicji", []), (KK, "już siedzę", [])],
 "W118_randka": [(MO, "mam randkę w ciemno", []), (VR, "mati z kim?", KOT), (MO, "z wyborcą", [])],
 "W119_kino": [(HO, "kupiłem dwa bilety do kina", []), (VR, "szymon z kim idziesz?", P2), (HO, "z kurtką", [])],
 "W120_kot_randka": [(KA, "walentynki spędzam z kotem", []), (VR, "jarek i co robicie?", KOT), (KA, "on ma randkę", [])],
 "W121_czekoladki": [(ME, "kupiłem czekoladki", []), (VR, "sławek to było wczoraj", KOT), (ME, "dlatego dziś", [])],
 "W122_ankieta": [(NA, "wypełniłem ankietę", []), (VR, "karol i co zaznaczyłeś?", P2), (NA, "wszędzie nie", [])],
 "W123_haslo_fr": [(SI, "zapomniałem hasła", []), (VR, "radek a podpowiedź?", P1), (SI, "po francusku", [])],
 "W124_rondo": [(KK, "jeżdżę po rondzie", []), (VR, "władek który zjazd?", KOT), (KK, "każdy mi pasuje", [])],
 "W125_remont": [(T, "zacząłem remont", []), (VR, "donek kiedy koniec?", P2), (T, "po wyborach", [])],
 "W126_szyfr": [(KA, "ktoś stuka w rury", []), (VR, "jarek to sąsiad", P1), (KA, "to szyfr", [])],
 "W127_wyswietlenia": [(MO, "nagrałem tiktoka", []), (VR, "mati ile wyświetleń?", KOT), (MO, "dwa", []), (KA, "jedno moje", [])],
 "W128_milczenie": [(HO, "śniło mi się, że milczę", []), (VR, "szymon i jak było?", P2), (HO, "koszmar", [])],
 "W129_dzien_kota": [(KA, "dziś dzień kota", []), (VR, "jarek co mu dasz?", KOT), (KA, "stanowisko", [])],
 "W130_czynsz": [(ME, "kot nie płaci czynszu", []), (VR, "sławek bo to kot", KOT), (ME, "szanuję", [])],
 "W131_lapa": [(NA, "kot wszedł na ustawę", []), (VR, "karol i co?", KOT), (NA, "podpisał łapą", []), (T, "uznaję", [])],
 "W132_miau": [(SI, "mówię do kota po angielsku", []), (VR, "radek rozumie coś?", KOT), (SI, "odpowiada po polsku", [])],
 "W133_kanapki": [(KK, "zrobiłem kanapki", []), (VR, "władek dla kogo?", KOT), (KK, "dla donka", []), (T, "bez ogórka", [])],
 "W134_butelka": [(ME, "oddałem butelkę", []), (VR, "sławek i co?", P2), (ME, "oddali mi moje pieniądze", [])],
 "W135_logo": [(MO, "mam logo partii", []), (VR, "mati kto projektował?", P1), (MO, "sam rysowałem", []), (KA, "widać", [])],
 "W136_ksiazka": [(HO, "piszę książkę", []), (VR, "szymon o czym?", KOT), (HO, "o tym, że piszę", [])],
 "W137_kregle": [(T, "piątek, kto na kręgle", []), (KK, "ja podaję kule", []), (VR, "donek a ty?", P2), (T, "liczę punkty", [])],
 "W138_czajnik": [(NA, "zepsuł mi się czajnik", []), (VR, "karol oddaj do naprawy", P1), (NA, "do trybunału?", [])],
 "W139_fryzjer": [(SI, "byłem u fryzjera", []), (VR, "radek co mu powiedziałeś?", KOT), (SI, "long story short", [])],
 "W140_hulajnoga": [(KA, "kupiłem hulajnogę", []), (VR, "jarek elektryczną?", P2), (KA, "dwuosobową", []), (MO, "nie wsiadam", [])],
 "W141_ciasto": [(MO, "upiekłem ciasto", []), (VR, "mati i jak wyszło?", P1), (MO, "samo się podzieliło", [])],
 "W142_szafa_wynajem": [(ME, "wynajmuję miejsce w szafie", []), (VR, "sławek komu?", KOT), (ME, "swetrom", [])],
 "W143_publicznosc": [(HO, "nie wiem, co założyć", []), (VR, "szymon może sweter?", P2), (HO, "zapytam publiczność", [])],
 "W144_lozko": [(T, "sprzątam pod łóżkiem", []), (VR, "donek co tam jest?", P1), (T, "setny konkret", [])],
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
