#!/usr/bin/env python3
"""Zmyslone watki komentarzy (uklad jak u @vintageszafa.pl): ktos pisze, sklep oznacza postac, postac gasi jednym zdaniem.
Znane osoby bez odznaki, nie chwala sklepu; "(PARODIA)" zawsze w opisie posta (przy nickach juz nie, decyzja z 27.12). Awatary: zdjecia na wolnej licencji (img/av/ZRODLA.md). Wynik: jedno zdjecie 1080x1920, muzyke dobiera TikTok.
Zdjecia: rzeczy ze sklepu oraz kot (scikit-image "chelsea", CC0). Czcionka TikTok Sans (OFL).
Uzycie: python3 tools/vr_kom.py [K1]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = R + "/rolki/vintageroom/kom/"; I = O + "img/"
EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
WHITE, GREY, CYAN = (245, 243, 248), (172, 160, 180), (110, 214, 236)
def font(size, w):
    f = ImageFont.truetype(R + "/tools/fonts/TikTokSans.ttf", size)
    f.set_variation_by_axes([{b"Optical Size": min(36, size), b"Weight": w, b"Width": 100, b"Slant": 0}.get(a["name"], a["default"]) for a in f.get_variation_axes()]); return f
FM_P = font(34, 440)
FN, FT, FM, FMB = font(38, 640), font(46, 440), font(33, 420), font(33, 640)
VR = "Vintage Room"
# (kto, tlo awatara, emoji, tekst, zdjecia, czas, polubienia)
J = {
 "G1_lewandowski": [("Ola", "#d65a8c", "💅", "kupiłam 5 kurtek w 9 minut", ["116", "179", "196", "225", "215"], "8 godz. temu", 61), (VR, "", "", "@Robert_Lewandowski pobiła cię?", [], "7 godz. temu", 140), ("Robert Lewandowski", "#b3202c", "⚽", "remis", [], "10 min temu", 95)],
 "G2_ibisz": [("Michał", "#6a55c2", "🧐", "kurtka z 1998 a wygląda jak nowa", [], "8 godz. temu", 52), (VR, "", "", "@Krzysztof_Ibisz jak wy to robicie?", ["kot_cc0"], "7 godz. temu", 98), ("Krzysztof Ibisz", "#2f6fb5", "📺", "chłodne, suche miejsce", [], "10 min temu", 79)],
 "G3_malysz": [("Bartek", "#c8792c", "🥶", "wieje mi pod kurtkę", [], "8 godz. temu", 44), (VR, "", "", "@Adam_Małysz to dobrze czy źle?", ["pies"], "7 godz. temu", 126), ("Adam Małysz", "#c23b3b", "🎿", "pod narty dobrze. pod kurtkę źle", [], "10 min temu", 103)],
 "G4_elsa": [("Kacper", "#2f9c83", "🕺", "idę na sylwestra w samej bluzie, nie będzie zimno", [], "8 godz. temu", 35), (VR, "", "", "@Elsa słyszysz go?", [], "7 godz. temu", 117), ("Elsa", "#7fb9e6", "❄", "nawet ja biorę kurtkę", ["179"], "10 min temu", 92)],
 "G5_rodowicz": [("Kuba", "#3f7ad6", "📺", "kto w tym roku śpiewa na sylwestrze", [], "8 godz. temu", 38), (VR, "", "", "@Maryla_Rodowicz powiedz mu", [], "7 godz. temu", 112), ("Maryla Rodowicz", "#8a4fc0", "🎤", "nigdy nie zgadnie", [], "10 min temu", 87)],
 "H1_klotnia": [("Ania", "#c2556a", "🍽", "mąż i teść znowu kłócą się o politykę", [], "8 godz. temu", 61), (VR, "", "", "@Donald_Tusk @Mateusz_Morawiecki pogódźcie ich", ["pies2"], "7 godz. temu", 140), ("Mateusz Morawiecki", "#3b5fa8", "👔", "on zaczął", [], "20 min temu", 95), ("Donald Tusk", "#b3202c", "👔", "nieprawda. on", [], "10 min temu", 97)],
 "H2_malysz_jajo": [("Bartek", "#c8792c", "🥚", "to jajo dalej lata mi po głowie", [], "8 godz. temu", 44), (VR, "", "", "@Adam_Małysz jak oceniasz lot?", [], "7 godz. temu", 126), ("Adam Małysz", "#c23b3b", "🎿", "daleko, ale przy lądowaniu pękło", ["jajko"], "10 min temu", 103)],
 "H3_morawiecki": [("Paweł", "#46546b", "🤞", "obiecałem żonie, że to ostatnia kurtka", ["116"], "8 godz. temu", 52), (VR, "", "", "@Mateusz_Morawiecki dotrzyma?", [], "7 godz. temu", 131), ("Mateusz Morawiecki", "#3b5fa8", "👔", "ja obiecałem milion aut", [], "10 min temu", 98)],
 "H4_tusk": [("Kuba", "#3f7ad6", "📝", "ile zrobić postanowień na nowy rok", [], "8 godz. temu", 38), (VR, "", "", "@Donald_Tusk doradź", ["pies"], "7 godz. temu", 112), ("Donald Tusk", "#b3202c", "👔", "100. potem najwyżej się przełoży", [], "10 min temu", 97)],
 "G6_gessler": [("Natalia", "#b5533c", "🥗", "sałatka stoi w lodówce od wigilii", [], "8 godz. temu", 47), (VR, "", "", "@Magda_Gessler można jeszcze?", ["kot_cc0"], "7 godz. temu", 131), ("Magda Gessler", "#c79a3a", "🍽", "wyrzuć. razem z lodówką", [], "10 min temu", 88)],
 "I1_nawrocki": [("Magda", "", "", "mąż napisał listę zakupów", [], "8 godz. temu", 58), (VR, "", "", "@Karol_Nawrocki podpiszesz?", ["pies"], "7 godz. temu", 133), ("Karol Nawrocki", "", "", "weto", [], "10 min temu", 99)],
 "I2_mentzen": [("Dawid", "", "", "dostałem 100 zł podwyżki", [], "8 godz. temu", 49), (VR, "", "", "@Sławomir_Mentzen ile z tego zostanie?", ["kot_cc0"], "7 godz. temu", 127), ("Sławomir Mentzen", "", "", "wspomnienia", [], "10 min temu", 104)],
 "I3_swiatek": [("Kasia", "", "", "kurier rzucił mi paczkę przez płot", [], "8 godz. temu", 63), (VR, "", "", "@Iga_Świątek jak oceniasz?", [], "7 godz. temu", 141), ("Iga Świątek", "", "", "aut", [], "10 min temu", 108)],
 "I4_szczesny": [("Tomek", "", "", "paczka jedzie a mnie nie ma w domu", [], "8 godz. temu", 41), (VR, "", "", "@Wojciech_Szczęsny złapiesz?", ["pies2"], "7 godz. temu", 118), ("Wojciech Szczęsny", "", "", "już kończyłem karierę. dobra, dawaj", [], "10 min temu", 93)],
 "I5_lewy_pierog": [("Zuza", "", "", "brat zjadł mi ostatniego pieroga", [], "8 godz. temu", 57), (VR, "", "", "@Robert_Lewandowski co za to?", ["pies2"], "7 godz. temu", 129), ("Robert Lewandowski", "", "", "karny", [], "10 min temu", 101)],
 "I6_tusk_zona": [("Paweł", "", "", "jak powiedzieć żonie o trzeciej kurtce", ["143"], "8 godz. temu", 44), (VR, "", "", "@Donald_Tusk pomóż mu", [], "7 godz. temu", 122), ("Donald Tusk", "", "", "powiedz że to po poprzednikach", [], "10 min temu", 96)],
 "I7_morawiecki_konto": [("Kamil", "", "", "żona pyta gdzie są pieniądze z konta", [], "8 godz. temu", 51), (VR, "", "", "@Mateusz_Morawiecki co ma powiedzieć?", ["pies"], "7 godz. temu", 125), ("Mateusz Morawiecki", "", "", "że w excelu się zgadza", [], "10 min temu", 97)],
 "I8_trump": [("Bartek", "", "", "sąsiad znowu stanął na moim miejscu", [], "8 godz. temu", 48), (VR, "", "", "@Donald_Trump co robić?", [], "7 godz. temu", 137), ("Donald Trump", "", "", "cło. na sąsiada", [], "10 min temu", 106)],
 "I9_strasburger": [("Magda", "", "", "opowiedziałam żart przy stole i cisza", [], "8 godz. temu", 55), (VR, "", "", "@Karol_Strasburger znasz to?", ["pies2"], "7 godz. temu", 124), ("Karol Strasburger", "", "", "od 1994", [], "10 min temu", 102)],
 "I10_pudzian": [("Dawid", "", "", "szafa się nie domyka od kurtek", ["096", "116", "143", "179", "225"], "8 godz. temu", 46), (VR, "", "", "@Mariusz_Pudzianowski pomożesz?", [], "7 godz. temu", 131), ("Mariusz Pudzianowski", "", "", "domknięta. już się nie otworzy", [], "10 min temu", 100)],
 "I11_czubowna": [("Ania", "", "", "mąż wstał 1 stycznia przed 12", [], "8 godz. temu", 62), (VR, "", "", "@Krystyna_Czubówna co tu widzimy?", ["kot_cc0"], "7 godz. temu", 143), ("Krystyna Czubówna", "", "", "samiec opuszcza legowisko. idzie do lodówki", [], "10 min temu", 109)],
 "I13_lewy_zmywanie": [("Magda", "", "", "kto dziś zmywa po kolacji", [], "8 godz. temu", 54), (VR, "", "", "@Robert_Lewandowski twoja kolej", ["kot_cc0"], "7 godz. temu", 136), ("Robert Lewandowski", "", "", "jestem na spalonym", [], "10 min temu", 107)],
 "I14_gessler_kanapki": [("Dawid", "", "", "sam zrobiłem kanapki na sylwestra", [], "8 godz. temu", 47), (VR, "", "", "@Magda_Gessler ocenisz?", ["pies"], "7 godz. temu", 128), ("Magda Gessler", "", "", "a gdzie jedzenie?", [], "10 min temu", 99)],
 "I15_rodowicz_plany": [("Zuza", "", "", "kto nie ma planów na dzisiaj", [], "8 godz. temu", 59), (VR, "", "", "@Maryla_Rodowicz idziesz gdzieś?", ["kot_cc0"], "7 godz. temu", 139), ("Maryla Rodowicz", "", "", "do pracy", [], "10 min temu", 110)],
 "I16_malysz_slisko": [("Kamil", "", "", "wracam z sylwestra, strasznie ślisko", [], "8 godz. temu", 45), (VR, "", "", "@Adam_Małysz jakieś rady?", ["pies2"], "7 godz. temu", 130), ("Adam Małysz", "", "", "telemark", [], "10 min temu", 103)],
 "I17_mentzen_20zl": [("Kasia", "", "", "znalazłam 20 zł w starej kurtce", [], "8 godz. temu", 56), (VR, "", "", "@Sławomir_Mentzen co teraz?", ["pies"], "7 godz. temu", 134), ("Sławomir Mentzen", "", "", "nikomu nie mów", [], "10 min temu", 109)],
 "I18_tusk_silownia": [("Tomek", "", "", "od jutra chodzę na siłownię", [], "8 godz. temu", 48), (VR, "", "", "@Donald_Tusk ile wytrzyma?", ["pies2"], "7 godz. temu", 127), ("Donald Tusk", "", "", "do pierwszego sondażu", [], "10 min temu", 98)],
 "I19_morawiecki_porzadki": [("Zuza", "", "", "miałam posprzątać szafę w 2026", [], "8 godz. temu", 53), (VR, "", "", "@Mateusz_Morawiecki co teraz?", ["kot_cc0"], "7 godz. temu", 131), ("Mateusz Morawiecki", "", "", "przesuń termin", [], "10 min temu", 102)],
 "I20_lewy_szef": [("Dawid", "", "", "szef pisze do mnie w sobotę", [], "8 godz. temu", 57), (VR, "", "", "@Robert_Lewandowski odpisałbyś?", ["pies"], "7 godz. temu", 138), ("Robert Lewandowski", "", "", "po gwizdku nie gram", [], "10 min temu", 111)],
 "I21_malysz_kanapa": [("Magda", "", "", "leżę na kanapie od wczoraj", [], "8 godz. temu", 49), (VR, "", "", "@Adam_Małysz jaka ocena?", ["kot_cc0"], "7 godz. temu", 129), ("Adam Małysz", "", "", "styl dobry. odległość zero", [], "10 min temu", 105)],
 "I22_mentzen_sweter": [("Zuza", "", "", "za ile sprzedać sweter od cioci", [], "8 godz. temu", 55), (VR, "", "", "@Sławomir_Mentzen doradzisz?", ["pies2"], "7 godz. temu", 133), ("Sławomir Mentzen", "", "", "za gotówkę", [], "10 min temu", 108)],
 "I23_tusk_smieci": [("Magda", "", "", "mąż mówi że zaraz wyniesie śmieci", [], "8 godz. temu", 58), (VR, "", "", "@Donald_Tusk kiedy to będzie?", ["kot_cc0"], "7 godz. temu", 137), ("Donald Tusk", "", "", "w drugiej kadencji", [], "10 min temu", 104)],
 "I24_lewy_sylwester": [("Kamil", "", "", "sylwester skończył się o 6 rano", [], "8 godz. temu", 51), (VR, "", "", "@Robert_Lewandowski jaki wynik?", ["pies"], "7 godz. temu", 135), ("Robert Lewandowski", "", "", "przegrana po karnych", [], "10 min temu", 110)],
 "L01_urzad": [("Sławomir Mentzen", "", "", "urząd skarbowy toruń kiedy zamykają", [], "8 godz. temu", 73), (VR, "", "", "sławek to nie google, po południu", ["pies2"], "7 godz. temu", 141), ("Sławomir Mentzen", "", "", "ale na zawsze", [], "10 min temu", 96)],
 "L02_partia": [("Mateusz Morawiecki", "", "", "szukam nazwy dla nowej partii", [], "8 godz. temu", 76), (VR, "", "", "mati daj „lata mi jajo”", ["jajko"], "7 godz. temu", 144), ("Mateusz Morawiecki", "", "", "donek już zajął", [], "3 godz. temu", 99), ("Donald Tusk", "", "", "szukaj dalej", [], "10 min temu", 91)],
 "L03_podatek": [(VR, "", "", "@Sławomir_Mentzen jajo ci lata nad toruniem", ["jajko"], "8 godz. temu", 141), ("Sławomir Mentzen", "", "", "opodatkowane?", [], "3 godz. temu", 102), (VR, "", "", "jeszcze nie", [], "1 godz. temu", 94), ("Sławomir Mentzen", "", "", "to niech lata", [], "10 min temu", 123)],
 "L04_drogeria": [("Sławomir Mentzen", "", "", "chodzę godzinę po drogerii i nic nie lata", [], "8 godz. temu", 82), (VR, "", "", "sławek trzeba nucić", ["pies"], "7 godz. temu", 150), ("Sławomir Mentzen", "", "", "nuciłem. kazali wyjść", [], "10 min temu", 105)],
 "L05_weto_kurtka": [("Donald Tusk", "", "", "jest ta kurtka w L", [], "8 godz. temu", 85), ("Karol Nawrocki", "", "", "weto", [], "7 godz. temu", 153), (VR, "", "", "karol to nie ustawa", ["143"], "3 godz. temu", 108), ("Karol Nawrocki", "", "", "ale donek chce", [], "10 min temu", 129)],
 "L06_weto_jajo": [("Donald Tusk", "", "", "trzeci dzień lata mi jajo, jak to wyłączyć", [], "8 godz. temu", 88), (VR, "", "", "donek wszystkim lata", ["jajko"], "7 godz. temu", 156), ("Karol Nawrocki", "", "", "mogę zawetować", [], "3 godz. temu", 111), ("Donald Tusk", "", "", "pierwszy raz proszę", [], "10 min temu", 103)],
 "L07_nowy_rok": [("Donald Tusk", "", "", "karol szczęśliwego nowego roku", [], "8 godz. temu", 91), ("Karol Nawrocki", "", "", "muszę najpierw przeczytać", [], "7 godz. temu", 159), (VR, "", "", "karol to są życzenia", ["pies2"], "3 godz. temu", 114), ("Karol Nawrocki", "", "", "weto", [], "10 min temu", 106)],
 "L08_zaden": [("Karol Nawrocki", "", "", "kto wygrał polityka roku", [], "8 godz. temu", 94), (VR, "", "", "żaden, karol", ["kot_cc0"], "7 godz. temu", 162), ("Donald Tusk", "", "", "głosowałem na niego", [], "10 min temu", 117)],
 "L09_przymierzalnia": [("Jarosław Kaczyński", "", "", "jest u was mateusz", [], "8 godz. temu", 97), ("Mateusz Morawiecki", "", "", "powiedz że mnie nie ma", [], "7 godz. temu", 165), (VR, "", "", "nie ma go jarek", ["pies2"], "3 godz. temu", 120), ("Jarosław Kaczyński", "", "", "a tych trzydziestu w przymierzalni to kto", [], "10 min temu", 112)],
 "L10_koszulki": [("Mateusz Morawiecki", "", "", "zrobicie trzydzieści koszulek z napisem", [], "8 godz. temu", 100), (VR, "", "", "mati a co ma być napisane", ["pies"], "7 godz. temu", 168), ("Jarosław Kaczyński", "", "", "przepraszam jarek", [], "10 min temu", 123)],
 "L11_nuce": [("Jarosław Kaczyński", "", "", "od wigilii nucę to jajo", [], "8 godz. temu", 103), (VR, "", "", "wszyscy nucą jarek, donek też", ["jajko"], "7 godz. temu", 171), ("Jarosław Kaczyński", "", "", "to już nie nucę", [], "10 min temu", 126)],
 "L12_krzesla": [("Mateusz Morawiecki", "", "", "robię sylwestra, wpada trzydziestu znajomych", [], "8 godz. temu", 106), (VR, "", "", "mati a masz krzesła", ["pies"], "7 godz. temu", 174), ("Jarosław Kaczyński", "", "", "mają wrócić", [], "10 min temu", 129)],
 "M01_tekst_makowki": [("Donald Tusk", "", "", "karol zamiast ustawy wysłałem ci tekst makówki", [], "8 godz. temu", 79), ("Karol Nawrocki", "", "", "już podpisałem", [], "7 godz. temu", 147), ("Donald Tusk", "", "", "karol tam lata jajo", ["jajko"], "3 godz. temu", 99), ("Karol Nawrocki", "", "", "dlatego podpisałem", [], "10 min temu", 121)],
 "M02_siri": [("Karol Nawrocki", "", "", "siri wyłącz makówkę", [], "8 godz. temu", 83), (VR, "", "", "karol to nie siri", ["pies2"], "7 godz. temu", 151), ("Donald Tusk", "", "", "siri głośniej", [], "10 min temu", 103)],
 "M03_ile_pokoi": [("Mateusz Morawiecki", "", "", "makówka dom ile pokoi", [], "8 godz. temu", 87), (VR, "", "", "mati to tytuł piosenki", ["kot_cc0"], "7 godz. temu", 155), ("Mateusz Morawiecki", "", "", "to gdzie ja teraz mieszkam", [], "10 min temu", 107)],
 "M04_czekanie": [("Mateusz Morawiecki", "", "", "jarek ustawił makówkę na czekanie", [], "8 godz. temu", 91), (VR, "", "", "mati długo już czekasz", ["pies"], "7 godz. temu", 159), ("Mateusz Morawiecki", "", "", "umiem drugą zwrotkę", [], "10 min temu", 111)],
 "M05_telemark": [("Donald Tusk", "", "", "przez makówkę od świąt lata mi jajo", [], "8 godz. temu", 95), (VR, "", "", "donek z tym to do adama", ["jajko"], "7 godz. temu", 163), ("Adam Małysz", "", "", "a telemark był?", [], "10 min temu", 115)],
 "M06_klucze": [("Mateusz Morawiecki", "", "", "mam jeszcze klucze od starej pracy", [], "8 godz. temu", 99), (VR, "", "", "mati to oddaj jarkowi", ["pies2"], "7 godz. temu", 167), ("Mateusz Morawiecki", "", "", "zmienił zamki", [], "10 min temu", 119)],
 "M07_ksef": [("Kamil", "", "", "od rana nie działa mi ksef", [], "8 godz. temu", 103), (VR, "", "", "@Sławomir_Mentzen sławek pomóż człowiekowi", ["pies"], "7 godz. temu", 171), ("Sławomir Mentzen", "", "", "gratuluję", [], "10 min temu", 123)],
 "M08_polar": [("Ola", "", "", "sprzedacie mi coś po 22", [], "8 godz. temu", 107), ("Karol Nawrocki", "", "", "nie", [], "7 godz. temu", 175), (VR, "", "", "karol my mamy tylko ciuchy", ["kot_cc0"], "3 godz. temu", 127), ("Karol Nawrocki", "", "", "to polar można", [], "10 min temu", 149)],
 "M09_podpis": [("Kuba", "", "", "ktoś puka, udawać że mnie nie ma?", [], "8 godz. temu", 111), (VR, "", "", "kuba siedź cicho", ["pies2"], "7 godz. temu", 179), ("Mateusz Morawiecki", "", "", "kuba ja tylko po jeden podpis", [], "10 min temu", 131)],
 "M10_setka": [("Karol Nawrocki", "", "", "postanowienie na ten rok: dobić do setki", [], "8 godz. temu", 115), (VR, "", "", "karol w wyciskaniu?", ["pies"], "7 godz. temu", 183), ("Donald Tusk", "", "", "w wetach", [], "10 min temu", 135)],
 "M11_ile_serii": [("Robert Lewandowski", "", "", "mam wolny dzień, co się wtedy robi", [], "8 godz. temu", 119), (VR, "", "", "robert leży się na kanapie", ["pies2"], "7 godz. temu", 187), ("Robert Lewandowski", "", "", "ile serii", [], "10 min temu", 139)],
 "K01_babcia": [("Kamil", "", "", "babcia dała mi 200 zł w kopercie", [], "7 godz. temu", 48), (VR, "", "", "@Sławomir_Mentzen zgłaszać to?", ["pies2"], "6 godz. temu", 121), ("Sławomir Mentzen", "", "", "jaka babcia?", [], "10 min temu", 97)],
 "K02_polknij": [("Dawid", "", "", "żona szuka paragonu za mój nowy telefon", [], "8 godz. temu", 51), (VR, "", "", "@Sławomir_Mentzen co robić?", [], "7 godz. temu", 126), ("Sławomir Mentzen", "", "", "połknij", [], "10 min temu", 101)],
 "K03_wyplata": [("Zuza", "", "", "dostałam dziś pierwszą wypłatę w życiu", [], "9 godz. temu", 54), (VR, "", "", "@Sławomir_Mentzen pogratulujesz?", ["pies"], "8 godz. temu", 131), ("Sławomir Mentzen", "", "", "komu?", [], "10 min temu", 105)],
 "K04_zeruje": [("Magda", "", "", "stary na kacu piąty raz otwiera lodówkę", [], "7 godz. temu", 57), (VR, "", "", "@Krystyna_Czubówna co on robi?", [], "6 godz. temu", 136), ("Krystyna Czubówna", "", "", "żeruje", [], "10 min temu", 109)],
 "K05_fifa": [("Tomek", "", "", "przegrałem z młodym w fifę 0:7", [], "8 godz. temu", 60), (VR, "", "", "@Donald_Trump jaki wynik?", [], "7 godz. temu", 141), ("Donald Trump", "", "", "wygrałeś", [], "10 min temu", 113)],
 "K06_polka": [("Michał", "", "", "żona pyta czemu półka dalej nie wisi", [], "9 godz. temu", 63), (VR, "", "", "@Donald_Tusk co powiedzieć?", ["pies"], "8 godz. temu", 146), ("Donald Tusk", "", "", "Nawrocki zawetował", [], "10 min temu", 117)],
 "K07_lista": [("Kamil", "", "", "żona wysłała listę zakupów na sylwestra", [], "7 godz. temu", 66), (VR, "", "", "@Karol_Nawrocki rzucisz okiem?", [], "6 godz. temu", 151), ("Karol Nawrocki", "", "", "nie czytałem, ale nie", [], "10 min temu", 121)],
 "K08_brutto": [("Kasia", "", "", "zostało mi 12 zł do wypłaty", [], "8 godz. temu", 69), (VR, "", "", "@Sławomir_Mentzen da się żyć?", ["kot_cc0"], "7 godz. temu", 156), ("Sławomir Mentzen", "", "", "brutto?", [], "10 min temu", 125)],
 "K09_clo": [("Dawid", "", "", "szwagier od roku wisi mi 200 zł", [], "9 godz. temu", 72), (VR, "", "", "@Donald_Trump jak odzyskać?", ["pies2"], "8 godz. temu", 161), ("Donald Trump", "", "", "cło na szwagra", [], "10 min temu", 129)],
 "K10_tesciowa": [("Tomek", "", "", "teściowa pyta ile zarabiam", [], "7 godz. temu", 75), (VR, "", "", "@Sławomir_Mentzen co powiedzieć?", [], "6 godz. temu", 166), ("Sławomir Mentzen", "", "", "odmów zeznań", [], "10 min temu", 133)],
 "K11_faktura": [("Magda", "", "", "facet na randce wziął fakturę za kolację", [], "8 godz. temu", 78), (VR, "", "", "@Sławomir_Mentzen uciekać?", ["kot_cc0"], "7 godz. temu", 171), ("Sławomir Mentzen", "", "", "to ten jedyny", [], "10 min temu", 137)],
 "K12_byla": [("Michał", "", "", "była napisała do mnie o północy", [], "9 godz. temu", 81), (VR, "", "", "@Zenek_Martyniuk odpisać jej?", [], "8 godz. temu", 176), ("Zenek Martyniuk", "", "", "jakie ma oczy?", [], "10 min temu", 141)],
 "K13_sniadanie": [("Zuza", "", "", "chłopak zrobił mi śniadanie na kaca", [], "7 godz. temu", 84), (VR, "", "", "@Magda_Gessler i jak?", ["jajko"], "6 godz. temu", 181), ("Magda Gessler", "", "", "zamykamy chłopaka", [], "10 min temu", 145)],
 "K14_ekipa": [("Dawid", "", "", "połowa ekipy olała mojego sylwestra", [], "8 godz. temu", 87), (VR, "", "", "@Jarosław_Kaczyński co robić?", [], "7 godz. temu", 186), ("Jarosław Kaczyński", "", "", "wyrzuć drugą połowę", [], "10 min temu", 149)],
 "K15_martwy": [("Tomek", "", "", "wracam o szóstej rano, żona nie śpi", [], "7 godz. temu", 52), (VR, "", "", "@Krystyna_Czubówna jak przeżyć?", [], "6 godz. temu", 128), ("Krystyna Czubówna", "", "", "udawaj martwego", [], "10 min temu", 101)],
 "K16_szwagier": [("Magda", "", "", "szwagier od sylwestra leży na naszej kanapie", [], "8 godz. temu", 56), (VR, "", "", "@Krystyna_Czubówna co robić?", ["pies2"], "7 godz. temu", 134), ("Krystyna Czubówna", "", "", "nie dokarmiać", [], "10 min temu", 106)],
 "K17_pizza": [("Kamil", "", "", "została mi zimna pizza z sylwestra", [], "9 godz. temu", 60), (VR, "", "", "@Robert_Lewandowski chcesz kawałek?", ["pies"], "8 godz. temu", 140), ("Robert Lewandowski", "", "", "daj powąchać", [], "10 min temu", 111)],
 "K18_waga": [("Zuza", "", "", "waga pokazuje 5 kilo więcej po świętach", [], "7 godz. temu", 64), (VR, "", "", "@Donald_Trump co teraz?", [], "6 godz. temu", 146), ("Donald Trump", "", "", "zwolnij wagę", [], "10 min temu", 116)],
 "K19_parkiet": [("Kasia", "", "", "kumpel tańczy sam na środku parkietu", [], "8 godz. temu", 68), (VR, "", "", "@Krystyna_Czubówna co on robi?", ["kot_cc0"], "7 godz. temu", 152), ("Krystyna Czubówna", "", "", "odstrasza samice", [], "10 min temu", 121)],
 "K20_ryz": [("Dawid", "", "", "po sylwestrze został mi tylko ryż", [], "9 godz. temu", 72), (VR, "", "", "@Mateusz_Morawiecki wyżyję?", [], "8 godz. temu", 158), ("Mateusz Morawiecki", "", "", "cała miska? bogato", [], "10 min temu", 126)],
 "I12_zenek": [("Kasia", "", "", "jaki kolor kurtki pasuje do moich oczu", ["196"], "8 godz. temu", 53), (VR, "", "", "@Zenek_Martyniuk pomożesz?", [], "7 godz. temu", 119), ("Zenek Martyniuk", "", "", "zielony. zawsze zielony", [], "10 min temu", 94)],
}
FOTO = {"Magda": "koza2.jpg", "Dawid": "kon.jpg", "Kasia": "kot_okulary.jpg", "Tomek": "pies_czarny.jpg", "Zuza": "palma.jpg", "Kamil": "owce.jpg", "Michał": "auto.jpg", "Karol Nawrocki": "nawrocki.jpg", "Sławomir Mentzen": "mentzen.jpg", "Iga Świątek": "swiatek.jpg", "Wojciech Szczęsny": "szczesny.jpg", "Donald Trump": "trump.jpg", "Karol Strasburger": "strasburger.jpg", "Mariusz Pudzianowski": "pudzian.jpg", "Krystyna Czubówna": "czubowna.jpg", "Zenek Martyniuk": "zenek.jpg", "Donald Tusk": "tusk.jpg", "Mateusz Morawiecki": "morawiecki.jpg", "Robert Lewandowski": "lewandowski.jpg", "Adam Małysz": "malysz.jpg", "Magda Gessler": "gessler.jpg", "Maryla Rodowicz": "rodowicz.jpg", "Krzysztof Ibisz": "ibisz.jpg", "Jarosław Kaczyński": "kaczynski.jpg", "Ania": "palma.jpg", "Bartek": "auto.jpg", "Paweł": "mops.jpg", "Kuba": "pudel.jpg", "Ola": "kot_okulary.jpg", "Natalia": "koza.jpg"}
TT = os.environ.get("VR_TT", "")  # katalog ze zdjeciami profilowymi z TikToka (poza repo); bez niego zdjecia na wolnej licencji
def foto(kto): p = os.path.join(TT, FOTO[kto]); return p if TT and os.path.exists(p) else I + "av/" + FOTO[kto]
FOTO = {k: v for k, v in FOTO.items() if os.path.exists(foto(k))}
def kciuk(d, x, y):  # lapka w dol jak na TikToku
    d.line([(x+9, y+4), (x+24, y+4), (x+29, y+17), (x+27, y+20), (x+19, y+20), (x+20, y+29), (x+16, y+31), (x+9, y+19), (x+9, y+4)], fill=WHITE, width=3, joint="curve"); d.line([(x+9, y+19), (x+2, y+19), (x+2, y+4), (x+9, y+4)], fill=WHITE, width=3, joint="curve")
def emoji(e, s):
    g = Image.new("RGBA", (150, 140), (0, 0, 0, 0)); ImageDraw.Draw(g).text((0, 0), e, font=EMO, embedded_color=True); g = g.crop(g.getbbox()); g.thumbnail((s, s), Image.LANCZOS); return g
def avatar(kto, bg, e, s):
    k = s * 4
    if kto == VR: a = Image.open(R + "/rolki/vintageroom/profilowe/profil_A_monogram.jpg").convert("RGB").resize((k, k), Image.LANCZOS)
    elif kto in FOTO: a = Image.open(foto(kto)).convert("RGB").resize((k, k), Image.LANCZOS)
    else:
        a = Image.new("RGB", (k, k), bg); g = emoji(e, 136).resize((int(k*.66),)*2, Image.LANCZOS); a.paste(g, ((k-g.width)//2, (k-g.height)//2), g)
    m = Image.new("L", (k, k), 0); ImageDraw.Draw(m).ellipse((0, 0, k-1, k-1), fill=255); a.putalpha(m); return a.resize((s, s), Image.LANCZOS)
def zdjecie(ids, w):
    im = Image.new("RGB", (w, w), "#d9d4cc")
    if os.path.exists(I + ids[0] + ".jpg"): im = Image.open(I + ids[0] + ".jpg").convert("RGB").resize((w, w), Image.LANCZOS)
    elif ids == ["kot_cc0"]:
        c = Image.open(I + "kot_cc0.png").convert("RGB"); h = c.height; im = c.crop((40, 0, 40 + h, h)).resize((w, w), Image.LANCZOS)
    else:
        n = 1 if len(ids) == 1 else 2 if len(ids) < 5 else 3; c = w // n; g0 = (w - c*((len(ids)+n-1)//n)) // 2
        for i, x in enumerate(ids):
            t = Image.open(I + x + ".png").convert("RGBA"); t.thumbnail((int(c*.88),)*2, Image.LANCZOS); im.paste(t, ((i % n)*c + (c-t.width)//2 + (c//2 if len(ids) == 5 and i > 2 else 0), g0 + (i//n)*c + (c-t.height)//2), t)
    m = Image.new("L", (w*4, w*4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w*4-1, w*4-1), 64, fill=255); im.putalpha(m.resize((w, w), Image.LANCZOS)); return im
def grad(w, h):
    a, b = (36, 24, 66), (72, 20, 34); g = Image.new("RGB", (1, h)); [g.putpixel((0, y), tuple(int(a[k] + (b[k]-a[k])*y/h) for k in range(3))) for y in range(h)]; return g.resize((w, h))
def serce(d, x, y):
    f = [(x+16, y+30), (x+3, y+17), (x+1, y+9), (x+5, y+3), (x+11, y+3), (x+16, y+8), (x+21, y+3), (x+27, y+3), (x+31, y+9), (x+29, y+17), (x+16, y+30)]
    d.line(f, fill=WHITE, width=3, joint="curve")
def linie(d, toks, wmax):
    out, x, sp = [[]], 0, d.textlength(" ", font=FT)
    for t in toks:
        w = d.textlength(t[0], font=FT)
        if x and x + w > wmax: out.append([]); x = 0
        out[-1].append((x, t)); x += w + sp
    return out
def panel(watek):
    IW = 250 if len(watek) > 3 else 270 if sum(bool(x[4]) for x in watek) > 1 else 380; im = grad(1080, 1700).convert("RGBA"); d = ImageDraw.Draw(im); y = 44
    for i, (kto, bg, e, txt, img, czas, lub) in enumerate(watek):
        s = 104 if i == 0 else 92; ax = 62 if i == 0 else 150; tx = ax + s + 26
        im.alpha_composite(avatar(kto, bg, e, s), (ax, y)); d.text((tx, y), kto, font=FN, fill=(206, 198, 212)); w = d.textlength(kto, font=FN)
        if kto == VR: d.text((tx + w + 12, y), "· Twórca", font=FN, fill=CYAN)
        y += 52;
        toks = [(w, CYAN if t[0] == "@" else WHITE) for t in txt.split() for w in t.split("_")]  # @Imie_Nazwisko = oznaczenie
        for ln in linie(d, toks, 860 - tx):
            for x, (t, c) in ln: d.text((tx + x, y), t, font=FT, fill=c)
            y += 58
        if img:
            z = zdjecie(img, IW); im.alpha_composite(z, (tx, y + 12)); y += IW + 22
        y += 12; d.text((tx, y), czas, font=FM, fill=GREY); d.text((tx + d.textlength(czas, font=FM) + 34, y), "Odpowiedz", font=FMB, fill=(214, 206, 220))
        serce(d, 700, y + 4); d.text((742, y), str(lub), font=FM, fill=GREY); kciuk(d, 818, y + 4); y += 40 + 38
    return im.crop((0, 0, 1080, y + 4)).convert("RGB")
KOD = "L01 M02 M04 L04 K08 M01 K06 K10 K11 M06 M03 M05 K03".split()
if __name__ == "__main__":
    for n, wt in J.items():
        if len(sys.argv) > 1 and sys.argv[1] not in n: continue
        p = panel(wt); y0 = max(230, (1920 - p.height)//2 - 110); assert y0 + p.height <= 1480, (n, y0 + p.height)
        bg = p.resize((1080, 1920)).filter(ImageFilter.GaussianBlur(95)); bg.paste(p, (0, y0)); bg.save(O + n + ".jpg", quality=94); print(n, p.height, y0)
        if n[:3] in KOD:  # delikatna wstawka z kodem rabatowym pod watkiem
            d = ImageDraw.Draw(bg); d.text((62, min(y0 + p.height + 22, 1450)), "vintageroom.pl  ·  kod TIKTOK10", font=FM, fill=(196, 186, 204)); bg.save(O + n + "_kod.jpg", quality=94)
