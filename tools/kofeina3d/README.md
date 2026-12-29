# Kofeinek 3D (three.js) – „Jak działa kofeina”
Kolejność: `npm i` → `python3 tts.py` (lektor Azure Grant) → `python3 wh.py` (czasy słów, faster-whisper) → `python3 align.py` → `npx esbuild main.js --bundle --outfile=main.bundle.js` → `python3 -m http.server 8931` (w tym folderze, w tle) → `node render.js 4` (klatki do `fr/`) → `python3 sfx.py` → ffmpeg (klatki + mix).
Podgląd wybranych sekund: `node shot.js arkusz.jpg 330 0 5 10`.
`lib.js` = postać `Bean` (Kofeinek), człowiek ze szkła, organy, cząsteczki; `main.js` = sceny. Wszystkie modele własne.

`krotka/` = wersja 59 s z naukowym lektorem (osobny scenariusz i sceny; kroki te same, skrypty otwierają stronę pod /kr/main.html).

`cukier/` = film o cukrze (58 s, postać: kostka cukru). Sceny w `scenes.js`, `build.sh` skleja je w `main.js`; skrypty otwierają stronę pod /cu/main.html.

`cukier_ab/` = film „Sposób A kontra B” (81 s): cukry proste i złożone, efekty w czasie, porady. Strona pod /ab/main.html.
- `ibuprofen/` – film „Skąd tabletka wie, gdzie boli?” (78 s), wynik w `rolki/ibuprofen/`. Kolejność: tts.py, wh.py, align.py, build.sh, render.js, sfx.py.
