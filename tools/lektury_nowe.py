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

# ================================================================ 19.12 partia 2 (na 23–27.12)
from lektury_dane import spr  # noqa: E402

QUIZ2 = {
"antygona_kart": ("ANTYGONA", "Antygony", [
    ("Dlaczego Antygona złamała zakaz Kreona?", "Bo prawo bogów nakazywało pochować brata, Polinejkesa.", "prawo bogów kazało pochować brata"),
    ("Na czym polega tragizm Antygony?", "Każdy wybór kończy się źle: albo zdradzi bogów i brata, albo złamie prawo króla i zginie.", "każdy wybór prowadzi do klęski"),
    ("Kim jest Tejrezjasz?", "Ślepym wróżbitą, który ostrzega Kreona przed gniewem bogów.", "ślepy wróżbita, ostrzega Kreona"),
    ("Jaką karę Kreon wymierzył Antygonie?", "Zamurowanie żywcem w grocie.", "zamurowanie żywcem w grocie"),
    ("Kto ponosi największą klęskę?", "Kreon, bo traci syna i żonę.", "Kreon – traci syna i żonę"),
]),
"dziady_kart": ("DZIADY CZ. III", "Dziadów", [
    ("Kim był Konrad przed przemianą?", "Gustawem, nieszczęśliwym kochankiem z czwartej części Dziadów.", "Gustawem z IV części"),
    ("Czym jest Wielka Improwizacja?", "Monologiem Konrada, w którym buntuje się przeciw Bogu i żąda władzy nad duszami.", "monolog Konrada – bunt przeciw Bogu"),
    ("Kto ratuje Konrada przed potępieniem?", "Ksiądz Piotr, który odprawia egzorcyzm.", "ksiądz Piotr – egzorcyzm"),
    ("Co oznacza liczba czterdzieści i cztery?", "Przyszłego wybawcę narodu z widzenia księdza Piotra.", "przyszły wybawca narodu"),
    ("Czym jest mesjanizm?", "Wiarą, że Polska cierpi za inne narody jak Chrystus i je zbawi.", "Polska = Chrystus narodów"),
]),
"dzuma_kart": ("DŻUMA", "Dżumy", [
    ("Kto jest narratorem Dżumy?", "Doktor Bernard Rieux, który ujawnia się dopiero na końcu.", "doktor Rieux (ujawnia się na końcu)"),
    ("Gdzie toczy się akcja?", "W Oranie, w Algierii.", "Oran, Algieria"),
    ("Dlaczego Rambert zostaje w mieście?", "Uznał, że wstyd być szczęśliwym w pojedynkę.", "wstyd być szczęśliwym w pojedynkę"),
    ("Co mówi Paneloux w pierwszym kazaniu?", "Że dżuma to kara Boża za grzechy.", "dżuma = kara za grzechy"),
    ("Co symbolizuje dżuma?", "Każde zło, także wojnę i totalitaryzm, które może wrócić.", "zło, wojnę, totalitaryzm"),
]),
"kamienie_kart": ("KAMIENIE NA SZANIEC", "Kamieni na szaniec", [
    ("Kim byli Rudy, Alek i Zośka?", "Jan Bytnar, Aleksy Dawidowski i Tadeusz Zawadzki, harcerze z Szarych Szeregów.", "Bytnar, Dawidowski, Zawadzki – harcerze"),
    ("Na czym polegał mały sabotaż?", "Na malowaniu kotwic i napisów oraz zrywaniu niemieckich flag i tablic.", "kotwice, napisy, zrywanie flag"),
    ("Czym była akcja pod Arsenałem?", "Odbiciem Rudego z rąk gestapo w marcu tysiąc dziewięćset czterdziestego trzeciego roku.", "odbicie Rudego z rąk gestapo (1943)"),
    ("Gdzie zginął Zośka?", "W ataku na niemiecki posterunek w Sieczychach.", "w Sieczychach"),
    ("Skąd pochodzi tytuł?", "Z wiersza Juliusza Słowackiego Testament mój.", "z wiersza Słowackiego „Testament mój”"),
]),
"ksiaze_kart": ("MAŁY KSIĄŻĘ", "Małego Księcia", [
    ("Gdzie pilot spotyka Małego Księcia?", "Na Saharze, po awarii samolotu.", "na Saharze, po awarii samolotu"),
    ("O co dbał Mały Książę na swojej planecie?", "O różę i o to, żeby baobaby nie zarosły planety.", "o różę i wyrywanie baobabów"),
    ("Jaki sekret zdradza lis?", "Dobrze widzi się tylko sercem, najważniejsze jest niewidoczne dla oczu.", "dobrze widzi się tylko sercem"),
    ("Co znaczy oswoić?", "Stworzyć więzi, czyli stać się dla kogoś jedynym na świecie.", "stworzyć więzi"),
    ("Jak Mały Książę wraca na swoją planetę?", "Pozwala, żeby ukąsił go wąż.", "pozwala ukąsić się wężowi"),
]),
}
for name, (title, gen, qas) in QUIZ2.items():
    txt = f"Kartkówka z {gen}. Pięć pytań, które dają nauczyciele. "
    for i, (q, a, _) in enumerate(qas):
        txt += f"Pytanie {NUM[i]}: {q} Odpowiedź: {a} "
    TEXTS[name] = txt + "Zapisz przed kartkówką."
    keys = [("", 1, dict(h=["KARTKÓWKA:", title, "5 PYTAŃ + ODPOWIEDZI"]))]
    for i, (q, a, ad) in enumerate(qas):
        keys.append(("Pytanie", i + 1, dict(q=(i + 1, q))))
        keys.append(("Odpowiedź", i + 1, dict(q=(i + 1, q), a=ad)))
    REELS[name] = (f"{title} · kartkówka", keys)

TEXTS.update({
"antygona_min": "Cała Antygona w minutę. Teby. Bracia Antygony, Eteokles i Polinejkes, giną w walce o władzę, zabijając się nawzajem. Nowy król Kreon wyprawia pogrzeb Eteoklesowi, ale ciała Polinejkesa, zdrajcy, zakazuje chować. Kto je pochowa, zginie. Antygona prosi o pomoc siostrę Ismenę, ale ta się boi. Antygona sama posypuje ciało brata ziemią. Strażnik ją łapie. Przed Kreonem mówi, że prawo bogów jest ważniejsze niż rozkaz króla. Kreon skazuje ją na zamurowanie w grocie. Jego syn Hajmon, narzeczony Antygony, błaga o litość, ale ojciec nie słucha. Wróżbita Tejrezjasz ostrzega Kreona przed gniewem bogów. Kreon zmienia zdanie, ale jest za późno. Antygona odbiera sobie życie, Hajmon też, a z rozpaczy umiera żona Kreona, Eurydyka. Na maturę zapamiętaj: prawo boskie kontra prawo ludzkie. Zapisz przed maturą.",
"dziady_min": "Całe Dziady, część trzecia, w minutę. Wilno, rok tysiąc osiemset dwadzieścia trzy. Rosjanie więżą młodych Polaków, filomatów, w klasztorze bazylianów. Więzień Gustaw przemienia się w celi w Konrada. W Wigilię więźniowie opowiadają o carskich represjach. Konrad wygłasza Wielką Improwizację. Chce rządzić duszami, żeby uszczęśliwić naród, i wyzywa Boga. Mdleje, zanim nazwie Boga carem. Diabły opętują jego duszę, a ksiądz Piotr odprawia egzorcyzm. Potem ksiądz Piotr ma widzenie: Polska jest Chrystusem narodów, a ocali ją wybawca o imieniu czterdzieści i cztery. W salonie warszawskim elity nie interesują się losem więźniów. W Wilnie senator Nowosilcow prowadzi okrutne śledztwa i wydaje bal. Ślepa pani Rollison błaga go o litość dla syna. Na maturę zapamiętaj: martyrologia, prometeizm i mesjanizm. Zapisz przed maturą.",
"dzuma_min": "Cała Dżuma w minutę. Oran w Algierii, lata czterdzieste. Na ulicach umierają szczury, potem zaczynają chorować ludzie. Doktor Bernard Rieux rozpoznaje dżumę. Władze zamykają bramy i miasto zostaje odcięte od świata. Dziennikarz Rambert chce uciec do ukochanej w Paryżu, ale w końcu zostaje i pomaga. Tarrou zakłada ochotnicze oddziały sanitarne. Ojciec Paneloux w kazaniu mówi, że dżuma to kara za grzechy. Ale gdy patrzy na śmierć niewinnego dziecka, synka sędziego Othona, jego wiara się chwieje. Cottard cieszy się z zarazy, bo zarabia na przemycie. Po prawie roku dżuma ustępuje i bramy się otwierają. Ale umiera Tarrou, a Rieux dowiaduje się o śmierci żony. Okazuje się, że to on jest narratorem kroniki. Na maturę zapamiętaj: dżuma to symbol zła, które może wrócić. Zapisz przed maturą.",
"kamienie_min": "Całe Kamienie na szaniec w minutę. Warszawa pod okupacją niemiecką. Trzech przyjaciół z harcerstwa: Rudy, Alek i Zośka. Zaczynają od małego sabotażu: malują kotwice Polski Walczącej i zrywają niemieckie flagi. Alek zdejmuje niemiecką tablicę z pomnika Kopernika. Potem walczą w Szarych Szeregach. Rudy zostaje aresztowany i torturowany przez gestapo na alei Szucha. Zośka dowodzi akcją pod Arsenałem i odbija go z więziennego auta. Rudy umiera jednak od ran kilka dni później. Tego samego dnia umiera Alek, ranny w akcji. Zośka walczy dalej i ginie w ataku na niemiecki posterunek w Sieczychach. Tytuł pochodzi z wiersza Słowackiego. Na sprawdzian zapamiętaj: przyjaźń, braterstwo i poświęcenie. Zapisz przed sprawdzianem.",
"ksiaze_min": "Cały Mały Książę w minutę. Pilot rozbija samolot na Saharze. Rano budzi go chłopiec: narysuj mi baranka. To Mały Książę z planety B sześćset dwanaście. Na swojej planecie wyrywał baobaby i opiekował się dumną różą. Pokłócił się z nią i odleciał. Odwiedził planety dorosłych: króla, próżnego, pijaka, bankiera, latarnika i geografa. Każdy był zajęty czymś bezsensownym. Na Ziemi spotyka węża, a potem ogród pełen róż i płacze, bo myślał, że jego róża jest jedyna. Lis prosi, żeby go oswoić, i zdradza mu sekret: dobrze widzi się tylko sercem. Książę rozumie, że jego róża jest jedyna, bo ją oswoił. Po roku na Ziemi pozwala, żeby ukąsił go wąż, i wraca do swojej róży. Pilot patrzy w gwiazdy i słyszy jego śmiech. Na sprawdzian zapamiętaj: najważniejsze jest niewidoczne dla oczu. Zapisz przed sprawdzianem.",
})

