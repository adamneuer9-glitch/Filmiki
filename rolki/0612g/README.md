# Głosówki 6.12 (nagranie z 5.12 wieczorem) – gotowe do montażu

Konto: @vint3dziaarzz (TikTok + Instagram Reels + YouTube Shorts). Głos właściciela, pocięty i oczyszczony.

- `*.mp3` – głos jednej rolki: mono 48 kHz, odszumiony, wyrównany do -16 LUFS, długie pauzy skrócone.
- `*_words.json` – napisy słowo po słowie: `[słowo, start_s, koniec_s]` względem mp3 (tekst poprawiony ręcznie, czasy z Whispera ±0,1 s).
- `cta_*.mp3` – krótkie końcówki do doklejenia na końcu rolki bez CTA.
- Zrzuty ekranu właściciela (portfel 4995,88 zł, weryfikacja tożsamości, zakupy, kopia danych): `rolki/ekrany_wlasne/0512_portfel_zakupy/` (opis w README tam) oraz `rolki/ekrany_wlasne/0612_android_zakupy_sprzedaze/` (Android: zakupy, sprzedaże, czat z ofertą, zwrot; cudze dane zamazane).
- Screeny poradników (podglądy sekcji do „w tym poradniku…”): `rolki/ekrany_wlasne/poradniki/` – tylko dla @vint3dziaarzz.
- Szablon montażu: `remotion/src/Reel.tsx` (przykład propsów: `remotion/public/reels/g3b.json`).

Zasady: hook i dowód na ekranie od klatki 0, napisy proste, tylko prawdziwe nagrania właściciela, cudze loginy i zdjęcia zamazane, bez wymyślonych kwot.

| plik | temat | długość | CTA | dowód na ekran |
|---|---|---|---|---|
| `v01_trzy_zdania.mp3` | 3 zdania, przez które odwołanie ląduje w koszu | 22.6 s | brak w głosie (dokleić cta_* albo napis) | ekran odrzuconego odwołania / blokady |
| `v02_szesc_miesiecy.mp3` | Na odwołanie masz 6 miesięcy | 23.3 s | brak w głosie (pasuje cta_wiecej_w_poradniku) | ekran blokady konta |
| `v03_odrzucone_trzy_drogi.mp3` | Odrzucone odwołanie? Masz 3 drogi | 24.3 s | w głosie: poradnik | ekran odrzuconego odwołania |
| `v04_napiszcie_za_co.mp3` | Dostaliście bana? Napiszcie za co | 18.2 s | w głosie: komentarz + poradnik | ekran blokady konta |
| `v05_kasa_trzy_dowody.mp3` | Ban i kasa w portfelu: 3 dowody | 18.8 s | brak w głosie | portfel z zablokowaną kwotą (2776 zł) |
| `v05b_kasa_trzy_dowody_krotsza.mp3` | Ban i kasa w portfelu: 3 dowody (bez zdania „pieniądze przepadną”) | 15.3 s | brak w głosie | portfel z zablokowaną kwotą (2776 zł) |
| `v06_srodki_wstrzymane.mp3` | Środki wstrzymane do wyjaśnienia | 18.8 s | w głosie: poradnik | portfel / komunikat o wstrzymaniu wypłaty |
| `v07_komercja_wzor.mp3` | Dlaczego Vinted bierze cię za firmę | 22.6 s | brak w głosie | komunikat o sprzedaży komercyjnej / własna szafa na profilu |
| `v08_komercja_odwolanie.mp3` | Blokada za komercję: co napisać | 19.7 s | w głosie: poradnik | komunikat o sprzedaży komercyjnej |
| `v09_oryginal_jako_podrobka.mp3` | Oryginał usunięty jako podróbka: 4 zdjęcia | 18.6 s | brak w głosie | komunikat o usuniętym ogłoszeniu + zdjęcia metki (jpg.mp4) |
| `v10_sprawdzanie_trzeci_dzien.mp3` | Ogłoszenie 3 dni na sprawdzaniu | 13.9 s | w głosie: poradnik | ekran „sprawdzamy ogłoszenie” |
| `v11_oryginal_usuniety_krotka.mp3` | Oryginał usunięty (krótka, z CTA do pakietu) | 12.6 s | w głosie: pakiet e-booków w bio | komunikat o usuniętym ogłoszeniu |
| `v12_oszustwo_link.mp3` | Oszustwo na link do odbioru pieniędzy | 17.7 s | brak | wiadomość od oszusta (login i zdjęcie zamazane) |
| `v13_pusty_karton.mp3` | Pusty karton: nagrywaj pakowanie | 20.1 s | brak | ekran sporu / nagranie pakowania paczki |
| `cta_wiecej_w_poradniku.mp3` | Końcówka uniwersalna | 1.4 s | - | - |
| `cta_szczegoly_link_w_bio.mp3` | Końcówka do filmów o odwołaniu | 2.9 s | - | - |

