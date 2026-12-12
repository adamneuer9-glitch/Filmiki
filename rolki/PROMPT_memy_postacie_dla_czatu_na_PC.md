# Zadanie: zebrać klipy z postaciami pod memy o Vinted (działasz na komputerze użytkownika, Windows)

Masz dostęp do folderu `C:\Users\Komputer\Desktop\Filmy`. Pracujesz na komputerze użytkownika, więc możesz otwierać TikToka, YouTube i Instagrama. Sesja w chmurze tego nie może, bo blokuje je jej sieć. Dlatego to zadanie jest Twoje.

## O użytkowniku i koncie
- Prowadzi konta TikTok o sprzedaży na Vinted: @vint3dziaarzz (główne) i @vint3dziarz0 (drugie konto „Vint3dziarzz_2”, tu idą memy).
- Tematy: bany na Vinted, paczki idące tygodniami, „środki wstrzymane”, „kupujący zgłosił problem”, „ostatnia cena?”, oferty za 10% ceny, zagraniczni kupujący (Estończyk, Szwed), 150 sprzedaży i zero firmy.
- Nie jest programistą. Pisz krótko, w punktach, po polsku. Na końcu powiedz wprost, co się udało, a co nie.
- Zdecydował sam: robimy memy na cudzych klipach z postaciami z polskiego internetu (takich rolek jest pełno na TikToku). Klipów bez postaci (sama ręka, paczkomat innych resellerów) NIE bierzemy.

## Cel
Znaleźć 15–25 krótkich (3–10 s), śmiesznych wypowiedzi znanych postaci z polskiego internetu, które da się podpiąć pod sytuację z Vinted jako odpowiedź, wymówkę, reakcję albo przechwałkę.

Te już mamy. Nie powtarzaj ich, ale traktuj jako wzór:
- „Mareczek”: gość w swetrze LV w czerwonym studiu podcastu, chaotycznie tłumaczy historię. Napis: „pov: sprzedawca z Vinted tłumaczy, czemu paczka szła 3 tygodnie”.
- Załęcki (rudy chłopak, podcast): „Jestem gangsterem po prostu… Kim jesteś? Gangsterem.” Napis: „Vinted: skąd masz 150 sprzedaży i zero firmy? / Ja:”.
- „Dinner before / after”: obiad, kiedy Vinted wypłacił kasę, i obiad, kiedy napisał „środki wstrzymane”.

## Gdzie szukać
- TikTok: „pov podcast”, „mareczek”, „załęcki”, „fame mma konferencja”, „prime mma”, „kanał sportowy podcast”, „żurnalista”, „patostreamer”, „memy podcast”. Szukaj też kont, które wrzucają urywki z napisem „pov:”.
- YouTube: podcasty i konferencje (Fame MMA, Prime MMA, Żurnalista, Kanał Sportowy, Bandura i inne) oraz Shorts z tymi postaciami.
- Instagram: reelsy z tymi urywkami.
- Gdy znajdziesz dobry urywek na TikToku, poszukaj tego samego fragmentu w oryginale na YouTube, bo tam nie ma wypalonego napisu.

## Czego szukać
- Wymówki, przechwałki, oburzenie, „nie wiem, o co chodzi”, śmiech, zaprzeczanie, groźby w żartach, absurdalne tłumaczenia.
- Jedna osoba w kadrze, wyraźna twarz, czysty dźwięk.
- Najlepiej bez wypalonego napisu na twarzy. Jeśli napis jest, zanotuj, gdzie: góra, środek albo dół. Stary napis potem wykadrujemy, bez rozmyć, więc twarz nie może być przez niego zasłonięta.
- ODRZUĆ: przemoc, rasizm, wyśmiewanie osób z niepełnosprawnością, treści seksualne, osoby niepełnoletnie.

## Jak zapisać
Do cięcia jest gotowe narzędzie. Jeśli rozpakowany folder `memy_zbieracz` (pliki `zbierz.py`, `ZBIERZ.bat`, `lista.txt`) leży gdzieś na Pulpicie albo w `Filmy`, użyj go:
1. Do `lista.txt` dopisz po jednym klipie w linii:
   `link | od | do | postać | krótki opis | dokładne słowa | napis w źródle (brak/góra/środek/dół) | 1–2 propozycje napisu o Vinted`
   Czasy podawaj jak `1:23`, `1:23.5` albo `83`.
2. Uruchom `python zbierz.py` w tym folderze. Pierwszy raz zainstaluj zależności: `python -m pip install -U yt-dlp imageio-ffmpeg`.
   - Skrypt sam dokłada 0,5 s zapasu z każdej strony i tnie do maksymalnie 12 s.
   - Zapisuje do `C:\Users\Komputer\Desktop\Filmy\memy_postacie\` pliki `NN_postac_opis.mp4` i `NN_postac_opis.jpg`.
   - Tworzy `LISTA.md` i pakuje wszystko do `Filmy\memy_postacie.zip`, a powyżej 100 MB do `_1`, `_2`…
3. Gdy TikTok albo Instagram nie chce pobrać, ustaw zmienną `MEMY_COOKIES=firefox` albo `edge` (przeglądarka, w której użytkownik jest zalogowany) albo weź ten sam fragment z YouTube.

Jeśli narzędzia nie ma, zrób to samo ręcznie:
- `yt-dlp --download-sections "*START-KONIEC" --force-keyframes-at-cuts -f "bv*+ba/b" --merge-output-format mp4`
- Zrzut klatki: `ffmpeg -ss T -i plik.mp4 -frames:v 1 plik.jpg`.
- Najlepsza dostępna jakość, orientacja jak w źródle, ŻADNYCH własnych napisów.
- `LISTA.md` jako tabela z kolumnami: Nr | Postać | Słowa z klipu (spisane dokładnie) | Link do źródła | Czas w źródle od–do | Wypalony napis (brak/góra/środek/dół) | Propozycje napisu o Vinted („pov: …” albo „Vinted: … / Ja:”).

Przed spakowaniem obejrzyj każdy klip. Sprawdź, czy wypowiedź nie jest ucięta w pół słowa, czy jest dźwięk i czy w kadrze jest tylko jedna osoba.

## Zakazy
- Niczego nie publikuj i niczego nie wrzucaj na żadne konto (TikTok, Instagram, YouTube, Metricool).
- Nie ruszaj innych plików w folderze `Filmy`.

## Na koniec napisz użytkownikowi krótko, w punktach:
- ile klipów zebrałeś (i których nie udało się pobrać),
- gdzie jest folder i zip (albo zipy),
- że ma wysłać zip albo pliki mp4 razem z `LISTA.md` do czatu w chmurze. Tam powstaną rolki w stylu TikToka: białe napisy z czerwonym wyróżnieniem, bez rozmyć, stare napisy wykadrowane.