REELS.update({
"antygona_min": ("ANTYGONA · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁA ANTYGONA", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(460, "ANTYGONA", "p", "")])),
    ("Teby", 1, dict(n="Teby, starożytna Grecja", o=[("city", 460, F)])),
    ("Bracia", 1, dict(n="bracia Eteokles i Polinejkes zabijają się nawzajem", p=[(300, "ETEOKLES", "b", "fight"), (620, "POLINEJKES", "r", "fight")], o=[("sword", 460, F - 100, 0.8)])),
    ("Kreon", 1, dict(n="król Kreon: Polinejkesa nie wolno pochować", p=[(460, "KREON", "y", "point")], o2=[("crown", 460, 742, 0.8)])),
    ("Ismenę", 1, dict(n="Ismena boi się pomóc", p=[(300, "ANTYGONA", "p", "point"), (640, "ISMENA", "v", "shrug")])),
    ("posypuje", 1, dict(n="Antygona sama grzebie brata", p=[(330, "ANTYGONA", "p", "kneel")], o=[("grave", 680, F, 1.0)])),
    ("Strażnik", 1, dict(n="strażnik ją łapie", p=[(300, "STRAŻNIK", "gr", "fight"), (640, "ANTYGONA", "p", "")])),
    ("bogów", 1, dict(n="prawo bogów ważniejsze niż rozkaz króla", p=[(460, "ANTYGONA", "p", "up")], o=[("big", 460, 720, 0.5, "BOGOWIE > KRÓL")])),
    ("zamurowanie", 1, dict(n="kara: zamurowanie w grocie", o=[("wall", 460, F)])),
    ("Hajmon", 1, dict(n="Hajmon, syn Kreona i narzeczony Antygony, błaga o litość", p=[(300, "HAJMON", "g", "kneel"), (640, "KREON", "y", "point")])),
    ("Tejrezjasz", 1, dict(n="wróżbita Tejrezjasz ostrzega przed gniewem bogów", p=[(400, "TEJREZJASZ", "gr", "point")], o=[("lightning", 740, 1060)])),
    ("późno", 1, dict(n="Kreon zmienia zdanie… za późno. Ginie Antygona, Hajmon i Eurydyka", p=[(460, "KREON", "y", "sad")], o=[("clock", 740, 860, 0.8)])),
    ("maturę", 1, mat("prawo boskie", "kontra", "prawo ludzkie")),
]),
"dziady_min": ("DZIADY CZ. III · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁE DZIADY CZ. III", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(460, "KONRAD", "w", "")])),
    ("Wilno", 1, dict(n="Wilno, rok 1823", o=[("city", 460, F)])),
    ("Rosjanie", 1, dict(n="Rosjanie więżą filomatów w klasztorze", o=[("bars", 460, F, 1.0)])),
    ("Gustaw", 1, dict(n="Gustaw przemienia się w Konrada", p=[(300, "GUSTAW", "gr", "sad"), (620, "KONRAD", "w", "up")])),
    ("Wigilię", 1, dict(n="Wigilia w celi: opowieści o represjach", p=[(260, "", "b", ""), (460, "KONRAD", "w", "think"), (660, "", "g", "")])),
    ("Improwizację", 1, dict(n="Wielka Improwizacja: Konrad wyzywa Boga", p=[(400, "KONRAD", "w", "up")], o=[("lightning", 740, 1060)])),
    ("Mdleje", 1, dict(n="mdleje, zanim nazwie Boga carem", p=[(460, "KONRAD", "w", "lie", 0.8)])),
    ("Diabły", 1, dict(n="diabły opętują jego duszę", o=[("fire", 460, F, 0.8)], p=[(460, "KONRAD", "w", "shrug")])),
    ("Piotr", 1, dict(n="ksiądz Piotr odprawia egzorcyzm", p=[(380, "KS. PIOTR", "k", "up")], o=[("cross", 720, F, 0.9)])),
    ("widzenie", 1, dict(n="widzenie: Polska = Chrystus narodów, wybawca „44”", o=[("cross", 460, F, 1.0), ("big", 740, 860, 0.8, "44")])),
    ("salonie", 1, dict(n="salon warszawski: elity obojętne na los więźniów", p=[(300, "", "v", "shrug"), (620, "", "p", "")], o=[("table", 460, F)])),
    ("Nowosilcow", 1, dict(n="senator Nowosilcow: okrutne śledztwa i bal", p=[(460, "NOWOSILCOW", "r", "point")])),
    ("Rollison", 1, dict(n="ślepa pani Rollison błaga o litość dla syna", p=[(320, "ROLLISON", "gr", "kneel"), (640, "NOWOSILCOW", "r", "")])),
    ("maturę", 1, mat("martyrologia", "prometeizm", "mesjanizm")),
]),
"dzuma_min": ("DŻUMA · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁA DŻUMA", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], o=[("rat", 460, F, 1.2)])),
    ("Oran", 1, dict(n="Oran, Algieria, lata 40.", o=[("city", 460, F), ("sun", 760, 700, 0.7)])),
    ("szczury", 1, dict(n="umierają szczury, potem ludzie", o=[("rat", 300, F), ("rat", 620, F)])),
    ("Doktor", 1, dict(n="doktor Rieux rozpoznaje dżumę", p=[(360, "RIEUX", "w", "point")], o=[("redcross", 700, 900, 1.0)])),
    ("bramy", 1, dict(n="bramy zamknięte – miasto odcięte od świata", o=[("gate", 460, F, 1.0)])),
    ("Rambert", 1, dict(n="Rambert chce uciec do ukochanej… ale zostaje", p=[(320, "RAMBERT", "b", "walk")], o=[("heart", 680, 800, 0.6)])),
    ("Tarrou", 1, dict(n="Tarrou: ochotnicze oddziały sanitarne", p=[(260, "TARROU", "o", "up"), (460, "", "gr", ""), (660, "", "gr", "")])),
    ("Paneloux", 1, dict(n="Paneloux: „dżuma to kara za grzechy”", p=[(400, "PANELOUX", "k", "up")], o=[("cross", 720, F, 0.9)])),
    ("niewinnego", 1, dict(n="śmierć dziecka – wiara Paneloux się chwieje", p=[(460, "PANELOUX", "k", "kneel")], o=[("question", 720, 860)])),
    ("Cottard", 1, dict(n="Cottard zarabia na przemycie i cieszy się z zarazy", p=[(400, "COTTARD", "br", "up")], o=[("coins", 700, 1060, 0.9)])),
    ("ustępuje", 1, dict(n="po roku dżuma ustępuje, bramy otwarte", o=[("gate", 460, F, 0.8), ("sun", 760, 700, 0.7)])),
    ("narratorem", 1, dict(n="narrator kroniki = doktor Rieux", p=[(400, "RIEUX", "w", "")], o=[("excl", 720, 860)])),
    ("maturę", 1, mat("dżuma", "= zło,", "które wraca")),
]),
"kamienie_min": ("KAMIENIE NA SZANIEC · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁE KAMIENIE", "NA SZANIEC W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(260, "RUDY", "o", ""), (460, "ALEK", "b", ""), (660, "ZOŚKA", "w", "")])),
    ("Warszawa", 1, dict(n="Warszawa pod okupacją niemiecką", o=[("city", 460, F)])),
    ("Trzech", 1, dict(n="trzech przyjaciół z harcerstwa", p=[(260, "RUDY", "o", "hold"), (460, "ALEK", "b", "hold"), (660, "ZOŚKA", "w", "hold")])),
    ("sabotażu", 1, dict(n="mały sabotaż: kotwice Polski Walczącej", o=[("wall", 460, F), ("anchor", 460, 1000, 1.0)])),
    ("Kopernika", 1, dict(n="Alek zdejmuje tablicę z pomnika Kopernika", o=[("monument", 600, F)], p=[(300, "ALEK", "b", "up")])),
    ("Szarych", 1, dict(n="walka w Szarych Szeregach", o=[("flag", 460, F, 1.0)])),
    ("aresztowany", 1, dict(n="Rudy aresztowany i torturowany przez gestapo", p=[(460, "RUDY", "o", "sad")], o=[("bars", 460, F, 1.0)])),
    ("Arsenałem", 1, dict(n="akcja pod Arsenałem: odbicie Rudego", o=[("truck", 620, F, 0.9)], p=[(260, "ZOŚKA", "w", "fight")])),
    ("umiera", 1, dict(n="Rudy i Alek umierają od ran", o=[("grave", 330, F, 0.9), ("grave", 620, F, 0.9)])),
    ("Sieczychach", 1, dict(n="Zośka ginie w Sieczychach", o=[("grave", 460, F, 1.1)])),
    ("Tytuł", 1, dict(n="tytuł: z wiersza Słowackiego", o=[("big", 460, 900, 0.55, "JAK KAMIENIE…")])),
    ("sprawdzian", 1, spr("przyjaźń", "braterstwo", "poświęcenie")),
]),
"ksiaze_min": ("MAŁY KSIĄŻĘ · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁY MAŁY KSIĄŻĘ", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(460, "KSIĄŻĘ", "y", "", 0.8)])),
    ("Pilot", 1, dict(n="pilot rozbija samolot na Saharze", o=[("dunes", 460, F), ("plane", 460, 950, 0.8)])),
    ("baranka", 1, dict(n="„narysuj mi baranka”", p=[(320, "KSIĄŻĘ", "y", "point", 0.8)], o=[("sheep", 660, F, 0.9)])),
    ("planety", 1, dict(n="Mały Książę z planety B-612", o=[("planet", 460, 950, 1.0)])),
    ("baobaby", 1, dict(n="wyrywał baobaby, dbał o dumną różę", o=[("baobab", 300, F, 0.8), ("rose", 640, F, 1.0)])),
    ("odleciał", 1, dict(n="kłótnia z różą – odlatuje", o=[("rose", 360, F, 0.9), ("broken", 660, 800, 0.7)])),
    ("króla", 1, dict(n="planety dorosłych: król, próżny, pijak, bankier, latarnik, geograf", o=[("planet", 300, 950, 0.6), ("crown", 300, 840, 0.6), ("planet", 640, 950, 0.6)])),
    ("bezsensownym", 1, dict(n="każdy zajęty czymś bez sensu", p=[(400, "KSIĄŻĘ", "y", "shrug", 0.8)], o=[("question", 720, 860)])),
    ("węża", 1, dict(n="na Ziemi spotyka węża", o=[("dunes", 460, F), ("snake", 460, F, 1.0)])),
    ("ogród", 1, dict(n="ogród pełen róż – płacze", o=[("roses", 460, F)], p=[(220, "KSIĄŻĘ", "y", "sad", 0.8)])),
    ("Lis", 1, dict(n="lis: „dobrze widzi się tylko sercem”", o=[("fox", 600, F, 1.0), ("heart", 460, 800, 0.6)], p=[(280, "KSIĄŻĘ", "y", "", 0.8)])),
    ("oswoił", 1, dict(n="jego róża jest jedyna, bo ją oswoił", o=[("rose", 460, F, 1.2), ("heart", 460, 780, 0.7)])),
    ("ukąsił", 1, dict(n="wąż… i powrót do róży", o=[("snake", 400, F, 1.0), ("stars", 460, 800)])),
    ("gwiazdy", 1, dict(n="pilot słyszy w gwiazdach jego śmiech", o=[("stars", 460, 850)], p=[(460, "PILOT", "w", "up")])),
    ("sprawdzian", 1, spr("najważniejsze", "jest niewidoczne", "dla oczu")),
]),
})