## Teksty

**v01_trzy_zdania** (22.6 s)

Trzy zdania, przez które twoje odwołanie ląduje w koszu. Pierwsze: to niesprawiedliwe. Drugie: nic nie zrobiłem. Trzecie: oddajcie mi konto. Zero konkretu, więc dostajesz szablon z odmową od bota. Co działa? Fakty, czyli które ogłoszenie, skąd masz te rzeczy, gdzie masz dowód, paragon, zdjęcia metki, potwierdzenie zamówienia. Jedno pismo, spokojne, bez emocji, ponieważ pisanie w nerwach tylko pogarsza sytuację i po prostu twoje odwołanie ląduje w koszu.

**v02_szesc_miesiecy** (23.3 s)

Na odwołanie od bana masz 6 miesięcy, nie jeden wieczór. Mówię to, bo większość osób pisze odwołanie w 5 minut po blokadzie, w nerwach, i to po prostu później od razu ląduje w koszu. Czyli tak, najważniejsze: w pierwszy dzień zbierz wszystkie dowody, czyli zrzuty ekranu, dowody rozmowy, dowody zakupu. I wtedy możesz napisać jedno konkretne pismo, w którym wspomnisz o instytucjach, które mają kontrolę nad Vinted, i wtedy to odwołanie przeanalizuje człowiek, a nie bot.

**v03_odrzucone_trzy_drogi** (24.3 s)

Vinted odrzucił twoje odwołanie, myślisz, to koniec? Nie, masz jeszcze trzy drogi. Pierwsza: żądanie, żeby sprawę sprawdził człowiek, a nie automat. Druga: spór poza sądem, do tego platformy w Unii są zobowiązane. Trzecia: skarga do urzędu. Żadna z nich nie daje gwarancji odblokowania, ale każda zmusza ich, żeby ktoś naprawdę przeanalizował twoją sprawę. Kolejność i wzory pism masz napisane w poradniku odwołania od bana.

**v04_napiszcie_za_co** (18.2 s)

Dostaliście bana na Vinted? Napiszcie w komentarzu za co. Są różne powody i nie każdy da się odkręcić tak samo. Podróbka przy oryginale: da się bardzo prosto. Za sprzedaż komercyjną tak samo. Ale są na przykład powody jak kilka kont, gdzie to już jest trudniej działać i trudno odbanować konto. Ale wszystkie powody i jak odbanować konto macie opisane w tym poradniku.

**v05_kasa_trzy_dowody** (18.8 s)

Masz bana i twoje pieniądze w portfelu są zablokowane? Zrób trzy rzeczy teraz, zanim stracisz dostęp. Zrzut ekranu z kwotą. Po drugie: zrzut historii sprzedaży, z której ta kwota jest. Trzecie: zapisz maila z informacją o blokadzie. To są twoje dowody, bo jeśli Vinted usunie ci konto, to po prostu twoje pieniądze przepadną. A Vinted nie może trzymać twoich pieniędzy w nieskończoność bez podawania powodu.

**v05b_kasa_trzy_dowody_krotsza** (15.3 s)

Masz bana i twoje pieniądze w portfelu są zablokowane? Zrób trzy rzeczy teraz, zanim stracisz dostęp. Zrzut ekranu z kwotą. Po drugie: zrzut historii sprzedaży, z której ta kwota jest. Trzecie: zapisz maila z informacją o blokadzie. To są twoje dowody. A Vinted nie może trzymać twoich pieniędzy w nieskończoność bez podawania powodu.

**v06_srodki_wstrzymane** (18.8 s)

Vinted pisze: twoje środki wstrzymane do wyjaśnienia, i cisza przez kilka tygodni. Nie czekaj, napisz od razu pismo i zadaj im dwa pytania: na jakiej podstawie wstrzymujecie moje pieniądze i do kiedy. Daj termin, na przykład 14 dni. Jeśli nie odpowiedzą, pisz skargę do banku na Litwie, który nadzoruje ich płatności. Samo to zdanie w piśmie potrafi przyspieszyć o wiele sprawę. Wzór jest w tym poradniku.

**v07_komercja_wzor** (22.6 s)

