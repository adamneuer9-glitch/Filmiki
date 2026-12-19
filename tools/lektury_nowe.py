"""LekturyWminute od 19.12.2026: dwie serie w starym formacie v2 (lektury_d.py).
- <nazwa>_min  : cała lektura w 1 minutę (od początku do końca),
- <nazwa>_kart : kartkówka – 5 pytań, które dają nauczyciele, z odpowiedziami.
Tekst lektora -> TEXTS (dołączane do teksty_lektury.T), sceny -> REELS (dołączane do lektury_dane.REELS)."""
from lektury_dane import F, mat

TEXTS, REELS = {}, {}

# ---------------------------------------------------------------- kartkówki
# (tytuł na ekranie, nazwa w dopełniaczu do lektora, [(pytanie, odpowiedź lektora, odpowiedź na ekranie)])
QUIZ = {
"lalka_kart": ("LALKA", "Lalki", [
    ("Gdzie i kiedy toczy się akcja?", "Warszawa, lata tysiąc osiemset siedemdziesiąt osiem i siedemdziesiąt dziewięć.", "Warszawa, lata 1878–1879"),
    ("Jak Wokulski zdobył majątek?", "Na dostawach dla wojska w czasie wojny rosyjsko-tureckiej w Bułgarii.", "dostawy dla wojska w czasie wojny rosyjsko-tureckiej"),
    ("Kto pisze Pamiętnik starego subiekta?", "Ignacy Rzecki, przyjaciel Wokulskiego.", "Ignacy Rzecki"),
    ("Dlaczego Wokulski zrywa z Izabelą?", "W pociągu słyszy, jak Izabela flirtuje po angielsku ze Starskim.", "w pociągu słyszy jej flirt po angielsku ze Starskim"),
    ("Jakie jest zakończenie?", "Otwarte. Nie wiadomo, czy Wokulski zginął w ruinach zamku w Zasławku.", "otwarte – nie wiadomo, czy zginął w Zasławku"),
]),
"zbrodnia_kart": ("ZBRODNIA I KARA", "Zbrodni i kary", [
    ("Gdzie toczy się akcja?", "W Petersburgu, w biednych dzielnicach.", "Petersburg, biedne dzielnice"),
    ("Kogo zabił Raskolnikow?", "Lichwiarkę Alonę Iwanownę i jej siostrę Lizawietę.", "lichwiarkę Alonę Iwanownę i jej siostrę Lizawietę"),
    ("Na czym polega teoria Raskolnikowa?", "Ludzie dzielą się na zwykłych i wybitnych, a wybitni, jak Napoleon, mogą łamać prawo.", "zwykli i wybitni – wybitni (jak Napoleon) mogą łamać prawo"),
    ("Kto przekonał go, żeby się przyznał?", "Sonia Marmieładowa.", "Sonia Marmieładowa"),
    ("Jaką karę dostał?", "Osiem lat katorgi na Syberii.", "8 lat katorgi na Syberii"),
]),
"wesele_kart": ("WESELE", "Wesela", [
    ("Na jakim wydarzeniu oparto Wesele?", "Na prawdziwym weselu poety Lucjana Rydla z chłopką w Bronowicach w roku tysiąc dziewięćsetnym.", "prawdziwe wesele Lucjana Rydla w Bronowicach (1900)"),
    ("Kto zaprosił Chochoła?", "Pan Młody, za namową Racheli.", "Pan Młody, za namową Racheli"),
    ("Kim jest Wernyhora?", "Legendarnym wieszczem, który przynosi Gospodarzowi złoty róg.", "legendarny wieszcz, przynosi złoty róg"),
    ("Kto zgubił złoty róg?", "Jasiek, kiedy schylił się po czapkę z pawimi piórami.", "Jasiek – schylił się po czapkę z pawimi piórami"),
    ("Co symbolizuje chocholi taniec?", "Marazm, czyli bezwład narodu, który nie potrafi podjąć walki.", "marazm – naród niezdolny do czynu"),
]),
"tadeusz_kart": ("PAN TADEUSZ", "Pana Tadeusza", [
    ("Gdzie i kiedy toczy się akcja?", "Na Litwie, w Soplicowie, w latach tysiąc osiemset jedenaście i dwanaście.", "Litwa, Soplicowo, 1811–1812"),
    ("Kim naprawdę był ksiądz Robak?", "Jackiem Soplicą, ojcem Tadeusza.", "Jacek Soplica, ojciec Tadeusza"),
    ("O co kłócą się Sędzia i Hrabia?", "O stary zamek Horeszków.", "o zamek Horeszków"),
    ("Kogo zabił Jacek Soplica?", "Stolnika Horeszkę, ojca dziewczyny, którą kochał.", "Stolnika Horeszkę"),
    ("Jak kończy się epopeja?", "Zaręczynami Tadeusza i Zosi, uwłaszczeniem chłopów i polonezem.", "zaręczyny, uwłaszczenie chłopów, polonez"),
]),
}
NUM = ["pierwsze", "drugie", "trzecie", "czwarte", "piąte"]