# ================================================================ 19.12 partia 3 (na 28.12–1.01)
QUIZ3 = {
"romeo_kart": ("ROMEO I JULIA", "Romea i Julii", [
    ("Gdzie toczy się akcja?", "W Weronie, we Włoszech.", "w Weronie"),
    ("Dlaczego miłość Romea i Julii jest zakazana?", "Bo ich rody, Montekowie i Kapuleci, są skłócone.", "rody Monteków i Kapuletów są skłócone"),
    ("Kto udziela im ślubu?", "Ojciec Laurenty, zakonnik.", "Ojciec Laurenty"),
    ("Za co Romeo zostaje wygnany?", "Za zabicie Tybalta, kuzyna Julii.", "za zabicie Tybalta"),
    ("Co pogodziło rody?", "Śmierć Romea i Julii.", "śmierć Romea i Julii"),
]),
"przedwiosnie_kart": ("PRZEDWIOŚNIE", "Przedwiośnia", [
    ("Kim jest główny bohater?", "Cezarym Baryką, synem Seweryna.", "Cezary Baryka"),
    ("Czym są szklane domy?", "Wymysłem ojca Cezarego o nowoczesnej, szczęśliwej Polsce.", "mit ojca o idealnej Polsce"),
    ("Gdzie Cezary przeżywa rewolucję?", "W Baku.", "w Baku"),
    ("Co Cezary widzi w Nawłoci?", "Beztroskie życie ziemiaństwa i biedę chłopów.", "beztroskie ziemiaństwo i biedę chłopów"),
    ("Jak kończy się powieść?", "Cezary idzie na czele robotniczego marszu na Belweder.", "marsz na Belweder"),
]),
"chlopi_kart": ("CHŁOPI", "Chłopów", [
    ("Gdzie toczy się akcja?", "We wsi Lipce.", "we wsi Lipce"),
    ("Jak podzielona jest powieść?", "Na cztery tomy: jesień, zima, wiosna i lato.", "4 tomy = 4 pory roku"),
    ("Kogo poślubia Maciej Boryna?", "Jagnę, młodą i piękną dziewczynę.", "Jagnę"),
    ("O co walczą Lipczanie z dworem?", "O las.", "o las"),
    ("Jak kończy się historia Jagny?", "Wieś wywozi ją na wozie z gnojem.", "wywieziona na wozie z gnojem"),
]),
"ferdydurke_kart": ("FERDYDURKE", "Ferdydurke", [
    ("Kto zamienia Józia w ucznia?", "Profesor Pimko.", "profesor Pimko"),
    ("Co to jest pupa?", "Upupienie, czyli traktowanie dorosłego jak dziecko.", "traktowanie jak dziecko"),
    ("Co to jest gęba?", "Narzucona przez innych forma, której nie da się zdjąć.", "forma narzucona przez innych"),
    ("U kogo Józio mieszka na stancji?", "U Młodziaków, nowoczesnej rodziny.", "u Młodziaków"),
    ("Z kim ucieka Józio na końcu?", "Z kuzynką Zosią.", "z kuzynką Zosią"),
]),
"quovadis_kart": ("QUO VADIS", "Quo vadis", [
    ("W jakim mieście toczy się akcja?", "W Rzymie, za panowania Nerona.", "Rzym, czasy Nerona"),
    ("Kim jest Ligia?", "Chrześcijanką, córką króla Ligów.", "chrześcijanka, córka króla Ligów"),
    ("Kto obronił Ligię na arenie?", "Ursus, który pokonał tura.", "Ursus – pokonał tura"),
    ("Kogo Neron oskarżył o podpalenie Rzymu?", "Chrześcijan.", "chrześcijan"),
    ("Co znaczy Quo vadis?", "Dokąd idziesz, Panie.", "„Dokąd idziesz, Panie?”"),
]),
}
for name, (title, gen, qas) in QUIZ3.items():
    txt = f"Kartkówka z {gen}. Pięć pytań, które dają nauczyciele. "
    for i, (q, a, _) in enumerate(qas):
        txt += f"Pytanie {NUM[i]}: {q} Odpowiedź: {a} "
    TEXTS[name] = txt + "Zapisz przed kartkówką."
    keys = [("", 1, dict(h=["KARTKÓWKA:", title, "5 PYTAŃ + ODPOWIEDZI"]))]
    for i, (q, a, ad) in enumerate(qas):
        keys.append(("Pytanie", i + 1, dict(q=(i + 1, q))))
        keys.append(("Odpowiedź", i + 1, dict(q=(i + 1, q), a=ad)))
    REELS[name] = (f"{title} · kartkówka", keys)

