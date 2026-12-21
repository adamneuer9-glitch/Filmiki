#!/usr/bin/env python3
"""Rolki-czaty w stylu wiadomosci prywatnych: gradient, fioletowe dymki sklepu, statyczny kadr, bez dzwieku."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
X0, X1, Y0, Y1 = 110, 860, 250, 1450
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
FS, LH, PX, PY, R = 40, 52, 30, 22, 40
font = ImageFont.truetype(F % "Regular", FS)
small = ImageFont.truetype(F % "Regular", 28)
MAXW = 540

T, M, D, TM = "them", "me", "div", "time"
SPECS = [
    dict(name="VR18_polowka", dur=12, items=[
        (T, "hej, sprzedaliście wczoraj polówkę ralph lauren w rozmiarze L?"),
        (M, "tak, poszła wczoraj. a co?"),
        (T, "bo wisi u mnie w szafie"),
        (M, "to chyba dobrze?"),
        (D, ""),
        (T, "no kurwa nie. ja noszę S")]),
    dict(name="VR19_balkon", dur=12, items=[
        (T, "hej, ta kurtka north face jest ciepła?"),
        (M, "bardzo. na narty czy na miasto?"),
        (T, "na balkon"),
        (M, "na balkon?"),
        (D, ""),
        (T, "no kurwa. jej mąż wrócił dzień wcześniej")]),
    dict(name="VR20_mleko", dur=12, items=[
        (T, "hej, macie jakąś kurtkę z 2009?"),
        (M, "może się znaleźć. czemu akurat 2009?"),
        (T, "szukam prezentu dla taty"),
        (M, "spoko. jaki nosi rozmiar?"),
        (D, ""),
        (T, "nie wiem kurwa. w 2009 wyszedł po mleko")]),
    dict(name="VR21_zwrot", dur=12, items=[
        (T, "hej, zwrot jest do 14 dni?"),
        (M, "tak, 14 dni"),
        (T, "a chłopaka też przyjmiecie?"),
        (M, "kupiłaś go u nas?"),
        (D, ""),
        (T, "nie kurwa. ale też był z drugiej ręki i miał ukryte wady")]),
    dict(name="VR22_pogrzeb", dur=12, items=[
        (T, "hej, macie coś czarnego na pogrzeb?"),
        (M, "mamy. przykro mi. kto umarł?"),
        (T, "jeszcze nikt"),
        (M, "jak to jeszcze?"),
        (D, ""),
        (T, "no kurwa. żona właśnie liczy ile u was wydałem")]),
    dict(name="VR23_studia", dur=12, items=[
        (T, "boję się powiedzieć starym że rzuciłem studia"),
        (M, "to kup kurtkę north face"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "bo będziesz spał na dworze")]),
    dict(name="VR24_wigilia", dur=12, items=[
        (T, "hej, macie sweter na wigilię u teściów?"),
        (M, "elegancki czy na luzie?"),
        (T, "taki żeby nie było widać krwi"),
        (M, "co kurwa"),
        (D, ""),
        (T, "teść znowu zapyta kiedy wnuki")]),
    dict(name="VR25_kieszen", dur=12, items=[
        (T, "hej, po kim jest ta kurtka co kupiłem?"),
        (M, "nie wiemy. a co?"),
        (T, "w kieszeni był numer telefonu"),
        (M, "i zadzwoniłeś?"),
        (D, ""),
        (T, "no kurwa. odebrała moja żona")]),
    dict(name="VR26_maz", dur=12, items=[
        (T, "hej, skupujecie vintage?"),
        (M, "zależy. co masz?"),
        (T, "męża. rocznik 83"),
        (M, "w jakim stanie?"),
        (D, ""),
        (T, "ślady użytkowania. nie działa od 2019")]),
    dict(name="VR27_paczkomat", dur=12, items=[
        (T, "hej, ta kurtka zmieści się do paczkomatu?"),
        (M, "zmieści. czemu pytasz?"),
        (T, "a ja?"),
        (M, "co kurwa"),
        (D, ""),
        (T, "żona wymieniła zamki")]),
    dict(name="VR28_wiezienie", dur=13, items=[
        (T, "hej, ile kosztuje wysyłka?"),
        (M, "14,99 paczkomatem"),
        (T, "a do więzienia?"),
        (M, "co"),
        (D, ""),
        (T, "chłopak siedzi za kradzież kurtki north face. mówiłam kurwa żeby kupił u was")]),
    dict(name="VR29_bogaty", dur=12, items=[
        (T, "hej, macie coś żeby wyglądać na bogatego?"),
        (M, "polówka ralph lauren"),
        (T, "a żeby być bogatym?"),
        (D, ""),
        (M, "gdybyśmy kurwa wiedzieli, nie sprzedawalibyśmy używanych swetrów")]),
    dict(name="VR30_stary", dur=12, items=[
        (T, "dziewczyna mówi że ubieram się jak mój stary"),
        (M, "i chcesz coś młodszego?"),
        (T, "nie. coś lepszego niż on"),
        (M, "czemu?"),
        (D, ""),
        (T, "bo kurwa odeszła do niego")]),
    dict(name="VR31_matura", dur=11, items=[
        (T, "boję się że nie zdam matury"),
        (M, "to kup polar"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "na magazynie jest zimno")]),
    dict(name="VR32_prawko", dur=11, items=[
        (T, "nie zdałem prawka szósty raz"),
        (M, "to kup kurtkę przeciwdeszczową"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "autobus też ci ucieknie")]),
    dict(name="VR33_szef", dur=11, items=[
        (T, "szef wezwał mnie jutro na rozmowę"),
        (M, "to kup polówkę ralph lauren"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "w urzędzie pracy też wypada wyglądać")]),
    dict(name="VR34_masa", dur=11, items=[
        (T, "jestem na masie"),
        (M, "to kup większy sweter"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "bo to nie jest masa")]),
    dict(name="VR35_crush", dur=11, items=[
        (T, "zaprosiłem crusha na randkę"),
        (M, "to kup gruby sweter"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "będzie ci cieplej jak nie przyjdzie")]),
    dict(name="VR36_mama", dur=11, items=[
        (T, "mam 30 lat i dalej mieszkam z mamą"),
        (M, "to kup jej sweter"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "bo to ona ma z tobą przejebane")]),
    dict(name="VR37_lysy", dur=11, items=[
        (T, "chyba zaczynam łysieć"),
        (M, "to kup kurtkę z kapturem"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "wiesz po co")]),
    dict(name="VR38_nic", dur=11, items=[
        (T, "starzy mówią że nic ze mnie nie będzie"),
        (M, "to kup polówkę ralph lauren"),
        (T, "i coś ze mnie będzie?"),
        (D, ""),
        (M, "dalej nic. ale w polówce")]),
    dict(name="VR39_rzucila", dur=11, items=[
        (T, "rzuciła mnie dziewczyna"),
        (M, "to kup sweter ralph lauren"),
        (T, "i wróci?"),
        (D, ""),
        (M, "nie. ale jej nowy też u nas kupuje")]),
    dict(name="VR40_oszczednosci", dur=11, items=[
        (T, "mam 25 lat i zero oszczędności"),
        (M, "to kup polówkę ralph lauren"),
        (T, "za co??"),
        (D, ""),
        (M, "no właśnie")]),
    dict(name="VR41_osiemnastka", dur=11, items=[
        (T, "nikt nie przyszedł na moją osiemnastkę"),
        (M, "to kup dwa swetry"),
        (T, "czemu dwa"),
        (D, ""),
        (M, "jeden powieś na krześle. będzie was więcej")]),
    dict(name="VR42_poprawka", dur=11, items=[
        (T, "mam poprawkę z matmy"),
        (M, "to kup kurtkę z dużymi kieszeniami"),
        (T, "na ściągi?"),
        (D, ""),
        (M, "na CV")]),
    dict(name="VR43_przystojny", dur=11, items=[
        (T, "mama mówi że jestem przystojny"),
        (M, "to nic nie kupuj"),
        (T, "czemu?"),
        (D, ""),
        (M, "szkoda kasy. tylko ona tak uważa")]),
    dict(name="VR44_nowe_zycie", dur=11, items=[
        (T, "chcę zacząć nowe życie"),
        (M, "to kup kurtkę z drugiej ręki"),
        (T, "czemu z drugiej?"),
        (D, ""),
        (M, "poprzedni właściciel jakoś sobie radził")]),
    dict(name="VR45_klasowe", dur=11, items=[
        (T, "idę na spotkanie klasowe po 10 latach"),
        (M, "to kup polówkę ralph lauren"),
        (T, "żeby wyglądać na kogoś?"),
        (D, ""),
        (M, "żeby nie pytali gdzie pracujesz")]),
    dict(name="VR46_ojciec", dur=11, items=[
        (T, "jutro poznaję jej ojca"),
        (M, "to kup polar"),
        (T, "polar??"),
        (D, ""),
        (M, "lekki. dobrze się w nim ucieka")]),
    dict(name="VR47_babcia", dur=11, y=520, items=[
        (T, "hej, usuniecie moją opinię spod kurtki?"),
        (M, "jasne! coś nie tak z kurtką?"),
        (T, "kurtka super. ale rodzina myśli że zbierałem na operację babci")]),
    dict(name="VR48_pietro", dur=13, items=[
        (T, "hej, mogę zmienić adres dostawy?"),
        (M, "jasne, na jaki?"),
        (T, "ten sam blok, piętro wyżej"),
        (M, "przeprowadzka?"),
        (D, ""),
        (T, "NIE KURWA. SWETER BYŁ DLA MĘŻA, A ON OD WCZORAJ MIESZKA U SĄSIADKI")]),
    dict(name="VR49_ojciec_xl", dur=13, items=[
        (T, "hej, mogę wymienić sweter z M na XL?"),
        (M, "jasne! chłopak urósł?"),
        (T, "nie. zmienił się"),
        (M, "przytył?"),
        (D, ""),
        (T, "ZMIENIŁ SIĘ NA SWOJEGO OJCA. NIE OCENIAJ MNIE KURWA")]),
    dict(name="VR50_rocznica", dur=13, items=[
        (T, "hej, do kiedy mogę zwrócić sweter?"),
        (M, "14 dni. nie pasuje?"),
        (T, "pasuje. to był prezent na rocznicę"),
        (M, "nie spodobał się?"),
        (D, ""),
        (T, "SPODOBAŁ. JEGO ŻONIE TEŻ. NIE WIEDZIAŁAM ŻE JĄ MA KURWA")]),
    dict(name="VR51_fundacja", dur=13, items=[
        (T, "hej, wystawicie fakturę na firmę?"),
        (M, "jasne. na kogo?"),
        (T, "na fundację dla bezdomnych piesków"),
        (M, "..."),
        (D, ""),
        (T, "spokojnie. pieski nie umieją czytać wyciągów")]),
    dict(name="VR52_mleko", dur=12, items=[
        (TM, "wczoraj, 18:41"),
        (T, "kiedy dacie mi coś za darmo"),
        (M, "jak twój stary wróci z mlekiem"),
        (TM, "Dzisiaj, 14:26"),
        (T, "wrócił"),
        (T, "z drugą rodziną"),
        (M, "dobra kurwa. podaj rozmiar")]),
    dict(name="VR53_siostra", dur=14, y=360, items=[
        (T, "hej, ile osób kupiło u was ten zielony sweter?"),
        (M, "jedna. każda rzecz jest u nas tylko jedna"),
        (T, "na pewno?"),
        (M, "na pewno. czemu?"),
        (D, ""),
        (T, "BO KUPIŁAM GO MĘŻOWI. A NA ZDJĘCIU MA GO MOJA SIOSTRA. W ŁÓŻKU KURWA")]),
    dict(name="VR54_kurier", dur=14, y=500, title="Tata", me=(42, 122, 250), items=[
        (T, "Ile razy w tym miesiącu był u nas kurier?"),
        (M, "ze 3. to moje paczki z vintage room"),
        (T, "A zamawiałeś coś na wtorek?"),
        (M, "nie. czemu"),
        (T, "BO BYŁ 40 MINUT I WYSZEDŁ BEZ PACZKI. GDZIE JEST MATKA")]),
    dict(name="VR55_nic_krotka", reveal=True, hold=3.0, y=520, items=[
        (T, "starzy mówią że nic ze mnie nie będzie"),
        (M, "to kup polówkę ralph lauren"),
        (T, "i coś ze mnie będzie?"),
        (D, ""),
        (M, "dalej nic. ale w polówce")]),
    dict(name="VR102_sesja_dostawa", reveal=True, hold=3.2, y=470, banner=("Nowa dostawa:", "vintageroom.pl"), items=[
        (T, "boję się że obleję sesję"),
        (M, "to wbij na vintageroom.pl. dziś nowa dostawa"),
        (T, "i zdam?"),
        (D, ""),
        (M, "nie. ale oblejesz w ralph laurenie")]),
    dict(name="VR103_wigilia_dostawa", reveal=True, hold=3.4, y=470, banner=("Nowa dostawa:", "vintageroom.pl"), items=[
        (T, "nie mam co ubrać na wigilię"),
        (M, "vintageroom.pl. dziś wjechała nowa dostawa"),
        (T, "i ciocia przestanie pytać o dziewczynę?"),
        (D, ""),
        (M, "nie. ale zapyta skąd masz taki sweter")]),
    dict(name="VR107_stary_wyprowadzka", reveal=True, hold=3.0, y=470, banner=("Nowa dostawa:", "vintageroom.pl"), items=[
        (T, "stary powiedział że mam się wyprowadzić"),
        (M, "to kup kurtkę the north face"),
        (T, "serio?"),
        (D, ""),
        (M, "jest grudzień. przyda się")]),
    dict(name="VR108_premia", reveal=True, hold=3.2, y=470, banner=("Nowa dostawa:", "vintageroom.pl"), items=[
        (T, "szef nie dał premii na święta"),
        (M, "to kup kurtkę north face"),
        (T, "za co?"),
        (D, ""),
        (M, "właśnie. dlatego mamy używane")]),
    dict(name="VR109_rzucila", reveal=True, hold=3.4, y=470, banner=("Nowa dostawa:", "vintageroom.pl"), items=[
        (T, "dziewczyna rzuciła mnie w święta"),
        (M, "wbij na vintageroom.pl i weź kurtkę north face"),
        (T, "i wróci?"),
        (D, ""),
        (M, "nie. ale nie zmarzniesz pod jej blokiem")]),
    dict(name="VR110_skarpety", reveal=True, hold=3.4, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "babcia znowu da mi skarpety pod choinkę"),
        (M, "to sam sobie kup sweter na vintageroom.pl"),
        (T, "a co powiem babci?"),
        (D, ""),
        (M, "że skarpety pasują do swetra")]),
    dict(name="VR149_kolejka_galeria", reveal=True, hold=3.4, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "stoję godzinę w kolejce w galerii"),
        (M, "u nas nie ma kolejek"),
        (T, "bo nikt nie kupuje?"),
        (D, ""),
        (M, "bo każda rzecz jest jedna. właśnie ci ją ktoś wziął")]),
    dict(name="VR150_chodz_do_vintage_room", reveal=True, hold=3.2, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "co to za piosenka co wszyscy nucą"),
        (M, "chodź do vintage room"),
        (T, "tam było chodź do rossmann"),
        (D, ""),
        (M, "w rossmannie nie ma ralph laurena")]),
    dict(name="VR151_kevin", reveal=True, hold=3.2, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "rodzina poleciała na święta beze mnie"),
        (M, "to kup sweter"),
        (T, "po co"),
        (D, ""),
        (M, "kevin też był sam w swetrze. i wygrał")]),
    dict(name="VR152_babcia_100", reveal=True, hold=3.0, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "dostałem od babci 100 zł na święta"),
        (M, "mamy kurtki north face"),
        (T, "za 100 zł?"),
        (D, ""),
        (M, "nie. ale babci powiedz że tak")]),
    dict(name="VR153_12_potraw", reveal=True, hold=3.2, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "babcia mówi że jestem za chudy"),
        (M, "to kup sweter XL"),
        (T, "noszę M"),
        (D, ""),
        (M, "po 12 potrawach będzie w sam raz")]),
    dict(name="VR154_barszcz", reveal=True, hold=3.0, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "wylałem barszcz na białą koszulę przy wigilii"),
        (M, "mamy koszule ralph lauren"),
        (T, "tę da się uratować?"),
        (D, ""),
        (M, "nie. ale mamy bordowe")]),
    dict(name="VR159_elegancki_menel", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "mama mówi że wyglądam jak menel"),
        (M, "to kup koszulę ralph lauren"),
        (T, "i przestanie?"),
        (D, ""),
        (M, "nie. ale powie że elegancki menel"),
    ]),
    dict(name="VR160_od_serca", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "dziewczyna chce na święta coś od serca"),
        (M, "to kup jej sweter ralph lauren"),
        (T, "to jest od serca?"),
        (D, ""),
        (M, "od portfela. bliżej się nie da"),
    ]),
    dict(name="VR161_crush", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "crush nie odpisuje od tygodnia"),
        (M, "to kup polówkę"),
        (T, "odpisze?"),
        (D, ""),
        (M, "nie. ale będziesz ładnie cierpiał"),
    ]),
    dict(name="VR162_wujek_polityka", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "wujek po trzecim kieliszku zaczyna o polityce"),
        (M, "to kup kurtkę"),
        (T, "pomoże?"),
        (D, ""),
        (M, "tak. szybciej w niej wyjdziesz"),
    ]),
    dict(name="VR163_dezodorant", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "dostałem pod choinkę dezodorant. znowu"),
        (M, "to kup sobie sam prezent"),
        (T, "a co?"),
        (D, ""),
        (M, "coś, czym nie da się psiknąć"),
    ]),
    dict(name="VR164_silownia", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "od stycznia zaczynam siłownię"),
        (M, "to kup polar"),
        (T, "do ćwiczeń?"),
        (D, ""),
        (M, "na kanapę. 3 stycznia się przyda"),
    ]),
    dict(name="VR165_sylwester_balkon", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "nie mam planów na sylwestra"),
        (M, "to kup kurtkę north face"),
        (T, "na imprezę?"),
        (D, ""),
        (M, "na balkon. stamtąd widać fajerwerki"),
    ]),
    dict(name="VR166_minus_12", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "na dworze -12 a ja chodzę w bluzie"),
        (M, "to kup kurtkę"),
        (T, "nie jest mi zimno"),
        (D, ""),
        (M, "to czemu piszesz do sklepu z kurtkami"),
    ]),
    dict(name="VR167_chlopak_ciuchy", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "chłopak mówi że wydaję za dużo na ciuchy"),
        (M, "to kup mu polówkę"),
        (T, "i przestanie gadać?"),
        (D, ""),
        (M, "tak. zacznie pytać skąd masz"),
    ]),
    dict(name="VR168_powrot_do_pracy", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "2 stycznia wracam do pracy"),
        (M, "to kup koszulę ralph lauren"),
        (T, "żeby co"),
        (D, ""),
        (M, "żeby chociaż koszula chciała tam iść"),
    ]),
    dict(name="VR169_kolega_uzywane", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "kolega śmieje się że noszę używane"),
        (M, "to kup kurtkę north face"),
        (T, "i co mu powiem"),
        (D, ""),
        (M, "nic. sam zapyta ile dałeś"),
    ]),
    dict(name="VR170_babcia_kebab", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "babcia dała mi 200 zł na coś ciepłego"),
        (M, "to kup kurtkę"),
        (T, "myślałem o kebabie"),
        (D, ""),
        (M, "kebab grzeje 10 minut"),
    ]),
    dict(name="VR171_sweter_renifer", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "dostałem od cioci sweter z reniferem"),
        (M, "to kup normalny"),
        (T, "a co z tym od cioci?"),
        (D, ""),
        (M, "załóż za rok. na 10 minut"),
    ]),
    dict(name="VR172_300_zl", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "dostałem pod choinkę 300 zł"),
        (M, "to kup kurtkę north face"),
        (T, "chciałem odłożyć"),
        (D, ""),
        (M, "odłożysz kurtkę. do szafy. na 10 lat"),
    ]),
    dict(name="VR173_oszczedzam", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "postanowienie na nowy rok: oszczędzam"),
        (M, "to kup polar"),
        (T, "to ma być oszczędzanie?"),
        (D, ""),
        (M, "tak. na ogrzewaniu"),
    ]),
    dict(name="VR174_rozmowa_praca", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "jutro mam rozmowę o pracę"),
        (M, "to kup koszulę"),
        (T, "a jak mnie nie wezmą?"),
        (D, ""),
        (M, "to będziesz elegancko bezrobotny"),
    ]),
    dict(name="VR175_kurtka_2000", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "kolega kupił kurtkę za 2000"),
        (M, "to kup u nas"),
        (T, "ale jego jest nowa"),
        (D, ""),
        (M, "przez tydzień"),
    ]),
    dict(name="VR176_tata_10_lat", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "tata mówi że kiedyś jedna kurtka starczała na 10 lat"),
        (M, "to kup north face"),
        (T, "żeby co"),
        (D, ""),
        (M, "żeby tata miał rację"),
    ]),
    dict(name="VR177_za_chudy", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "babcia mówi że jestem za chudy"),
        (M, "to kup puchówkę"),
        (T, "i przestanie mnie karmić?"),
        (D, ""),
        (M, "nie. ale będziesz wyglądał na najedzonego"),
    ]),
    dict(name="VR178_narty_blok", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "kumple jadą na narty a ja nie mam kasy"),
        (M, "to kup kurtkę narciarską"),
        (T, "przecież nie jadę"),
        (D, ""),
        (M, "na zdjęciu spod bloku nikt nie pozna"),
    ]),
    dict(name="VR179_wf_styczen", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "mamy wf na dworze w styczniu"),
        (M, "to kup polar"),
        (T, "nauczyciel każe ćwiczyć w koszulce"),
        (D, ""),
        (M, "to kup polar nauczycielowi"),
    ]),
    dict(name="VR180_czapka_kaptur", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "mama każe mi nosić czapkę"),
        (M, "to kup kurtkę z kapturem"),
        (T, "i mama odpuści?"),
        (D, ""),
        (M, "nie. ale kaptur zdejmiesz za rogiem"),
    ]),
    dict(name="VR181_studniowka", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "za miesiąc mam studniówkę"),
        (M, "to kup koszulę ralph lauren"),
        (T, "a garnitur?"),
        (D, ""),
        (M, "garnitur pożyczysz. koszulę i tak zalejesz sam"),
    ]),
    dict(name="VR182_prezent_dla_siebie", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "nie mam jeszcze żadnego prezentu"),
        (M, "to kup sweter ralph lauren"),
        (T, "dla kogo?"),
        (D, ""),
        (M, "dla siebie. reszcie i tak nie dogodzisz"),
    ]),
    dict(name="VR183_impreza_bez_kurtki", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "wróciłem z imprezy bez kurtki"),
        (M, "to kup nową"),
        (T, "a jak znowu zgubię?"),
        (D, ""),
        (M, "to mamy stałego klienta"),
    ]),
    dict(name="VR184_dieta", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "po świętach idę na dietę"),
        (M, "to kup sweter oversize"),
        (T, "przecież schudnę"),
        (D, ""),
        (M, "tak mówiłeś w zeszłym roku"),
    ]),
    dict(name="VR185_sylwester_relacja", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "na sylwestra nikt mnie nie zaprosił"),
        (M, "to kup koszulę ralph lauren"),
        (T, "po co skoro siedzę w domu"),
        (D, ""),
        (M, "na relację. niech żałują"),
    ]),
    dict(name="VR186_rzucam_palenie", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "od 1 stycznia rzucam palenie"),
        (M, "to kup kurtkę"),
        (T, "co ma kurtka do palenia"),
        (D, ""),
        (M, "pod blokiem i tak będziesz stał. z przyzwyczajenia"),
    ]),
    dict(name="VR187_bluza_pozyczona", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "kolega pożyczył moją bluzę w październiku"),
        (M, "to kup nową"),
        (T, "a tamta?"),
        (D, ""),
        (M, "tamta ma już nową rodzinę"),
    ]),
    dict(name="VR188_spozniony_bluza", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "spóźniłem się do szkoły bo szukałem bluzy"),
        (M, "to kup drugą"),
        (T, "nauczycielka mi nie uwierzyła"),
        (D, ""),
        (M, "w drugą uwierzy"),
    ]),
    dict(name="VR189_mama_rozmiar", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "mam 20 lat a mama nadal kupuje mi ubrania"),
        (M, "to kup sam"),
        (T, "nie wiem jaki mam rozmiar"),
        (D, ""),
        (M, "zapytaj mamę"),
    ]),
    dict(name="VR190_nie_mam_stylu", reveal=True, hold=2.6, y=470, banner=("Wbijaj na:", "vintageroom.pl"), items=[
        (T, "dziewczyna mówi że nie mam stylu"),
        (M, "to kup sweter ralph lauren"),
        (T, "i będę miał styl?"),
        (D, ""),
        (M, "nie. ale będziesz miał sweter"),
    ]),
    dict(name="VR56_osiemnastka_krotka", reveal=True, hold=3.2, y=520, items=[
        (T, "nikt nie przyszedł na moją osiemnastkę"),
        (M, "to kup dwa swetry"),
        (T, "czemu dwa"),
        (D, ""),
        (M, "jeden powieś na krześle. będzie was więcej")]),
    dict(name="VR57_oszczednosci_krotka", reveal=True, hold=2.8, y=520, items=[
        (T, "mam 25 lat i zero oszczędności"),
        (M, "to kup polówkę ralph lauren"),
        (T, "za co??"),
        (D, ""),
        (M, "no właśnie")]),
    dict(name="VR58_babcia_krotka", reveal=True, hold=3.6, step=1.5, y=520, items=[
        (T, "hej, usuniecie moją opinię spod kurtki?"),
        (M, "jasne! coś nie tak z kurtką?"),
        (T, "kurtka super. ale rodzina myśli że zbierałem na operację babci")]),
]

def wrap(d, text):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= MAXW or not cur: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def background():
    stops = [(0.0, (20, 20, 48)), (0.45, (56, 22, 66)), (0.75, (74, 24, 48)), (1.0, (86, 40, 34))]
    col = Image.new("RGB", (1, H))
    for y in range(H):
        t = y / (H - 1)
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= t <= b:
                k = (t - a) / (b - a)
                col.putpixel((0, y), tuple(round(ca[i] + (cb[i] - ca[i]) * k) for i in range(3))); break
    return col.resize((W, H)).convert("RGBA")

def avatar(img, x, y, s=64):
    S = s * 4
    a = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(a)
    d.ellipse((0, 0, S - 1, S - 1), fill=(236, 236, 240, 255))
    m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse((0, 0, S - 1, S - 1), fill=255)
    b = Image.new("RGBA", (S, S), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    g = (150, 150, 158, 255)
    bd.ellipse((S * .33, S * .20, S * .67, S * .54), fill=g)
    bd.ellipse((S * .16, S * .62, S * .84, S * 1.4), fill=g)
    a.paste(b, (0, 0), Image.composite(b.split()[3], Image.new("L", (S, S), 0), m))
    img.alpha_composite(a.resize((s, s), Image.LANCZOS), (x, y))

def frame(spec, n=None):
    img = background()
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    y = spec.get("y", 400); items = spec["items"]; BX = X0 + 84
    mecol = spec.get("me", (106, 52, 228)) + (255,)
    if spec.get("title"):
        cx = (X0 + X1) // 2; hf = ImageFont.truetype(F % "SemiBold", 44)
        d.ellipse((cx - 46, y - 190, cx + 46, y - 98), fill=(150, 150, 160, 255))
        ini = spec["title"][0]; d.text((cx - d.textlength(ini, font=hf) / 2, y - 172), ini, font=hf, fill=(255, 255, 255, 255))
        d.text((cx - d.textlength(spec["title"], font=small) / 2, y - 86), spec["title"], font=small, fill=(235, 235, 240, 255))
    shown = 0
    for i, (who, text) in enumerate(items):
        if n is not None:
            nb = sum(1 for w, _ in items[:i + 1] if w in (T, M)) + (1 if who in (D, TM) else 0)
            if nb > n: break
        if who == TM:
            y += 10; tw = d.textlength(text, font=small)
            d.text(((X0 + X1) / 2 - tw / 2, y), text, font=small, fill=(190, 186, 200, 255)); y += 36 + 30; continue
        if who == D:
            y += 14; lab = "Nowe wiadomości"; tw = d.textlength(lab, font=small); cx = (X0 + X1) // 2
            d.text((cx - tw / 2, y), lab, font=small, fill=(200, 196, 210, 255))
            d.line((X0 + 10, y + 18, cx - tw / 2 - 24, y + 18), fill=(170, 165, 185, 255), width=2)
            d.line((cx + tw / 2 + 24, y + 18, X1 - 10, y + 18), fill=(170, 165, 185, 255), width=2)
            y += 36 + 40; continue
        lines = wrap(d, text); bw = round(max(d.textlength(l, font=font) for l in lines)) + 2 * PX
        bh = len(lines) * LH + 2 * PY
        x = BX if who == T else X1 - bw
        assert x + bw <= X1 and x >= X0, (spec["name"], text)
        d.rounded_rectangle((x, y, x + bw, y + bh), radius=R, fill=(255, 255, 255, 26) if who == T else mecol)
        for k, l in enumerate(lines):
            d.text((x + PX, y + PY + k * LH + 2), l, font=font, fill=(255, 255, 255, 255))
        nxt = items[i + 1][0] if i + 1 < len(items) else None
        if who == T and nxt != T: avatar(ov, X0, y + bh - 64)
        y += bh + (8 if nxt == who else 26)
    assert y <= Y1 - 80, (spec["name"], y)
    if spec.get("banner"):  # duzy podpis sklepu na dole (strefa bezpieczna)
        bf = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 54); a, b = spec["banner"]
        wa, wb = d.textlength(a + " ", font=bf), d.textlength(b, font=bf); bx = (W - wa - wb) / 2 if "W" in globals() else (1080 - wa - wb) / 2
        d.text((bx, Y1 - 70), a, font=bf, fill=(255, 255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0, 255))
        d.text((bx + wa, Y1 - 70), b, font=bf, fill=(255, 221, 51, 255), stroke_width=6, stroke_fill=(0, 0, 0, 255))
    else:
        t = "vintageroom.pl"
        d.text((X1 - d.textlength(t, font=small), Y1 - 40), t, font=small, fill=(255, 255, 255, 110))
    img.alpha_composite(ov); return img.convert("RGB")

def build(spec, prev):
    tmp = tempfile.mkdtemp(); out = os.path.join(ROOT, "rolki/vintageroom", spec["name"] + ".mp4")
    if spec.get("reveal"):
        steps = sum(1 for w, _ in spec["items"] if w in (T, M)); lst = []
        for k in range(1, steps + 1):
            fp = os.path.join(tmp, f"{k}.png"); im = frame(spec, k); im.save(fp)
            lst += [f"file '{fp}'", f"duration {spec['hold'] if k == steps else spec.get('step', 1.3)}"]
        lst.append(f"file '{fp}'"); lp = os.path.join(tmp, "l.txt"); open(lp, "w").write("\n".join(lst))
        src = ["-f", "concat", "-safe", "0", "-i", lp]; dur = spec.get("step", 1.3) * (steps - 1) + spec["hold"]
    else:
        fp = os.path.join(tmp, "f.png"); im = frame(spec); im.save(fp); src = ["-loop", "1", "-i", fp]; dur = spec["dur"]
    if prev: im.save(os.path.join(prev, spec["name"] + ".jpg"), quality=90)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                    "-t", f"{dur:.2f}", "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "17",
                    "-c:a", "aac", "-movflags", "+faststart", out], check=True)
    print(out, round(dur, 2))

if __name__ == "__main__":
    sel = sys.argv[1] if len(sys.argv) > 1 else ""
    prev = os.environ.get("VR_PREV")
    for s in SPECS:
        if sel in s["name"]: build(s, prev)