for name, (title, gen, qas) in QUIZ.items():
    txt = f"Kartkówka z {gen}. Pięć pytań, które dają nauczyciele. "
    for i, (q, a, _) in enumerate(qas):
        txt += f"Pytanie {NUM[i]}: {q} Odpowiedź: {a} "
    TEXTS[name] = txt + "Zapisz przed kartkówką."
    keys = [("", 1, dict(h=["KARTKÓWKA:", title, "5 PYTAŃ + ODPOWIEDZI"]))]
    for i, (q, a, ad) in enumerate(qas):
        keys.append(("Pytanie", i + 1, dict(q=(i + 1, q))))
        keys.append(("Odpowiedź", i + 1, dict(q=(i + 1, q), a=ad)))
    REELS[name] = (f"{title} · kartkówka", keys)

# ---------------------------------------------------------------- cała lektura w 1 minutę
TEXTS.update({
"lalka_min": "Cała Lalka w minutę. Warszawa, rok tysiąc osiemset siedemdziesiąt osiem. Stanisław Wokulski był kiedyś biednym subiektem. Ożenił się z bogatą wdową, a potem zbił majątek na wojnie w Bułgarii. W teatrze zakochuje się w arystokratce Izabeli Łęckiej. Żeby się do niej zbliżyć, kupuje kamienicę jej ojca i spłaca jego długi. Izabela traktuje go chłodno, bo dla niej to tylko kupiec. W końcu jadą razem pociągiem do Krakowa. Izabela flirtuje ze Starskim po angielsku, bo myśli, że Wokulski nie rozumie. A on rozumie. Załamany wyjeżdża z Warszawy. Jego przyjaciel, stary subiekt Rzecki, opisuje wszystko w pamiętniku. Na końcu ruiny zamku w Zasławku wylatują w powietrze, a Wokulski znika. Zginął czy uciekł? Prus tego nie rozstrzyga. Na maturę zapamiętaj: romantyk kontra pozytywista. Zapisz przed maturą.",
"zbrodnia_min": "Cała Zbrodnia i kara w minutę. Petersburg. Rodion Raskolnikow, biedny były student, wierzy, że wybitni ludzie mogą łamać prawo. Żeby to sprawdzić, zabija starą lichwiarkę, a przy okazji jej siostrę Lizawietę. Nikt go nie podejrzewa, ale on dostaje gorączki i nie może znieść wyrzutów sumienia. Poznaje Sonię Marmieładową, która poświęciła się dla głodującej rodziny. Sonia czyta mu Ewangelię o wskrzeszeniu Łazarza. Śledczy Porfiry nie ma dowodów, ale gra z nim w kotka i myszkę. W końcu, za radą Soni, Raskolnikow przyznaje się na posterunku. Dostaje osiem lat katorgi na Syberii. Sonia jedzie za nim i tam zaczyna się jego odrodzenie. Na maturę zapamiętaj: prawdziwą karą jest sumienie. Zapisz przed maturą.",
"wesele_min": "Całe Wesele w minutę. Bronowice pod Krakowem, rok tysiąc dziewięćsetny. Poeta z miasta, Pan Młody, żeni się z chłopką. Na wesele w chacie przychodzą krakowscy inteligenci i chłopi. Rozmawiają, ale się nie rozumieją. Panowie zachwycają się wsią, a o polityce z chłopami gadać nie chcą. W nocy Pan Młody, za namową Racheli, zaprasza na wesele Chochoła. Potem przychodzą zjawy i każda mówi gościom prawdę o nich samych. Ostatni zjawia się Wernyhora. Daje Gospodarzowi złoty róg: o świcie trzeba zwołać ludzi do powstania. Gospodarz wysyła z rogiem Jaśka. Jasiek schyla się po czapkę z pawimi piórami i gubi róg. O świcie chłopi czekają z kosami, ale nic się nie dzieje. Chochoł gra, a wszyscy tańczą jak we śnie. Na maturę zapamiętaj: naród nie jest gotowy do walki. Zapisz przed maturą.",
"tadeusz_min": "Cały Pan Tadeusz w minutę. Litwa, lata tysiąc osiemset jedenaście i dwanaście. Młody Tadeusz wraca do Soplicowa i zakochuje się w Zosi, choć najpierw flirtuje z Telimeną. Sędzia Soplica kłóci się z Hrabią o stary zamek. Klucznik Gerwazy przypomina Hrabiemu, że Jacek Soplica zabił kiedyś Stolnika Horeszkę. Hrabia z szlachtą napada na Soplicowo. Potem przychodzą Rosjanie i wszyscy razem z nimi walczą. W bitwie ksiądz Robak zasłania Hrabiego i zostaje śmiertelnie ranny. Przed śmiercią wyznaje, że to on jest Jackiem Soplicą, ojcem Tadeusza, i że całe życie pokutował. Gerwazy mu wybacza. Wiosną do Soplicowa wkracza polskie wojsko. Tadeusz zaręcza się z Zosią i uwłaszcza chłopów. Na koniec Jankiel gra koncert na cymbałach, a wszyscy tańczą poloneza. Na maturę zapamiętaj: tęsknota za ojczyzną i zgoda. Zapisz przed maturą.",
})