TEXTS.update({
"romeo_min": "Całe Romeo i Julia w minutę. Werona. Dwa rody, Montekowie i Kapuleci, od lat się nienawidzą. Romeo Monteki zakrada się na bal u Kapuletów i zakochuje się w Julii. Nocą pod balkonem wyznają sobie miłość. Następnego dnia Ojciec Laurenty potajemnie udziela im ślubu. Ale w bójce Tybalt, kuzyn Julii, zabija Merkucja, przyjaciela Romea. Romeo w gniewie zabija Tybalta i zostaje wygnany. Rodzice chcą wydać Julię za hrabiego Parysa. Laurenty daje jej napój, po którym wygląda jak martwa. Romeo nie dostaje listu z wyjaśnieniem. Widzi Julię w grobowcu, myśli, że nie żyje, i wypija truciznę. Julia budzi się, widzi go martwego i przebija się sztyletem. Nad ich ciałami rody się godzą. Na sprawdzian zapamiętaj: miłość silniejsza niż nienawiść. Zapisz przed sprawdzianem.",
"przedwiosnie_min": "Całe Przedwiośnie w minutę. Baku, rewolucja rosyjska. Młody Cezary Baryka widzi chaos i przemoc, a jego matka umiera. Ojciec, Seweryn, wraca z wojny i opowiada mu o szklanych domach, nowoczesnej Polsce. Ojciec umiera w drodze. Cezary dociera do Polski i nie widzi żadnych szklanych domów, tylko biedę. Walczy w wojnie z bolszewikami. Przyjaciel Hipolit zabiera go do dworu w Nawłoci. Tam ziemiaństwo żyje beztrosko, a chłopi w nędzy. Cezary romansuje z Laurą, a zakochuje się w nim Karusia. Wraca do Warszawy. Słucha komunisty Lulka i Gajowca, który chce reform powoli. Na końcu Cezary idzie na czele robotniczego marszu na Belweder. Na maturę zapamiętaj: rewolucja czy reformy. Zapisz przed maturą.",
"chlopi_min": "Cali Chłopi w minutę. Wieś Lipce, jeden rok, cztery pory roku. Jesień. Bogaty gospodarz Maciej Boryna, wdowiec, żeni się z młodą i piękną Jagną. Jego syn Antek, żonaty z Hanką, jest wściekły, bo chodzi o ziemię, a do tego sam kocha Jagnę. Zima. Ojciec przyłapuje Antka z Jagną i wyrzuca go z domu. Dwór wycina chłopski las. Wiosna. Lipczanie biją się z dworem o las. Boryna zostaje ciężko ranny, a Antek trafia do więzienia, bo zabił gajowego. Hanka sama prowadzi gospodarstwo. Boryna umiera na polu, siejąc ziemię. Lato. Jagna romansuje z wójtem. Wieś wywozi ją na wozie z gnojem. Antek wraca i wybacza mu Hanka. Na maturę zapamiętaj: ziemia i rytm natury. Zapisz przed maturą.",
"ferdydurke_min": "Całe Ferdydurke w minutę. Józio ma trzydzieści lat. Pewnego dnia przychodzi do niego profesor Pimko i zamienia go w ucznia. Józio trafia do szkoły, gdzie wszystkich traktuje się jak dzieci. To upupienie. Uczniowie spierają się o to, czy być niewinnym chłopiętą, czy parobkiem. Miętus i Syfon staczają pojedynek na miny. Potem Pimko umieszcza Józia na stancji u Młodziaków, nowoczesnej rodziny. Józio zakochuje się w ich córce, pensjonarce Zucie. Ośmiesza ich, wywołując nocną awanturę. Następnie razem z Miętusem jedzie na wieś do dworu wujostwa. Miętus chce bratać się z parobkiem, a cały dwór wpada w chaos. Józio ucieka z kuzynką Zosią, ale wie, że przed gębą nie da się uciec. Na maturę zapamiętaj: forma, gęba i pupa. Zapisz przed maturą.",
"quovadis_min": "Całe Quo vadis w minutę. Rzym za panowania Nerona. Patrycjusz Marek Winicjusz zakochuje się w Ligii, chrześcijance, córce króla Ligów. Chce ją porwać, ale jej siłacz, Ursus, ją broni. Winicjusz szuka jej z pomocą Chilona i trafia na spotkanie chrześcijan, gdzie naucza Piotr Apostoł. Zostaje ranny, a chrześcijanie go leczą. Ich dobroć go zmienia. Neron podpala Rzym, żeby zobaczyć pożar jak w Troi. Winnych szuka wśród chrześcijan. Na arenie giną tysiące. Ligię przywiązują do grzbietu tura, ale Ursus łamie mu kark. Lud domaga się łaski i Ligia zostaje uratowana. Piotr ucieka z Rzymu, ale w drodze spotyka Chrystusa i pyta: Quo vadis, Domine? Wraca i ginie na krzyżu. Neron popełnia samobójstwo. Na maturę zapamiętaj: chrześcijaństwo zwycięża przemoc. Zapisz przed maturą.",
})

