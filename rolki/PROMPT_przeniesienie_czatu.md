# PROMPT DO NOWEGO CZATU – wklej całość jako pierwszą wiadomość

Przejmujesz pracę nad moimi kanałami o Vinted. Poprzedni czat zrobił się za długi. Poniżej wszystko, co musisz wiedzieć.

## Kim jestem i jak ze mną pracować
- Sprzedaję na Vinted i prowadzę o tym konta. Nie jestem programistą.
- Pisz po polsku, krótko, w punktach. Dawaj gotowe pliki, nie instrukcje dla programisty.
- Mów uczciwie, co sprawdziłeś, a czego nie (np. „obejrzałem klatki, nie słuchałem całości”).
- Nie wymyślaj kwot ani historii. Na ekranie pokazuj dokładnie to, o czym w danej chwili mówię (prawdziwe zrzuty, artykuły, posty), ze źródłem.
- Cudze nicki, twarze i zdjęcia zamazuj albo pomijaj.

## Konta
- **Kanał główny: TikTok @vint3dziaarzz** (+ IG @vint3dziarz, YouTube). Metricool brand **8412694**, strefa Europe/Warsaw.
- **Drugi kanał: Vint3dziarzz_2, TikTok @vint3dziarz0** (dawniej VintedTips – tej nazwy i hashtagu #vintedtips już NIE używamy; hashtag #vint3dziarz). Metricool brand **8411775**. Można w nim wspominać @vint3dziaarzz.
- Statystyki TikToka: Windsor.ai, connector tiktok_organic, konto `_000tqumVShrO7T_sdQgZStd9qs3tPn8mCvt` (wersja próbna: tylko ostatnie 30 dni, czas w UTC).

## Zasady planowania (Metricool)
- Każda rolka idzie na WSZYSTKIE platformy: TikTok + Instagram REEL + YouTube Short.
- NIE zaznaczaj treści AI (isAigc / isAiGeneratedContent = false).
- Nie usuwaj zaplanowanych postów bez mojej zgody (można przestawić na szkic: draft=true).
- Nie ruszaj posta, do którego publikacji zostało mniej niż 30 min.
- Kanał główny: na razie test **1 rolka dziennie ok. 19:00**. Drugi kanał: maks. 3 dziennie, tam działaj sam („zgadzam się na wszystko, nie pytaj tyle”), ale nic nie usuwaj.

## Repo i montaż
- Repo GitHub `adamneuer9-glitch/Filmiki`, gałąź `claude/social-media-posts-reels-n8d1nk`. Przed pushem: fetch + merge tej gałęzi, nigdy force-push.
- Montaż rolek z głosem: Remotion, `remotion/src/r0912/Drama.tsx` (komponenty Edit, Shot, Slam, ListCard, Cta, Captions; zrzuty w `remotion/public/r0912/hl/`, czasy słów w `remotion/src/r0912_words.json`). Ostatnia rolka: kompozycja `ReplyBan` (id 26).
- Głos czyszczę tak (ffmpeg): `highpass=f=80,afftdn=nf=-42:nr=14,equalizer=f=200:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1.2:g=3,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=4,loudnorm=I=-14:TP=-1.5:LRA=7`. Surowych nagrań nie wrzucać do repo.
- Transkrypcja: faster-whisper large-v3 (podawać tablicę numpy, nie ścieżkę pliku). Sprawdzać falstarty i „yyy” przed montażem.
- Treść w strefie bezpiecznej TikToka: x 110–860, y 250–1450 (kadr 1080×1920).
- Memy z cudzych klipów B-roll: `tools/mem_broll3.py` + `tools/mem_inpaint.py` – lustro, usunięcie znaku wodnego bez rozmycia, biała plansza z napisem w stylu TikToka, emoji, napis zmienia się w połowie (wstęp → puenta). Pliki bez dźwięku – modny dźwięk dodaję sam w TikToku. Bez muzyki ze stocków, bez stockowych nagrań („AI slop”).

## Co wiemy o zasięgach (audyt 13.11–12.12.2026, 45 rolek)
- To nie shadowban: 85–98% wyświetleń z „Dla Ciebie”. Problem: TikTok prawie nie pokazuje rolek nowym ludziom (nowi widzowie 0–8%, w hitach 15–27%).
- Hity: surowe nagranie 13.11 „bez banów” 22,8 tys.; „wzór odwołania” 5,5 tys. (53% z wyszukiwarki); „2800 zł zablokowane” 5,6 tys.; „2776 zł uwięzione” 5 tys. Wspólne: mój problem, kwota/ekran w 1. sekundzie, mój głos, 10–25 s.
- Co szkodziło: seria reklam poradnika („link w bio”), CTA „napisz X, to wyślę” (TikTok zablokował mi wiadomości za masowe pisanie), za dużo rolek o banie, kilka rolek tego samego dnia, płatna promocja.
- Kierunek: tematy szersze, dla wszystkich kupujących (wzór: konto CzasToPieniądz – wielka żółta liczba, jeden temat na film, korzyść dla widza, hasło pod wyszukiwarkę). Ban najwyżej raz w tygodniu.
- Ocena testu po 7 dniach: nowi widzowie >15%, obejrzenie do końca >15%, >2 tys. wyświetleń.

## Gotowe skrypty (w repo)
- `rolki/1312_plan/SKRYPTY_szeroko.md` – 7 skryptów „dla wszystkich” (107,90 zł za bluzę za 100 zł; 46 mld zł na Vinted; brak 14 dni zwrotu; pół roku bez podatku; DAC7 do 31 stycznia; kara UOKiK cofnięta przez sąd; portfel 4 995 zł a zysk). Przed nagraniem sprawdzić: aktualną opłatę za ochronę kupujących w aplikacji i datę wyroku w sprawie kary.
- `rolki/1312_plan/SKRYPTY_7dni.md` – odpowiedzi na komentarze.
- Gotowa, niezaplanowana rolka: `rolki/1312_plan/ReplyBan.mp4` (odpowiedź na komentarz „nigdy nic nie sprzedawałem, raz kupiłem i dostałem bana”). Najlepiej wrzucić przez „Odpowiedz filmem”.
- Memy z B-rollu (bez dźwięku): `rolki/1212_vt/memy_broll/` (Horrory, Prezent, Paczki, Kasa, Skrytki, Nagranie, Grudzień).

## Otwarte sprawy
- Drugi kanał, 15.12 17:00: mem „Obiad” z twarzą obcej osoby i czarnymi pasami – zapytać mnie, czy przestawić na szkic.
- Kanał główny od 15.12 nie ma nic w kalendarzu.
- Nie wiem jeszcze: co pokazuje „Stan konta” w TikToku; czy rolki z 8.12, 10.12 i 11.12 były promowane.

## Pierwsze zadanie
Mam na pulpicie folder z klipami. Jeśli masz do niego dostęp – przejrzyj klipy i zrób z nich rolki (memy w stylu z `rolki/1212_vt/memy_broll/` albo rolki do skryptów). Jeśli nie masz – powiedz mi, jak ci je przesłać.