REELS.update({
"lalka_min": ("LALKA · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁA LALKA", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(460, "WOKULSKI", "w", "")])),
    ("Warszawa", 1, dict(n="Warszawa, rok 1878", o=[("city", 460, F)])),
    ("Stanisław", 1, dict(n="Wokulski: z biednego subiekta…", p=[(460, "WOKULSKI", "w", "sad")])),
    ("wojnie", 1, dict(n="…bogaty kupiec (majątek z wojny w Bułgarii)", p=[(300, "WOKULSKI", "w", "up")], o=[("coins", 680, 1050, 1.1)])),
    ("teatrze", 1, dict(n="w teatrze zakochuje się w Izabeli Łęckiej", p=[(280, "WOKULSKI", "w", "point"), (650, "IZABELA", "p", "")], o=[("heart", 465, 760, 0.7)])),
    ("kamienicę", 1, dict(n="kupuje kamienicę jej ojca i spłaca długi", o=[("house", 460, F), ("money", 760, 800, 0.8)])),
    ("chłodno", 1, dict(n="Izabela: „to tylko kupiec”", p=[(300, "IZABELA", "p", "shrug"), (650, "WOKULSKI", "w", "sad")], o=[("broken", 470, 760, 0.7)])),
    ("pociągiem", 1, dict(n="pociąg do Krakowa: flirt po angielsku ze Starskim", p=[(230, "IZABELA", "p", ""), (460, "STARSKI", "b", "point"), (720, "WOKULSKI", "w", "")])),
    ("rozumie", 2, dict(n="a Wokulski rozumie każde słowo", p=[(460, "WOKULSKI", "w", "shrug")], o=[("excl", 740, 860)])),
    ("Rzecki", 1, dict(n="stary subiekt Rzecki pisze pamiętnik", p=[(360, "RZECKI", "g", "think")], o=[("letter", 700, 1000)])),
    ("Zasławku", 1, dict(n="ruiny zamku w Zasławku wylatują w powietrze", o=[("castle", 460, F, 0.9), ("fire", 460, F, 0.7)])),
    ("Zginął", 1, dict(n="zginął czy uciekł? zakończenie otwarte", p=[(400, "WOKULSKI", "w", "")], o=[("question", 720, 860)])),
    ("maturę", 1, mat("romantyk", "kontra", "pozytywista")),
]),
"zbrodnia_min": ("ZBRODNIA I KARA · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁA ZBRODNIA I KARA", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(460, "RASKOLNIKOW", "w", "")])),
    ("Petersburg", 1, dict(n="Petersburg", o=[("city", 460, F)])),
    ("Rodion", 1, dict(n="Raskolnikow: „wybitni mogą łamać prawo”", p=[(400, "RASKOLNIKOW", "w", "think")], o=[("big", 740, 860, 0.8, "?")])),
    ("zabija", 1, dict(n="zabija lichwiarkę i jej siostrę Lizawietę", p=[(460, "RASKOLNIKOW", "w", "")], o=[("coins", 720, 1080, 0.8)])),
    ("Nikt", 1, dict(n="nikt go nie podejrzewa… ale sumienie nie daje spokoju", p=[(460, "RASKOLNIKOW", "w", "sad")], o=[("bed", 460, F, 0.9)])),
    ("Sonię", 1, dict(n="Sonia Marmieładowa poświęca się dla rodziny", p=[(300, "SONIA", "o", ""), (640, "RASKOLNIKOW", "w", "")], o=[("heart", 470, 760, 0.6)])),
    ("Łazarza", 1, dict(n="czyta mu Ewangelię o Łazarzu", p=[(460, "SONIA", "o", "hold")], o=[("cross", 760, F, 0.8)])),
    ("Porfiry", 1, dict(n="śledczy Porfiry: brak dowodów, gra w kotka i myszkę", p=[(300, "PORFIRY", "b", "point"), (650, "RASKOLNIKOW", "w", "shrug")])),
    ("przyznaje", 1, dict(n="przyznaje się na posterunku", p=[(460, "RASKOLNIKOW", "w", "kneel")], o=[("excl", 740, 860)])),
    ("Syberii", 1, dict(n="8 lat katorgi na Syberii", o=[("snow", 460, 900)], p=[(460, "RASKOLNIKOW", "w", "sad")])),
    ("odrodzenie", 1, dict(n="Sonia jedzie za nim – początek odrodzenia", p=[(300, "SONIA", "o", "hold"), (620, "RASKOLNIKOW", "w", "hold")], o=[("sun", 460, 700, 0.7)])),
    ("maturę", 1, mat("prawdziwa kara", "=", "sumienie")),
]),
"wesele_min": ("WESELE · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁE WESELE", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(300, "PAN MŁODY", "w", "dance"), (620, "PANNA M.", "p", "dance")])),
    ("Bronowice", 1, dict(n="Bronowice pod Krakowem, rok 1900", o=[("house", 460, F)])),
    ("Poeta", 1, dict(n="poeta z miasta żeni się z chłopką", p=[(300, "PAN MŁODY", "w", "hold"), (620, "PANNA M.", "p", "hold")], o=[("rings", 460, 760, 0.8)])),
    ("Rozmawiają", 1, dict(n="inteligenci i chłopi – nie rozumieją się", p=[(280, "DZIENNIKARZ", "b", "shrug"), (640, "CZEPIEC", "br", "point")], o=[("question", 460, 800)])),
    ("Panowie", 1, dict(n="panowie zachwycają się wsią, ale polityka z chłopami ich nudzi", p=[(300, "POETA", "g", "up"), (650, "KLIMINA", "br", "shrug")])),
    ("Chochoła", 1, dict(n="Pan Młody zaprasza Chochoła", o=[("tree", 460, F, 1.0)], p=[(220, "PAN MŁODY", "w", "point")])),
    ("zjawy", 1, dict(n="zjawy mówią gościom prawdę o nich samych", o=[("ghost", 330, 1000), ("ghost", 640, 980, 0.8)])),
    ("Wernyhora", 1, dict(n="Wernyhora daje Gospodarzowi złoty róg", p=[(300, "WERNYHORA", "gr", "point"), (640, "GOSPODARZ", "w", "")], o=[("big", 470, 1150, 0.5, "ZŁOTY RÓG")])),
    ("Jaśka", 1, dict(n="Gospodarz wysyła z rogiem Jaśka", p=[(460, "JASIEK", "o", "walk")])),
    ("czapkę", 1, dict(n="Jasiek schyla się po czapkę… i gubi róg", p=[(460, "JASIEK", "o", "kneel")], o=[("excl", 740, 860)])),
    ("chłopi", 2, dict(n="chłopi czekają z kosami – nic się nie dzieje", p=[(260, "", "br", ""), (460, "", "br", ""), (660, "", "br", "")], o=[("sun", 760, 700, 0.6)])),
    ("Chochoł", 2, dict(n="chocholi taniec – wszyscy jak we śnie", p=[(260, "", "w", "dance"), (460, "", "p", "dance"), (660, "", "br", "dance")])),
    ("maturę", 1, mat("naród", "niegotowy", "do walki")),
]),
"tadeusz_min": ("PAN TADEUSZ · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁY PAN TADEUSZ", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(460, "TADEUSZ", "w", "")])),
    ("Litwa", 1, dict(n="Litwa, Soplicowo, 1811–1812", o=[("house", 460, F), ("forest", 820, F, 0.5)])),
    ("Młody", 1, dict(n="Tadeusz zakochuje się w Zosi (a flirtuje z Telimeną)", p=[(240, "TELIMENA", "v", ""), (460, "TADEUSZ", "w", "point"), (690, "ZOSIA", "p", "")], o=[("heart", 580, 760, 0.6)])),
    ("Sędzia", 1, dict(n="Sędzia i Hrabia kłócą się o zamek", p=[(260, "SĘDZIA", "g", "point"), (660, "HRABIA", "b", "fight")], o=[("castle", 460, 1000, 0.5)])),
    ("Gerwazy", 1, dict(n="Gerwazy: Jacek Soplica zabił Stolnika Horeszkę", p=[(460, "GERWAZY", "gr", "point")], o=[("sword", 700, F - 60, 0.9)])),
    ("napada", 1, dict(n="Hrabia z szlachtą napada na Soplicowo", p=[(300, "HRABIA", "b", "fight"), (620, "", "gr", "fight")], o=[("house", 760, 1000, 0.5)])),
    ("Rosjanie", 1, dict(n="potem wszyscy razem walczą z Rosjanami", p=[(260, "", "g", "fight"), (460, "", "b", "fight"), (660, "", "gr", "fight")])),
    ("zasłania", 1, dict(n="ksiądz Robak zasłania Hrabiego i zostaje ranny", p=[(460, "ROBAK", "k", "kneel")], o=[("cross", 720, F, 0.8)])),
    ("wyznaje", 1, dict(n="Robak = Jacek Soplica, ojciec Tadeusza!", p=[(300, "ROBAK", "k", "lie", 0.8), (650, "TADEUSZ", "w", "shrug")], o=[("excl", 460, 760)])),
    ("Gerwazy", 2, dict(n="Gerwazy mu wybacza", p=[(460, "GERWAZY", "gr", "hold")], o=[("heart", 700, 800, 0.6)])),
    ("wojsko", 1, dict(n="wiosna: wkracza polskie wojsko", o=[("flag", 460, F, 1.0)])),
    ("zaręcza", 1, dict(n="zaręczyny z Zosią + uwłaszczenie chłopów", p=[(300, "TADEUSZ", "w", "hold"), (620, "ZOSIA", "p", "hold")], o=[("rings", 460, 760, 0.8)])),
    ("Jankiel", 1, dict(n="Jankiel gra na cymbałach, wszyscy tańczą poloneza", p=[(260, "", "w", "dance"), (460, "", "p", "dance"), (660, "", "g", "dance")])),
    ("maturę", 1, mat("tęsknota", "za ojczyzną", "zgoda")),
]),
})