REELS.update({
"romeo_min": ("ROMEO I JULIA · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁE ROMEO I JULIA", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(330, "ROMEO", "b", ""), (590, "JULIA", "p", "")])),
    ("Werona", 1, dict(n="Werona, Włochy", o=[("city", 460, F)])),
    ("Montekowie", 1, dict(n="Montekowie i Kapuleci nienawidzą się od lat", p=[(300, "MONTEKI", "b", "fight"), (620, "KAPULET", "r", "fight")])),
    ("bal", 1, dict(n="na balu Romeo zakochuje się w Julii", p=[(330, "ROMEO", "b", "dance"), (590, "JULIA", "p", "dance")], o=[("heart", 460, 800, 0.6)])),
    ("balkonem", 1, dict(n="scena balkonowa", o=[("balcony", 620, F, 1.0)], p=[(300, "ROMEO", "b", "up")])),
    ("Laurenty", 1, dict(n="Ojciec Laurenty potajemnie udziela ślubu", p=[(460, "LAURENTY", "k", "up")], o=[("rings", 460, 820, 0.8)])),
    ("Tybalt", 1, dict(n="Tybalt zabija Merkucja", p=[(300, "TYBALT", "r", "fight"), (620, "MERKUCJO", "o", "lie", 0.8)], o=[("sword", 460, F - 100, 0.8)])),
    ("wygnany", 1, dict(n="Romeo zabija Tybalta – wygnanie", p=[(460, "ROMEO", "b", "sad")], o=[("gate", 720, F, 0.7)])),
    ("Parysa", 1, dict(n="rodzice chcą wydać Julię za Parysa", p=[(300, "JULIA", "p", "sad"), (620, "PARYS", "y", "")])),
    ("napój", 1, dict(n="napój: Julia wygląda jak martwa", p=[(460, "JULIA", "p", "lie", 0.8)], o=[("bottle", 720, 1000, 0.8)])),
    ("listu", 1, dict(n="Romeo nie dostaje listu", o=[("letter", 460, 900, 1.0), ("excl", 720, 820)])),
    ("truciznę", 1, dict(n="Romeo wypija truciznę, Julia przebija się sztyletem", o=[("bottle", 330, 1000, 0.8), ("dagger", 620, 1000, 0.8)])),
    ("godzą", 1, dict(n="nad ich ciałami rody się godzą", p=[(300, "MONTEKI", "b", "sad"), (620, "KAPULET", "r", "sad")], o=[("heart", 460, 800, 0.6)])),
    ("sprawdzian", 1, spr("miłość", "silniejsza", "niż nienawiść")),
]),
"przedwiosnie_min": ("PRZEDWIOŚNIE · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁE PRZEDWIOŚNIE", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(460, "CEZARY", "b", "")])),
    ("Baku", 1, dict(n="Baku, rewolucja rosyjska", o=[("city", 460, F), ("fire", 700, F, 0.7)])),
    ("chaos", 1, dict(n="Cezary widzi przemoc, umiera matka", p=[(360, "CEZARY", "b", "sad")], o=[("grave", 680, F, 0.9)])),
    ("szklanych", 1, dict(n="ojciec opowiada o szklanych domach", p=[(300, "SEWERYN", "gr", "point"), (600, "CEZARY", "b", "")], o=[("house", 460, 700, 0.5)])),
    ("biedę", 1, dict(n="w Polsce nie ma szklanych domów – tylko bieda", p=[(460, "CEZARY", "b", "shrug")], o=[("question", 720, 860)])),
    ("bolszewikami", 1, dict(n="wojna z bolszewikami", o=[("rifles", 460, F)])),
    ("Nawłoci", 1, dict(n="dwór w Nawłoci: beztroskie ziemiaństwo", o=[("house", 460, F, 1.0)], p=[(260, "HIPOLIT", "o", "")])),
    ("Laurą", 1, dict(n="romans z Laurą, zakochana Karusia", p=[(230, "LAURA", "v", ""), (460, "CEZARY", "b", ""), (690, "KARUSIA", "p", "sad")])),
    ("Lulka", 1, dict(n="komunista Lulek kontra Gajowiec (reformy)", p=[(300, "LULEK", "r", "point"), (620, "GAJOWIEC", "gr", "think")])),
    ("Belweder", 1, dict(n="marsz robotników na Belweder", p=[(260, "", "gr", "walk"), (460, "CEZARY", "b", "walk"), (660, "", "gr", "walk")], o=[("flag", 460, 800, 0.7)])),
    ("maturę", 1, mat("rewolucja", "czy", "reformy")),
]),
"chlopi_min": ("CHŁOPI · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CALI CHŁOPI", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], o=[("field", 460, F)])),
    ("Lipce", 1, dict(n="wieś Lipce, jeden rok", o=[("seasons", 460, 900)])),
    ("Boryna", 1, dict(n="jesień: Boryna żeni się z Jagną", p=[(300, "BORYNA", "br", ""), (620, "JAGNA", "p", "")], o=[("rings", 460, 820, 0.8)])),
    ("Antek", 1, dict(n="Antek wściekły – chodzi o ziemię i o Jagnę", p=[(460, "ANTEK", "b", "fight")], o=[("field", 460, F, 0.8)])),
    ("przyłapuje", 1, dict(n="zima: ojciec wyrzuca Antka z domu", p=[(300, "BORYNA", "br", "point"), (620, "ANTEK", "b", "walk")], o=[("snow", 460, 700)])),
    ("las", 1, dict(n="dwór wycina chłopski las", o=[("forest", 460, F)])),
    ("biją", 1, dict(n="wiosna: bitwa o las", p=[(260, "", "br", "fight"), (460, "BORYNA", "br", "fight"), (660, "", "gr", "fight")])),
    ("więzienia", 1, dict(n="Boryna ranny, Antek w więzieniu", o=[("bars", 460, F, 1.0)])),
    ("Hanka", 2, dict(n="Hanka sama prowadzi gospodarstwo", p=[(460, "HANKA", "o", "hold")], o=[("house", 720, F, 0.7)])),
    ("siejąc", 1, dict(n="Boryna umiera na polu, siejąc ziemię", o=[("field", 460, F), ("seed", 460, 900, 0.8)])),
    ("wójtem", 1, dict(n="lato: Jagna i wójt", p=[(300, "JAGNA", "p", ""), (620, "WÓJT", "y", "")])),
    ("gnojem", 1, dict(n="wieś wywozi Jagnę na wozie z gnojem", o=[("cart", 460, F, 1.0)])),
    ("wybacza", 1, dict(n="Antek wraca, Hanka mu wybacza", p=[(330, "ANTEK", "b", ""), (590, "HANKA", "o", "")], o=[("heart", 460, 800, 0.6)])),
    ("maturę", 1, mat("ziemia", "i rytm", "natury")),
]),
"ferdydurke_min": ("FERDYDURKE · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁE FERDYDURKE", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(460, "JÓZIO", "w", "")])),
    ("trzydzieści", 1, dict(n="Józio ma 30 lat", p=[(460, "JÓZIO", "w", "")], o=[("big", 720, 860, 0.7, "30")])),
    ("Pimko", 1, dict(n="profesor Pimko zamienia go w ucznia", p=[(300, "PIMKO", "gr", "point"), (620, "JÓZIO", "w", "shrug")])),
    ("szkoły", 1, dict(n="szkoła: wszyscy traktowani jak dzieci", o=[("school", 460, F)])),
    ("upupienie", 1, dict(n="UPUPIENIE", o=[("pupa", 460, 900, 1.0)])),
    ("Miętus", 1, dict(n="pojedynek na miny: Miętus kontra Syfon", p=[(300, "MIĘTUS", "o", "fight"), (620, "SYFON", "g", "fight")], o=[("mask", 460, 780, 0.7)])),
    ("Młodziaków", 1, dict(n="stancja u Młodziaków, nowoczesnej rodziny", o=[("house", 460, F, 1.0)])),
    ("Zucie", 1, dict(n="Józio zakochuje się w pensjonarce Zucie", p=[(330, "JÓZIO", "w", ""), (590, "ZUTA", "p", "")], o=[("heart", 460, 800, 0.6)])),
    ("awanturę", 1, dict(n="nocna awantura ośmiesza Młodziaków", o=[("excl", 460, 860), ("bed", 460, F, 0.9)])),
    ("wieś", 1, dict(n="wyjazd na wieś do wujostwa", o=[("field", 460, F), ("house", 680, F, 0.6)])),
    ("parobkiem", 2, dict(n="Miętus brata się z parobkiem – chaos", p=[(300, "MIĘTUS", "o", "hold"), (620, "PAROBEK", "br", "")])),
    ("Zosią", 1, dict(n="ucieczka z Zosią… ale od gęby nie uciekniesz", p=[(330, "JÓZIO", "w", "walk"), (590, "ZOSIA", "p", "walk")], o=[("mask", 460, 780, 0.7)])),
    ("maturę", 1, mat("forma,", "gęba", "i pupa")),
]),
"quovadis_min": ("QUO VADIS · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁE QUO VADIS", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], o=[("cross", 460, F, 1.0)])),
    ("Rzym", 1, dict(n="Rzym za panowania Nerona", o=[("city", 460, F)], p=[(460, "NERON", "y", "", 0.8)], o2=[("crown", 460, 742, 0.6)])),
    ("Winicjusz", 1, dict(n="Winicjusz zakochuje się w Ligii", p=[(330, "WINICJUSZ", "r", ""), (590, "LIGIA", "p", "")], o=[("heart", 460, 800, 0.6)])),
    ("Ursus", 1, dict(n="siłacz Ursus broni Ligii", p=[(330, "URSUS", "br", "fight"), (590, "LIGIA", "p", "")])),
    ("Piotr", 1, dict(n="spotkanie chrześcijan, naucza Piotr Apostoł", p=[(460, "PIOTR", "w", "up")], o=[("cross", 720, F, 0.8)])),
    ("leczą", 1, dict(n="ranny Winicjusz – chrześcijanie go leczą", p=[(460, "WINICJUSZ", "r", "lie", 0.8)], o=[("heart", 460, 800, 0.6)])),
    ("podpala", 1, dict(n="Neron podpala Rzym", o=[("city", 460, F), ("fire", 460, F, 1.0)])),
    ("Winnych", 1, dict(n="winni? Chrześcijanie", p=[(460, "NERON", "y", "point")], o=[("cross", 720, F, 0.7)])),
    ("arenie", 1, dict(n="na arenie giną tysiące", o=[("arena", 460, F)])),
    ("tura", 1, dict(n="Ursus łamie kark turowi i ratuje Ligię", o=[("bull", 620, F, 0.9)], p=[(280, "URSUS", "br", "fight")])),
    ("Domine", 1, dict(n="„Quo vadis, Domine?” – Dokąd idziesz, Panie?", p=[(460, "PIOTR", "w", "kneel")], o=[("sun", 740, 700, 0.7)])),
    ("krzyżu", 1, dict(n="Piotr wraca i ginie na krzyżu", o=[("cross", 460, F, 1.1)])),
    ("maturę", 1, mat("chrześcijaństwo", "zwycięża", "przemoc")),
]),
})

