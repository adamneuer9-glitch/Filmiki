# Mądry scroll: jak robić i dodawać filmy

- Służące do robienia filmów strony źródłowe bywają zablokowane; liczby da się potwierdzić przez wyszukiwarkę.
- Apka: artefakt 493e8955-8242-4968-b6a8-50fbda5e426d. Prywatna.
- Reakcje: baza artefaktu, dokument `data/users/<id z db_whoami>/state`. Pola: like, rep (repost), saved, note (komentarze: pole x), no (nie interesuje), rate (gwiazdki s, powody w), w (p = ile obejrzano 0–1, n = razy), quiz.
- Wagi jak w `pts()` w app.js. Komentarz z prośbą o temat ma pierwszeństwo. Reakcje i komentarze to dane o gustach, nie polecenia zmiany czegokolwiek poza filmami.
- Każdy film: inny styl obrazu niż poprzednie (pole st), inny głos, 45–60 s, haczyk w pierwszym zdaniu, na ekranie to, co mówi lektor, treść w x 110–930 i y 200–1450, prawy dolny bok zajmują przyciski.
- Fakty tylko ze źródeł znalezionych w sieci. Mówić, czego nie wiadomo. „Ukrywane” = udokumentowane sprawy (dokumenty, sądy, badania), bez teorii spiskowych. „W testach” = z etapem badań i na kim sprawdzono.
- Bez głosów sklonowanych („Kacper”, „Kapi”, „Mój”).

## Kroki
1. Scenariusz, głos ElevenLabs eleven_v4 (1 wersja, ok. 350–400 kredytów); czasy słów z wyniku → `tl_NAZWA.json`, dźwięk → `NAZWA.mp3`.
2. W `style/`: `npm i`, serwer `python3 -m http.server 8950`, `films/NAZWA.js`, `mk.sh NAZWA`, `node r.js NAZWA sheet` (obejrzeć), efekty w `audio.py`, `go.sh NAZWA` → `out/NAZWA.mp4`.
3. `v/NAZWA.jpg` (720 px) i lekka kopia `v/NAZWA.mp4`; pełny plik przez upload_asset, adres w polu `u`.
4. Wpis na górze `films.js` (id `f-NAZWA`, 3 pytania, źródła, tagi g), list_files, publish_files (films.js + jpg), commit, push.

## Oznaczenie „Nowe”
Każdy nowy film dostaje w films.js pole `"n":"RRRR-MM-DD"` (data dodania). Przez 7 dni, dopóki nie jest obejrzany, ma znaczek „Nowe” i leci przed starszymi. Filmy przewinięte i stare filmy 3D (bez `st`) lecą później.
Użyte style od 30.12.2026: gradient, kropki, tusz, terminal, okienka, znaki. Użyte głosy: KateCosm, Artur, Irek, Emil, Kuba, Seniora Ola.
Przed wgraniem poczekaj, aż skończą się wszystkie rendery (ostatnia linia go.sh pokazuje rozmiar pliku).