Jeśli Vinted uzna twoje konto za komercyjne, a sprzedajesz swoją szafę, to możesz łatwo się od tego odwołać. Automat nie wie, kim jesteś, widzi tylko wzór. Kilka takich samych rzeczy w różnych rozmiarach, dużo nowych rzeczy z metką, kilkanaście ogłoszeń jednego dnia, te same zdjęcia na tym samym tle, tak jak w sklepie. Masz jeszcze dwa lub trzy punkty i wyglądasz jak hurtownia. Wystawiaj wolniej i mieszaj nowe z używanymi, aby nie dostać bana za komercję.

**v08_komercja_odwolanie** (19.7 s)

Blokada za sprzedaż komercyjną, a nie masz firmy? W odwołaniu nie pisz, że jesteś uczciwą osobą. To nic nie znaczy. Napisz, skąd masz te rzeczy, że są kupowane dla siebie i to jest nietrafiony rozmiar, lub na przykład masz kilka dzieci i są to ubrania po dziecku. Dołączaj dowody, paragony, potwierdzenia zamówień na twoje nazwisko. Vinted musi zobaczyć, że są to prywatne rzeczy, a nie towar na handel. Wzór takiego odwołania masz w tym poradniku.

**v09_oryginal_jako_podrobka** (18.6 s)

Vinted usunął mi oryginał jako podróbkę. Bez pytania, bez sprawdzenia, bo automat patrzy tylko na zdjęcia, a moje nic nie udowadniały. Co zmieniłem? Cztery zdjęcia do każdej markowej rzeczy: logo z bliska, metka w środku, kod produktu, szwy, plus paragon albo potwierdzenie zamówienia, jeśli mam. To 30 sekund roboty, a możecie nie dostać bana przez przypadek z automatu.

**v10_sprawdzanie_trzeci_dzien** (13.9 s)

Ogłoszenie wisi trzeci dzień na sprawdzaniu i kusi, żeby usunąć i wstawić od nowa? Nie rób tego, bo to wygląda jak duplikat i po prostu twoje ogłoszenie zostanie od razu usunięte. Poczekaj, zanim to sprawdzą, ale jeśli chcesz wiedzieć, jak przechodzić sprawdzanie ogłoszenia, wzór masz w tym poradniku.

**v11_oryginal_usuniety_krotka** (12.6 s)

Vinted usunął mi oryginał jako podróbkę, bez pytania, bez sprawdzenia, bo od razu wystawiłem rzecz i automat usuwa. Jeśli chcesz wiedzieć, jak robić ogłoszenia, aby przechodziły sprawdzanie, masz to opisane w pakiecie e-booków, które mam w linku w bio.

**v12_oszustwo_link** (17.7 s)

Tak wygląda oszustwo, na które ktoś codziennie się łapie. Wystawiasz rzecz, a po minucie pisze kupujący: kupiłem, podaj maila, a Vinted wyśle ci link do odbioru pieniędzy. Przychodzi mail, wygląda jak Vinted, prosi o numer karty, no i po kasie. Zapamiętaj jedno: Vinted nigdy nie wysyła linków do odbioru pieniędzy. Kasa wpada od razu na portfel w aplikacji. Każdy link to po prostu jest scam.

**v13_pusty_karton** (20.1 s)

Kupujący napisał, że dostał pusty karton, i Vinted oddał mu pieniądze. Moje słowo przeciwko jego. I od tego czasu każdą droższą paczkę nagrywam. Rzecz, pakowanie, zaklejanie, etykieta i wszystko jednym ujęciem bez cięć, to trwa minutę. W sporze wrzucasz film, na przykład prywatny z YouTube'a, dajesz link prywatny do YouTube'a, bo nagrania na Vinted nie da się wstawić, i masz wtedy dużą przewagę na Vinted.

**cta_wiecej_w_poradniku** (1.4 s)

Więcej masz w tym poradniku.

**cta_szczegoly_link_w_bio** (2.9 s)

Szczegóły, jak napisać odwołanie, możesz zobaczyć w linku w bio.

## Uwagi

- `v05` zawiera zdanie „jeśli Vinted usunie ci konto, to twoje pieniądze przepadną” – to nieścisłe; `v05b` to ta sama rolka bez tego zdania (zalecana).
- `v11` i `v09` to ten sam temat – publikować jedną z nich albo w dużym odstępie.
- `v12`: słowo „scam” na końcu; jeśli niepożądane, uciąć po „…na portfel w aplikacji.” (czas w `_words.json`).
- Skrypty o nowym koncie, podatkach i „skąd Vinted wie, że to ty” nie zostały nagrane w tym pliku.