# ================================================================ 20.12 partia 4 (na 2–6.01)
QUIZ4 = {
"balladyna_kart": ("BALLADYNA", "Balladyny", [
    ("Dlaczego Balladyna zabiła Alinę?", "Bo Alina zebrała więcej malin i to ona miała poślubić Kirkora.", "Alina zebrała więcej malin"),
    ("Jaki znak zostaje Balladynie po zbrodni?", "Krwawa plama na czole, której nie da się zmyć.", "krwawa plama na czole"),
    ("Kim jest Goplana?", "Nimfą, królową jeziora Gopło, zakochaną w Grabcu.", "nimfa jeziora Gopło"),
    ("Kim naprawdę jest Pustelnik?", "Wygnanym królem Popielem Trzecim.", "wygnany król Popiel III"),
    ("Jak ginie Balladyna?", "Skazuje samą siebie na śmierć i zabija ją piorun.", "sama się skazuje, ginie od pioruna"),
]),
"zemsta_kart": ("ZEMSTA", "Zemsty", [
    ("O co kłócą się Cześnik i Rejent?", "O mur graniczny w zamku, który dzielą.", "o mur graniczny w zamku"),
    ("Kim jest Papkin?", "Tchórzliwym samochwałą, sługą Cześnika.", "tchórzliwy samochwała"),
    ("Kogo kocha Wacław?", "Klarę, bratanicę Cześnika.", "Klarę, bratanicę Cześnika"),
    ("Na czym polega zemsta Cześnika?", "Zmusza Wacława, syna Rejenta, do ślubu z Klarą.", "zmusza Wacława do ślubu z Klarą"),
    ("Jak kończy się komedia?", "Zgodą, a Bóg wtedy rękę poda.", "„Zgoda, a Bóg wtedy rękę poda”"),
]),
"kordian_kart": ("KORDIAN", "Kordiana", [
    ("Ile lat ma Kordian w pierwszym akcie?", "Piętnaście.", "15 lat"),
    ("Gdzie Kordian wygłasza swój monolog?", "Na szczycie Mont Blanc.", "na szczycie Mont Blanc"),
    ("Co Kordian chce zrobić w Warszawie?", "Zabić cara podczas koronacji.", "zabić cara"),
    ("Co powstrzymuje go przed drzwiami cara?", "Strach i Imaginacja.", "Strach i Imaginacja"),
    ("Przez co Kordian przeskakuje na koniu?", "Przez piramidę z bagnetów.", "przez piramidę z bagnetów"),
]),
"tango_kart": ("TANGO", "Tanga", [
    ("Kto jest autorem Tanga?", "Sławomir Mrożek.", "Sławomir Mrożek"),
    ("Przeciw czemu buntuje się Artur?", "Przeciw braku zasad i swobodzie rodziców.", "przeciw braku zasad"),
    ("Jak Artur chce przywrócić porządek?", "Przez tradycyjny ślub z Alą.", "tradycyjny ślub z Alą"),
    ("Kto zabija Artura?", "Edek, prostak.", "Edek"),
    ("Jaki taniec kończy dramat?", "Tango La Cumparsita, które Edek tańczy z Eugeniuszem.", "tango La Cumparsita"),
]),
"jadro_kart": ("JĄDRO CIEMNOŚCI", "Jądra ciemności", [
    ("Kto opowiada historię?", "Marlow, marynarz, na statku na Tamizie.", "Marlow"),
    ("Dokąd płynie Marlow?", "Do Konga, w głąb Afryki.", "do Konga"),
    ("Czym handlował Kurtz?", "Kością słoniową.", "kością słoniową"),
    ("Jakie są ostatnie słowa Kurtza?", "Zgroza! Zgroza!", "„Zgroza! Zgroza!”"),
    ("Co Marlow mówi narzeczonej Kurtza?", "Kłamie, że Kurtz na koniec wypowiedział jej imię.", "kłamie, że ostatnie było jej imię"),
]),
}
for name, (title, gen, qas) in QUIZ4.items():
    txt = f"Kartkówka z {gen}. Pięć pytań, które dają nauczyciele. "
    for i, (q, a, _) in enumerate(qas):
        txt += f"Pytanie {NUM[i]}: {q} Odpowiedź: {a} "
    TEXTS[name] = txt + "Zapisz przed kartkówką."
    keys = [("", 1, dict(h=["KARTKÓWKA:", title, "5 PYTAŃ + ODPOWIEDZI"]))]
    for i, (q, a, ad) in enumerate(qas):
        keys.append(("Pytanie", i + 1, dict(q=(i + 1, q))))
        keys.append(("Odpowiedź", i + 1, dict(q=(i + 1, q), a=ad)))
    REELS[name] = (f"{title} · kartkówka", keys)

TEXTS.update({
"balladyna_min": "Cała Balladyna w minutę. Nad jeziorem Gopło w chacie mieszka wdowa z córkami, Balladyną i Aliną. Przyjeżdża hrabia Kirkor i szuka żony. Obie mu się podobają, więc matka wymyśla próbę: która zbierze więcej malin, ta zostanie żoną. Alina zbiera szybciej, a Balladyna zabija ją nożem. Na czole zostaje jej krwawa plama. Balladyna poślubia Kirkora i zamieszkuje w zamku. Ma romans z Kostrynem. Wyrzuca własną matkę z zamku w czasie burzy. Zabija Grabca, który nosi koronę, i Pustelnika, który zna jej tajemnicę. Kirkor ginie w bitwie, a Balladyna zostaje królową i otruwa Kostryna. Jako królowa sądzi zbrodnie. Za każdą z nich skazuje na śmierć, czyli samą siebie. Wtedy trafia ją piorun. Na maturę zapamiętaj: zbrodnia nie ujdzie bez kary. Zapisz przed maturą.",
"zemsta_min": "Cała Zemsta w minutę. Stary zamek podzielony na pół. W jednej części mieszka Cześnik Raptusiewicz, w drugiej Rejent Milczek. Wrogowie. Kłócą się o mur graniczny, który Rejent chce naprawić. Cześnik wysyła na negocjacje Papkina, tchórzliwego samochwałę, ale Rejent go wyrzuca. Tymczasem syn Rejenta, Wacław, kocha Klarę, bratanicę Cześnika. Cześnik chce się żenić z bogatą Podstoliną, a ona woli Wacława. Rejent z chciwości swata ją synowi. Murarze Rejenta biorą się do pracy, a ludzie Cześnika do nich strzelają. Wtedy Cześnik wymyśla zemstę: porywa Wacława i zmusza go do ślubu z Klarą. Wszystko kończy się zgodnie z planem zakochanych. Wrogowie się godzą: Zgoda, a Bóg wtedy rękę poda. Na sprawdzian zapamiętaj: wady szlachty w krzywym zwierciadle. Zapisz przed sprawdzianem.",
"kordian_min": "Cały Kordian w minutę. Rok tysiąc siedemset dziewięćdziesiąt dziewięć. Kordian ma piętnaście lat, jest smutny i nieszczęśliwie zakochany w Laurze. Nie widzi sensu życia. Potem wyrusza w podróż po Europie. W Londynie widzi, że wszystko można kupić. We Włoszech Wioletta kocha tylko jego złoto. Papież nie chce pomóc Polsce. Na szczycie Mont Blanc Kordian postanawia walczyć o wolność ojczyzny. Wraca do Warszawy na koronację cara. Spiskowcy w podziemiach katedry nie chcą zabijać, więc Kordian idzie sam. Pod drzwiami sypialni cara zatrzymują go Strach i Imaginacja. Mdleje. Trafia do szpitala dla obłąkanych, a potem przed sąd. Wielki Książę każe mu przeskoczyć na koniu przez piramidę z bagnetów. Kordian skacze i przeżywa, ale i tak zostaje skazany. Na maturę zapamiętaj: romantyczny bohater i spisek. Zapisz przed maturą.",
"tango_min": "Całe Tango w minutę. W domu Stomila i Eleonory nie ma żadnych zasad. Rodzice to artyści, którzy kiedyś walczyli o wolność. Babcia Eugenia gra w karty, wujek Eugeniusz chodzi w starym fraku, a w domu rządzi prostak Edek. Syn Artur ma dość tego bałaganu. Chce przywrócić porządek. Najpierw planuje tradycyjny ślub z kuzynką Alą. Rodzina przebiera się w stare stroje. Ale Artur rozumie, że sama forma jest pusta. Postanawia, że rządzić musi siła i władza. Wtedy Ala wyznaje, że zdradziła go z Edkiem. Artur wpada w szał, a Edek zabija go ciosem w kark. Władzę przejmuje Edek. Na koniec tańczy z wujkiem Eugeniuszem tango La Cumparsita. Na maturę zapamiętaj: kryzys wartości i władza siły. Zapisz przed maturą.",
"jadro_min": "Całe Jądro ciemności w minutę. Statek na Tamizie. Marynarz Marlow opowiada swoją historię. Kiedyś dostał pracę w belgijskiej kompanii handlowej w Kongu. W Afryce widzi, jak biali wyzyskują czarnych robotników. Słyszy o Kurtzu, najlepszym agencie, który zdobywa najwięcej kości słoniowej. Marlow płynie parowcem w górę rzeki, przez dżunglę. Wreszcie dociera do stacji Kurtza. Wokół domu stoją pale z ludzkimi głowami. Kurtz rządzi tubylcami jak bóg. Jest ciężko chory. Marlow zabiera go na statek, ale Kurtz umiera. Jego ostatnie słowa to: Zgroza! Zgroza! Po powrocie do Europy Marlow odwiedza narzeczoną Kurtza. Kłamie, że Kurtz na koniec wypowiedział jej imię. Na maturę zapamiętaj: zło ukryte w każdym człowieku. Zapisz przed maturą.",
})

