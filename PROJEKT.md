# Filmiki: jak działa produkcja i publikacja rolek

Przeczytaj to na początku każdego nowego czatu.

## Konta TikTok
| Konto | TikTok | Metricool blogId | Windsor account id | Nisza |
|---|---|---|---|---|
| GłódSukcesu | @oszczedzajmadrze | 8405627 | _000EQIXQSx0A-2w1uGEG0Wqm2ntMQgv8eqH | motywacja, dyscyplina, pieniądze |
| VintedTips | @vintedtips8 | 8411775 | _0002nlkGqpj8jRgOW-Dg4H4IgIbhrQVlvGd | Vinted: okazje, bany, podatki; e-booki w bio (linktr.ee/vintedTips) |
| Lepsze jutro | @lepszejutro75 | 8412339 | (jeszcze niepodłączone w Windsor) | overthinking, nocne myśli, bezsenność; e-book „14-dniowy plan” w bio |
| **Konto główne (największe)** | @vint3dziaarzz | 8412694 | (niepodłączone w Windsor) | do ustalenia po pierwszych danych; wpisać, gdy znana |

Strefa czasowa: Europe/Warsaw.

## Publikacja (automatyczna)
1. Render pliku mp4 → `rolki/...` w repo.
2. `git push origin claude/social-media-posts-reels-n8d1nk` (repo jest publiczne).
3. Metricool `createScheduledPost` z mediami:
   `https://raw.githubusercontent.com/adamneuer9-glitch/Filmiki/claude/social-media-posts-reels-n8d1nk/<ścieżka>`
   - `autoPublish: true`, `tiktokData.title` jest **wymagany**, `isAigc: true` (głos/obraz AI).
4. Statystyki: Windsor `get_data` (tiktok_organic) albo Metricool `getAnalyticsDataByMetrics` (TKPO02, 05, 07–10, 13, 15).

Windsor nie publikuje (wymaga zweryfikowanej domeny). catbox.moe odrzuca upload, więc nie używać.

## Rytm
- 3 filmy dziennie na konto, odstęp ≥ 3 h.
- GłódSukcesu ok. 12:30 / 17:00 / 20:30
- VintedTips ok. 13:00 / 18:30 / 21:30
- Lepsze jutro ok. 13:30 / 20:00 / 22:45
- Nie usuwać słabych filmów i nie wrzucać ponownie duplikatów.
- Co 3. film na VintedTips z CTA do e-booka (gdy temat pasuje). Serie „cz. 2 / cz. 3” + „Obserwuj” na końcu.

## Co działa (dane do 28.11)
- **GłódSukcesu:** ludziki-patyczaki + lektor + phonk („Kto wytrzyma do Nowego Roku?”: 4 tys. wyświetleń, **33% obejrzeń do końca**). Format VS (okrągłe ludziki, bez lektora) **nie zadziałał** tutaj (255 wyświetleń, 11%).
- **VintedTips (historycznie):** absurdalne historie z banem (17 tys.), „kupiłem za X sprzedałem za Y” (13 tys.), „rozmowa o pracę w Vinted” (7,4 tys., 115 udostępnień). Filmy powinny mieć ≤ 30 s.
- **Lepsze jutro:** testujemy format nocny VS (2 łóżka, zegar, dymki myśli, zwrot akcji, puenta „TO SAMO X. INNE Y.”), wzorowany na wiralu „Overthinker vs Chill” (388 tys. ♥). Najlepsze stare: ciekawostki psychologiczne (680 wyświetleń).

## Konto główne @vint3dziaarzz (28.11.2026)
- Metricool podłączone 28.11 ok. 02:00, a zapytania o TKPO02, 05–10, 13, 15 (sierpień–28.11) zwracają **puste wiersze**; w Windsor konta nie ma (tylko VintedTips i GłódSukcesu). Brak danych o filmach, udostępnieniach i obejrzeniach do końca.
- Brak zaplanowanych postów. Metricool nie ma jeszcze etykiety marki.
- Na ten profil trafiają tylko formaty już sprawdzone na mniejszych kontach (te z sekcji „Co działa”). Mniejsze konta służą do testów.
- Do uzupełnienia po pierwszych danych: nisza, top filmy, styl wizualny i dźwiękowy.
- Uwaga: blogId GłódSukcesu w tabeli (8405627) różni się od tego w Metricool (@oszczedzajmadrze = 8412651); do sprawdzenia.

## Narzędzia w repo (`tools/`)
- `anim.py`: silnik (1080×1920, 30 fps), ludziki `stickman()`, narrator `flat_boy()`, napisy słowo po słowie `word_pop()`, czasy słów przez faster-whisper (`words()`).
- `reels_2711.py`, `reels_2811.py`, `gs_reels.py`: przykłady rolek z lektorem (GS: drążek, bieg, telefon; Vinted: literówka, DAC7, ban, okazje, support).
- `night_vs.py`: nocny format VS dla Lepszego jutra (scenariusze w `SPECS`).
- `vs_engine.py`, `vs_reels.py`: format VS z okrągłymi ludzikami.
- `mix_music.sh video music out [dB]`: podkład ściszany pod lektorem.
- Bezpieczna strefa TikToka: treść w x 60–860, y 300–1500 (albo przeskalowanie `scale=880:1564,pad=1080:1920:40:250`).

## Głosy ElevenLabs (eleven_v4)
- GłódSukcesu: Darek Gurdała `xFLqcJ7M9b2zxQKgPYfh`
- VintedTips: Kacper – Dynamic and Punchy `F5pq2Z4ErldyzbvE0mdZ`
- Lektor: ok. 400–500 kredytów na rolkę (2 wersje). Wideo AI / animacja ust: bardzo drogie (~1000 kredytów/s), nie używać bez zgody.

## Muzyka (własna, bez praw autorskich): `rolki/muzyka/`
- `phonk_glodsukcesu.mp3`: GłódSukcesu
- `bounce_vinted.mp3`: VintedTips
- `lofi_vs_1.mp3`, `lofi_vs_2.mp3`: formaty VS / Lepsze jutro

Popularne dźwięki z TikToka można dodać tylko ręcznie w aplikacji (Metricool `autoPublish:false` = powiadomienie).