REELS.update({
"balladyna_min": ("BALLADYNA · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁA BALLADYNA", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(460, "BALLADYNA", "r", "")])),
    ("Gopło", 1, dict(n="nad Gopłem: wdowa, Balladyna i Alina", p=[(260, "BALLADYNA", "r", ""), (460, "WDOWA", "gr", ""), (660, "ALINA", "p", "")])),
    ("Kirkor", 1, dict(n="hrabia Kirkor szuka żony", p=[(460, "KIRKOR", "b", "walk")], o=[("heart", 720, 820, 0.6)])),
    ("malin", 1, dict(n="próba: kto zbierze więcej malin", o=[("basket", 330, F, 0.9), ("basket", 620, F, 0.9)])),
    ("zabija", 1, dict(n="Balladyna zabija Alinę", p=[(300, "BALLADYNA", "r", "fight")], o=[("dagger", 600, 1000, 0.9)])),
    ("plama", 1, dict(n="krwawa plama na czole", p=[(460, "BALLADYNA", "r", "sad")], o=[("blood", 720, 860, 0.7)])),
    ("poślubia", 1, dict(n="ślub z Kirkorem, zamek", o=[("castle", 460, F)])),
    ("Kostrynem", 1, dict(n="romans z Kostrynem", p=[(330, "BALLADYNA", "r", ""), (590, "KOSTRYN", "k", "")])),
    ("matkę", 1, dict(n="wyrzuca matkę w czasie burzy", p=[(460, "WDOWA", "gr", "walk")], o=[("lightning", 740, 1060)])),
    ("Grabca", 1, dict(n="zabija Grabca i Pustelnika", o=[("grave", 330, F, 0.9), ("grave", 620, F, 0.9)])),
    ("królową", 1, dict(n="zostaje królową, otruwa Kostryna", p=[(400, "BALLADYNA", "r", "up")], o2=[("crown", 400, 742, 0.8)], o=[("bottle", 720, 1000, 0.8)])),
    ("sądzi", 1, dict(n="sądzi zbrodnie – skazuje samą siebie", p=[(460, "BALLADYNA", "r", "point")], o=[("excl", 720, 860)])),
    ("piorun", 1, dict(n="trafia ją piorun", o=[("lightning", 460, 900, 1.2)])),
    ("maturę", 1, mat("zbrodnia", "nie ujdzie", "bez kary")),
]),
"zemsta_min": ("ZEMSTA · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁA ZEMSTA", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], o=[("wall", 460, F)])),
    ("zamek", 1, dict(n="zamek podzielony na pół", o=[("castle", 460, F)])),
    ("Cześnik", 1, dict(n="Cześnik kontra Rejent", p=[(300, "CZEŚNIK", "r", "fight"), (620, "REJENT", "k", "")])),
    ("mur", 1, dict(n="spór o mur graniczny", o=[("wall", 460, F)])),
    ("Papkina", 1, dict(n="Papkin, tchórzliwy samochwała", p=[(460, "PAPKIN", "y", "up")], o=[("sword", 720, F - 100, 0.7)])),
    ("Wacław", 1, dict(n="Wacław kocha Klarę", p=[(330, "WACŁAW", "b", ""), (590, "KLARA", "p", "")], o=[("heart", 460, 800, 0.6)])),
    ("Podstoliną", 1, dict(n="Cześnik chce Podstolinę, ona woli Wacława", p=[(300, "CZEŚNIK", "r", ""), (620, "PODSTOLINA", "v", "")], o=[("coins", 460, 1060, 0.8)])),
    ("Murarze", 1, dict(n="murarze przy pracy, ludzie Cześnika strzelają", o=[("wall", 460, F), ("excl", 460, 800)])),
    ("zemstę", 1, dict(n="zemsta: przymusowy ślub Wacława z Klarą", p=[(330, "WACŁAW", "b", ""), (590, "KLARA", "p", "")], o=[("rings", 460, 820, 0.8)])),
    ("godzą", 1, dict(n="„Zgoda, a Bóg wtedy rękę poda”", p=[(300, "CZEŚNIK", "r", "hold"), (620, "REJENT", "k", "hold")])),
    ("sprawdzian", 1, spr("wady szlachty", "w krzywym", "zwierciadle")),
]),
"kordian_min": ("KORDIAN · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁY KORDIAN", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(460, "KORDIAN", "w", "")])),
    ("piętnaście", 1, dict(n="1799: Kordian ma 15 lat, kocha Laurę", p=[(330, "KORDIAN", "w", "sad"), (590, "LAURA", "p", "")], o=[("broken", 460, 800, 0.6)])),
    ("podróż", 1, dict(n="podróż po Europie", o=[("boat", 460, F, 1.0)])),
    ("Londynie", 1, dict(n="Londyn: wszystko można kupić", o=[("city", 460, F), ("coins", 720, 1060, 0.7)])),
    ("Wioletta", 1, dict(n="Wioletta kocha tylko złoto", p=[(330, "WIOLETTA", "v", "")], o=[("money", 640, 1000, 0.8)])),
    ("Papież", 1, dict(n="papież nie pomaga Polsce", o=[("pope", 460, F)])),
    ("Mont", 1, dict(n="Mont Blanc: walka o wolność ojczyzny", o=[("mountain", 460, F)], p=[(460, "KORDIAN", "w", "up", 0.7)])),
    ("koronację", 1, dict(n="Warszawa, koronacja cara", o=[("crown", 460, 900, 1.2)])),
    ("Spiskowcy", 1, dict(n="spiskowcy nie chcą zabijać", p=[(260, "", "gr", "shrug"), (460, "KORDIAN", "w", "point"), (660, "", "gr", "shrug")])),
    ("Strach", 1, dict(n="Strach i Imaginacja – Kordian mdleje", o=[("door", 620, F)], p=[(330, "KORDIAN", "w", "lie", 0.8)])),
    ("szpitala", 1, dict(n="szpital dla obłąkanych, potem sąd", p=[(460, "KORDIAN", "w", "sad")], o=[("bed", 460, F, 0.9)])),
    ("bagnetów", 1, dict(n="skok przez piramidę z bagnetów", o=[("bayonets", 460, F)])),
    ("skazany", 1, dict(n="przeżywa, ale zostaje skazany", p=[(460, "KORDIAN", "w", "")], o=[("question", 720, 860)])),
    ("maturę", 1, mat("romantyczny", "bohater", "i spisek")),
]),
"tango_min": ("TANGO · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁE TANGO", "W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], p=[(330, "", "br", "dance"), (590, "", "k", "dance")])),
    ("zasad", 1, dict(n="dom bez zasad", o=[("house", 460, F)], p=[(240, "", "gr", "shrug")])),
    ("artyści", 1, dict(n="rodzice: Stomil i Eleonora", p=[(330, "STOMIL", "o", "dance"), (590, "ELEONORA", "v", "dance")])),
    ("Babcia", 1, dict(n="babcia gra w karty, wujek we fraku, rządzi Edek", o=[("cards", 300, 1000, 0.8)], p=[(620, "EDEK", "br", "up")])),
    ("Artur", 1, dict(n="Artur ma dość bałaganu", p=[(460, "ARTUR", "b", "point")], o=[("excl", 720, 860)])),
    ("ślub", 1, dict(n="plan: tradycyjny ślub z Alą", p=[(330, "ARTUR", "b", ""), (590, "ALA", "p", "")], o=[("rings", 460, 820, 0.8)])),
    ("pusta", 1, dict(n="forma jest pusta", o=[("mask", 460, 900, 1.0)])),
    ("władza", 1, dict(n="rządzić musi siła i władza", p=[(460, "ARTUR", "b", "up")], o2=[("crown", 460, 742, 0.7)])),
    ("zdradziła", 1, dict(n="Ala zdradziła go z Edkiem", p=[(300, "ALA", "p", ""), (620, "EDEK", "br", "")], o=[("broken", 460, 800, 0.6)])),
    ("zabija", 1, dict(n="Edek zabija Artura", p=[(300, "EDEK", "br", "fight"), (620, "ARTUR", "b", "lie", 0.8)])),
    ("przejmuje", 1, dict(n="władzę przejmuje Edek", p=[(460, "EDEK", "br", "up")], o2=[("crown", 460, 742, 0.7)])),
    ("tango", 2, dict(n="tango La Cumparsita", p=[(340, "EDEK", "br", "dance"), (580, "EUGENIUSZ", "k", "dance")])),
    ("maturę", 1, mat("kryzys wartości", "i władza", "siły")),
]),
"jadro_min": ("JĄDRO CIEMNOŚCI · cała lektura w 1 minutę", [
    ("", 1, dict(h=["CAŁE JĄDRO", "CIEMNOŚCI W 1 MINUTĘ", "OD POCZĄTKU DO KOŃCA"], o=[("jungle", 460, F)])),
    ("Tamizie", 1, dict(n="statek na Tamizie: Marlow opowiada", o=[("boat", 460, F, 1.0)])),
    ("kompanii", 1, dict(n="praca w belgijskiej kompanii w Kongu", o=[("coins", 460, 1000, 1.0)])),
    ("wyzyskują", 1, dict(n="biali wyzyskują czarnych robotników", o=[("chain", 460, 950, 1.0)])),
    ("Kurtzu", 1, dict(n="Kurtz – najlepszy agent", p=[(400, "KURTZ", "gr", "up")], o=[("tusk", 720, F, 0.9)])),
    ("parowcem", 1, dict(n="parowcem w górę rzeki", o=[("river", 460, F), ("boat", 460, 1050, 0.8)])),
    ("pale", 1, dict(n="pale z ludzkimi głowami", o=[("stakes", 460, F)])),
    ("bóg", 1, dict(n="Kurtz rządzi tubylcami jak bóg", p=[(460, "KURTZ", "gr", "up")], o2=[("crown", 460, 742, 0.6)])),
    ("chory", 1, dict(n="Kurtz jest ciężko chory", p=[(460, "KURTZ", "gr", "lie", 0.8)])),
    ("Zgroza", 1, dict(n="„Zgroza! Zgroza!”", o=[("big", 460, 900, 0.6, "ZGROZA!")])),
    ("narzeczoną", 1, dict(n="Europa: narzeczona Kurtza", p=[(330, "MARLOW", "w", ""), (590, "NARZECZONA", "k", "sad")])),
    ("Kłamie", 1, dict(n="kłamstwo: „ostatnie było twoje imię”", p=[(330, "MARLOW", "w", "sad"), (590, "NARZECZONA", "k", "")], o=[("bubble", 460, 820, 0.7)])),
    ("maturę", 1, mat("zło ukryte", "w każdym", "człowieku")),
]),
})

# ================================================================ 21.12: nowy początek i koniec (analiza wyników)
# Dane: tytułowa plansza „CAŁA X W 1 MINUTĘ” / „KARTKÓWKA:” -> IG skip 66–76% w 3 s, hook-tajemnica 38–50%.
# Zmiana: _min zaczyna się od haka-tajemnicy z lektury, _kart od razu od pytania 1; na końcu „Obserwuj”.
import re as _re
HOOK = {  # nazwa: (zdanie lektora, linie na ekranie)
"tadeusz": ("Ksiądz Robak nie jest tym, za kogo się podaje.", ["KSIĄDZ ROBAK", "NIE JEST TYM,", "ZA KOGO SIĘ PODAJE"]),
"antygona": ("Antygona wiedziała, że zginie. I zrobiła to.", ["ANTYGONA WIEDZIAŁA,", "ŻE ZGINIE.", "I ZROBIŁA TO"]),
"dziady": ("Więzień w celi wyzwał samego Boga.", ["WIĘZIEŃ W CELI", "WYZWAŁ", "SAMEGO BOGA"]),
"dzuma": ("Miasto zamknięto. Nikt nie mógł wyjechać.", ["MIASTO ZAMKNIĘTO.", "NIKT NIE MÓGŁ", "WYJECHAĆ"]),
"kamienie": ("Za kotwicę namalowaną na murze groziła śmierć.", ["ZA KOTWICĘ", "NA MURZE", "GROZIŁA ŚMIERĆ"]),
"ksiaze": ("Chłopiec z innej planety pozwolił, żeby ukąsił go wąż.", ["CHŁOPIEC Z INNEJ PLANETY", "POZWOLIŁ, ŻEBY", "UKĄSIŁ GO WĄŻ"]),
}
NEXT = {"tadeusz": "Antygona", "antygona": "Dziady", "dziady": "Dżuma", "dzuma": "Kamienie na szaniec",
        "kamienie": "Mały Książę", "ksiaze": "Romeo i Julia"}
for _n, (_zd, _linie) in HOOK.items():
    _t = TEXTS[_n + "_min"]
    _t = _re.sub(r"^Ca\w+ .*? w minutę\. ", _zd + " ", _t, count=1)
    _t = _re.sub(r"(Zapisz przed \w+\.)$", r"Obserwuj, wieczorem kartkówka z tej lektury. \1", _t)
    TEXTS[_n + "_min"] = _t
    _hdr, _keys = REELS[_n + "_min"]
    _k0 = dict(_keys[0][2]); _k0["h"] = _linie
    import unicodedata as _u
    _nm = lambda s: "".join(c for c in _u.normalize("NFKD", s.lower().replace("ł", "l")) if c.isalnum())
    _hw = [_nm(w) for w in _zd.split()]
    _keys = [(w, k + sum(1 for x in _hw if w and x.startswith(_nm(w))), sc) for w, k, sc in _keys]
    REELS[_n + "_min"] = (_hdr, [("", 1, _k0)] + _keys[1:])
    _t = TEXTS[_n + "_kart"]
    _t = _re.sub(r"^Kartkówka z (.+?)\. Pięć pytań, które dają nauczyciele\. Pytanie pierwsze:", r"Pytanie pierwsze z kartkówki z \1:", _t)
    _t = _t.replace("Zapisz przed kartkówką.", f"Ile miałeś dobrze? Napisz w komentarzu. Obserwuj, jutro {NEXT[_n]}. Zapisz przed kartkówką.")
    TEXTS[_n + "_kart"] = _t
    _hdr, _keys = REELS[_n + "_kart"]
    REELS[_n + "_kart"] = (_hdr, [("", 1, _keys[1][2])] + _keys[1:])

from lektury_hity import TEXTS as _HT, REELS as _HR  # noqa: E402  (23.12: seria „hity”)
TEXTS.update(_HT)
REELS.update(_HR)

from lektury_2027 import TEXTS as _T27, REELS as _R27  # noqa: E402  (29.12: poprawki błędów + 16 nowych lektur)
TEXTS.update(_T27)
REELS.update(_R27)
