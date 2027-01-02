# Filmiki: jak działa produkcja i publikacja rolek

Przeczytaj to na początku każdego nowego czatu.

## Konta TikTok
| Konto | TikTok | Metricool blogId | Windsor account id | Nisza |
|---|---|---|---|---|
| GłódSukcesu | @oszczedzajmadrze | 8412651 (od 28.11 po ponownym dodaniu; stary 8405627 już nie działa) | _000EQIXQSx0A-2w1uGEG0Wqm2ntMQgv8eqH | motywacja, dyscyplina, pieniądze |
| VintedTips | @vintedtips8 | 8411775 | _0002nlkGqpj8jRgOW-Dg4H4IgIbhrQVlvGd | Vinted: okazje, bany, podatki; e-booki w bio (linktr.ee/vintedTips) |
| Lepsze jutro (LekturyWminute) | @lekturywminute (+ Instagram @lekturywminute_ od 3.12) | 8412339 | (jeszcze niepodłączone w Windsor) | **od 30.11: LEKTURY SZKOLNE I MATURA z polskiego** (wcześniej: overthinking/nocne myśli) |
| **Konto główne (największe)** | @vint3dziaarzz (+ Instagram @vint3dziarz, YouTube UCUQ3cKQL4zWXqSmJFv-OMEQ) | 8412694 | (niepodłączone w Windsor) | Vinted: bany/blokady, oszustwa, okazje, podatki; grupa i poradniki w bio |

Strefa czasowa: Europe/Warsaw.

## Publikacja (automatyczna)
1. Render pliku mp4 → `rolki/...` w repo.
2. `git push origin claude/social-media-posts-reels-n8d1nk` (repo jest publiczne).
3. Metricool `createScheduledPost` z mediami:
   `https://raw.githubusercontent.com/adamneuer9-glitch/Filmiki/claude/social-media-posts-reels-n8d1nk/<ścieżka>`
   - `autoPublish: true`, `tiktokData.title` jest **wymagany**, `isAigc: false` (decyzja właściciela od 28.11: bez oznaczenia AI na TikToku).
4. Statystyki: Windsor `get_data` (tiktok_organic) albo Metricool `getAnalyticsDataByMetrics` (TKPO02, 05, 07–10, 13, 15).

Windsor nie publikuje (wymaga zweryfikowanej domeny). catbox.moe odrzuca upload, więc nie używać.

## Rytm
- 3 filmy dziennie na konto, odstęp ≥ 3 h.
- GłódSukcesu ok. 12:30 / 17:00 / 20:30
- VintedTips ok. 13:00 / 18:30 / 21:30
- Lepsze jutro (lektury): maks. 2 filmy dziennie, odstęp min. 4 h, ok. 15:30 i 20:00 (uczniowie po lekcjach)
- Nie usuwać słabych filmów i nie wrzucać ponownie duplikatów.
- Co 3. film na VintedTips z CTA do e-booka (gdy temat pasuje). Serie „cz. 2 / cz. 3” + „Obserwuj” na końcu.

## Co działa (dane do 28.11)
- **GłódSukcesu:** ludziki-patyczaki + lektor + phonk („Kto wytrzyma do Nowego Roku?”: 4 tys. wyświetleń, **33% obejrzeń do końca**). Format VS (okrągłe ludziki, bez lektora) **nie zadziałał** tutaj (255 wyświetleń, 11%).
- **VintedTips (historycznie):** absurdalne historie z banem (17 tys.), „kupiłem za X sprzedałem za Y” (13 tys.), „rozmowa o pracę w Vinted” (7,4 tys., 115 udostępnień). Filmy powinny mieć ≤ 30 s.
- **Lepsze jutro:** testujemy format nocny VS (2 łóżka, zegar, dymki myśli, zwrot akcji, puenta „TO SAMO X. INNE Y.”), wzorowany na wiralu „Overthinker vs Chill” (388 tys. ♥). Najlepsze stare: ciekawostki psychologiczne (680 wyświetleń).

## Konto główne @vint3dziaarzz (dane Metricool, 28.11.2026)
- Nisza: **Vinted** (bany/blokady, oszustwa, okazje, podatki/DAC7), z CTA do grupy zamkniętej i poradników w bio. 37 filmów od 30.10 do 25.11, razem ok. 92 tys. wyświetleń (średnia ok. 2,5 tys., mediana ok. 1,2 tys.).
- Top: „Jak działać na vinted bez banów sprzedając masowo?” 17,2 tys. wyśw., 662 ♥, 40 udostępnień (13.11, 48 s); „Cały pakiet… w bio” 9,1 tys. (276 ♥, 29 udost.); „Zainteresowani szukaniem okazji” 6,6 tys. (138 ♥); „Zablokowali Ci konto… 4 odblokowane” 6,1 tys. (151 ♥, 17 udost.); „Uważaj na oszustwa” 5,5 tys.; DAC7 4,2 tys.
- Działa: temat banów/blokad i oszustw, dowód („4 konta odblokowane”), film 25–60 s. Słabo: ogólne zachęty do poradnika/grupy (ok. 800–1600).
- Starsze hity (25–27.10): „Niedzielny poranek… za ile kupiłem i sprzedałem” 55 tys., „Napisz 'vinted'” 24 tys., Louis Vuitton za 130 zł 10 tys. Najlepiej działa prawdziwy zakup/zysk pokazany na ekranie.
- Trend: od 18.11 żaden film nie przekroczył 1,7 tys. wyśw.
- Brak jeszcze: % obejrzeń do końca (TKPO13), średniego czasu oglądania (TKPO15); w Windsor konta nie ma.
- Na ten profil trafiają tylko sprawdzone formaty; mniejsze konta to poligon testowy.

### Strategia od 28.11.2026 (decyzja właściciela, po spadku zasięgów)
- Dane: październik 66 filmów, mediana 1 790, średnia 8 750, 13 hitów >10 tys. (max 64 tys.); 1–25.11 mediana 1 260, 1 hit (17 tys.); 19–25.11 mediana 620, max 820; 28.11: 1 118 / 233 / 148.
- Hity miały: (1) prawdziwy dowód z konta na ekranie (powiadomienie o blokadzie, komunikat DAC7 z kwotami, skrzynka, zamówienia, paczki), (2) długość 35–71 s (mediana ok. 48 s; od 14.11 filmy 14–32 s i żaden >2 tys.), (3) konkretny fakt w 1. sekundzie.
- Słabo: przewijanie ogłoszeń + „napisz OKAZJE” (średni czas oglądania 2,9 s z 13 s), makiety telefonu z ogólnymi napisami, strony sprzedażowe z poradnikiem.
- Zasady: 40–60 s; hook w 2 s = konkretny fakt z ekranu; tylko prawdziwe nagrania właściciela (bez makiet udających ekrany, bez zmyślonych kwot/faktów, bez obiecywania zarobków), dane osobowe zamazane; max 1–2 filmy dziennie; koniec = pytanie albo zapowiedź części 2; link do poradnika w bio najwyżej co 3. film; zero filmów „przewijam ogłoszenia + napisz OKAZJE”.
- Podział tematów: tu bany, podatki, odwołania, oszustwa; okazje i triki zakupowe tylko na VintedTips (@vintedtips8).
- Praca: właściciel wysyła nagrania ekranu → Claude pisze scenariusz (hook, ujęcia z nagrań, tekst, długość, czego brakuje) → właściciel nagrywa głos → Claude montuje → publikacja w Metricool dopiero po akceptacji filmu. Zaplanowanych postów nie usuwać ani nie nadpisywać bez zgody.
- Od 29.11 w Metricool (blogId 8412694) podpięte są też Instagram @vint3dziarz i YouTube. Każdą rolkę planować na `tiktok` + `instagram` (`instagramData.type: REEL`) + `youtube` (`youtubeData`: `type: short`, `title` do 100 znaków z `#shorts`, `madeForKids: false`, `privacy: public`).
- Od 1.12: KAŻDY film kończy się słowem-kluczem do komentarza (BAN / MAM / ZASADY / VINTED / PODATKI), w filmie (plansza „Napisz X”, w reels_pro: `end_cta`) i w opisie. Pod „Napiszcie BAN” było 95 komentarzy, ten format sprzedaje.
- Godziny: 5:00–9:59 mediana 4 196 wyśw., 10–14 tylko 1 358 (108 filmów) → pierwszy film dnia ok. 8:00, drugi ok. 18:00.
- Napisy: między słowami w różnych kolorach zawsze odstęp ≥ 0,38×rozmiar + 14 px (obrys zjadał spację, poprawione 30.11 w reels_pro i reels_2811v).
- Po 24 h od publikacji sprawdzić wyniki (wyświetlenia, obejrzenia do końca, udostępnienia, nowi obserwujący) i dopisać wnioski tutaj.

- Wyniki 28–29.11 (TikTok, stan 30.11): ban z głosem właściciela i prawdziwym ekranem blokady (25 s) 1 724 wyśw., 5 udostępnień, najlepszy z nowych; wysyłka (16 s) 1 334; DAC7 z AI (29 s) 1 802; DAC7 z głosem (15 s) 786; okazje „napisz OKAZJE” (13 s) 265. Potwierdza: prawdziwy ekran > ogólnik, a okazje nie na to konto. Obejrzeń do końca Metricool nie zwraca (TKPO13/15 puste).
- Wszystkie hity >4 tys. trwały 25–71 s i miały prawdziwy ekran albo konkret (blokada, oszustwo, DAC7, zakup z ceną); najwięcej udostępnień: ban masowa sprzedaż (42), „Napisz vinted” (70), „Cały pakiet” (29), „4 konta odblokowane” (19).

## GłódSukcesu: strategia od 29.11.2026 (decyzja właściciela, po analizie danych)
- Bariery 500–700 wyświetleń nie przebijają porady o pieniądzach ani filmy „4 zasady” / „link w bio” (ok. 650 wyśw., 2–8% do końca). Przebijają tylko filmy motywacyjne o dyscyplinie z ludzikami (6 613, 4 380, 2 683, 2 477). Ruch w 95–99% z „Dla Ciebie”, więc liczy się utrzymanie widza.
- Tylko seria „Kto…?” z ludzikami: lektor Darek, phonk, ok. 25 s, pytanie w tytule i na końcu, bez „linku w bio”. Metafora zmienia się co film (bieg, telefon, schody, ring, podium, lina), drążek najwyżej raz na 5–7 filmów. Każdy film ma nowy zwrot akcji.
- Montaż pod muzykę: upadki i kroki na uderzeniach basu (`kicks()` w `tools/reels_schody.py`), na zwrocie akcji lektor milknie, a muzyka wchodzi pełną głośnością (`tools/mix_twist.sh`).
- Maks. 2 filmy dziennie, odstęp min. 4 h. Godziny z `getBestTimeToPostByNetwork` (pn/wt szczyty 10:00, 12:00, 18:00).
- Plan: pon. 30.11 10:00 G3 (Kto dobiegnie do celu?), 18:00 G4 (Ile wytrzymasz bez telefonu?). TEST DŹWIĘKU „schody”: wersja A z phonkiem, wt. 1.12 10:00 (autoPublish true); wersja B bez muzyki, śr. 2.12 10:00 (autoPublish false, właściciel dodaje popularny dźwięk w aplikacji). Po 48 h porównać średni czas oglądania, obejrzenia do końca i powtórki (średni czas > 26,7 s).
- Wyniki sprawdzane po 24 h i 48 h, wnioski dopisywać tutaj.

## GłódSukcesu: analiza 30.11 i NOWY FORMAT „LICZNIK / OBSTAW” (od 1.12)
Dane Windsor, 44 filmy z listopada (wyśw. / śr. czas oglądania / % długości):
- Hity: podium „BYŁEŚ OSTATNI.” 6 742 / 12,8 s (44%), 29 obs., 91 zapisów; „Kto zostanie na drążku do 1 stycznia?” 4 435 / 12,9 s (55%), 33% do końca; liczniki na drążku 2 522–2 708; „Kto dobiegnie do celu?” (licznik metrów) 2 378 / 15,4 s (56%).
- Klapy: porady o pieniądzach, „4 zasady”, link w bio: 1,6–3,9 s oglądania, 440–520 wyśw.; schody 7,4 s (28%), lina 9,6 s (36%), zasady/lejki 6–9 s.
- Przyczyny słabych wyników: (1) brak widocznej stawki i licznika — hity miały sekundy/metry/miejsca na ekranie i niepewny wynik; (2) wolny start — lektor opowiadał („Pięciu ludzi, jedne schody…”), widz odpadał w 3–6 s; (3) przewidywalne zakończenie (zawsze wygrywa „TY”); (4) porady/zasady/oferta = TikTok nie pokazuje dalej; (5) filmy rano (7:00–10:00) słabe, hity wychodziły 13:50–21:20.
- Uwaga: dane z ostatnich 1–2 dni w Windsor są z pamięci podręcznej (plan próbny, bez odświeżania), więc liczby 29–30.11 są niepełne.
- NOWY FORMAT: w 1. klatce wielki tekst wyniku/stawki („BYŁEŚ OSTATNI.”, „OBSTAW: 1, 2, 3 CZY 4?”), numery i liczniki nad ludzikami, krótki lektor tylko na start i na wynik, środek bez lektora z phonkiem na pełnej głośności (`tools/mix_twist.sh`), wynik nieoczywisty, buźki z emocjami, konfetti, pytanie z liczbą/numerem do komentarzy. Silnik: `tools/reels_licznik.py` (podium, mors, deska), pliki `rolki/0112g/`.
- Plan 1.12: 14:00 podium „Byłeś ostatni. Rok później…”, 17:30 morsowanie „Kto wyjdzie ostatni? Obstaw”, 21:00 deska „Kto wytrzyma najdłużej? Obstaw”.
- Wyniki po ~24 h (Windsor, 30.11 21:00): **G3 „Kto dobiegnie do celu?”** (29.11 17:00, licznik metrów) 2 381 wyśw., 15,4 s śr. oglądania (56%), 28,8% do końca, 4 udost., 3 kom., +4 obs. **G4 „Ile wytrzymasz bez telefonu?”** (29.11 20:30, licznik godzin) 280 wyśw., 13,1 s (46%), 9,5% do końca, 0 udost./kom., +1 obs. Wniosek: G3 potwierdza format z licznikiem i niepewnym wynikiem; G4 ma dobrą retencję, ale nie przebił puli testowej (trzeci film dnia, 3,5 h po poprzednim, możliwe dane jeszcze z pamięci podręcznej).
- Wyniki po ~24 h (Windsor, 1.12 11:30): **SCHODY A** (30.11 10:00, phonk, zwrot akcji) 234 wyśw., 7,3 s (28%), 4,9% do końca, 0 obs. **LINA** (30.11 14:00) 256 wyśw., 9,7 s (37%), 7,9% do końca, +1 obs. Obie utknęły w puli testowej. Wniosek: sam zwrot akcji + muzyka na pełnej głośności nie wystarczają, jeśli w 1. klatce nie ma stawki/licznika (G3 z metrami 2 381 wyśw. i 29% do końca). Wersja B schodów (sam głos, autoPublish false, 30.11 18:00): w danych brak filmu z tą godziną, czyli prawdopodobnie nie została opublikowana ręcznie, więc test dźwięku A vs B nie ma porównania.
- Kolejne odcinki: ten sam schemat z nowymi konkurencjami (bieg z metrami, wstrzymanie oddechu, bez telefonu w godzinach, zimny prysznic, pompki), raz na kilka filmów kontynuacja hitu (podium cz. 3).

## GłódSukcesu → „Rozproszony mózg”: nowy styl ILUSTROWANY (od 1.12, wzór: konta typu @mojaprzygodazadhd)
- Styl: odręczne rysunki (`tools/illustr.py`, aggdraw + font Patrick Hand), pastelowe tła z fakturą papieru zmieniane co scenę, okrągła postać z buźką, rekwizyty (zegar, telefon, drzwi, klucz…), duże napisy u góry słowo po słowie z czerwonymi wyróżnieniami, spokojny lektor Darek, cicha muzyka lofi. 30–35 s, zakończenie pytaniem. Treść relatable/edukacyjna, bez diagnozowania.
- Odcinki: `tools/reels_ilustr.py` (zaraz / termin / pokoj), pliki `rolki/ilustr/*_final.mp4`. Nowy odcinek = dopisać wpis w REELS (beats z *wyróżnieniami* + sceny) i nagrać lektora.
- Wyniki trzeba sprawdzić po 24 h; poprzednie próbki z ludzikami-patyczakami (rolki/adhd) zastąpione tym stylem.

## Raport statusu na końcu każdej wiadomości (polecenie właściciela, 1.12.2026)
Pod każdą odpowiedzią dodaj sekcję „Raport”: (1) czy jutrzejszy dzień jest zaplanowany w Metricool (sprawdź getScheduledPosts, nie zgaduj), (2) lista rolek: godzina, tytuł, konto, sposób publikacji (auto / ręcznie z dźwiękiem), (3) „Do zrobienia przez Ciebie: …” albo „Nic nie musisz robić”. Cel: właściciel po wejściu w czat od razu widzi, czy wszystko jest gotowe.

## Narzędzia w repo (`tools/`)
- `anim.py`: silnik (1080×1920, 30 fps), ludziki `stickman()`, narrator `flat_boy()`, napisy słowo po słowie `word_pop()`, czasy słów przez faster-whisper (`words()`).
- `reels_2711.py`, `reels_2811.py`, `gs_reels.py`: przykłady rolek z lektorem (GS: drążek, bieg, telefon; Vinted: literówka, DAC7, ban, okazje, support).
- `night_vs.py`: nocny format VS dla Lepszego jutra (scenariusze w `SPECS`; `bx=275` trzyma dymki w bezpiecznej strefie; dźwięk powiadomienia przy zwrocie akcji). Przed publikacją: `python3 tools/safezone_check.py <spec>...` (napisy w x 60–900, y 300–1440).
- `vs_engine.py`, `vs_reels.py`: format VS z okrągłymi ludzikami.
- `mix_music.sh video music out [dB]`: podkład ściszany pod lektorem.
- Bezpieczna strefa TikToka: treść w x 60–860, y 300–1500 (albo przeskalowanie `scale=880:1564,pad=1080:1920:40:250`).

## Głosy ElevenLabs (eleven_v4)
- GłódSukcesu: Darek Gurdała `xFLqcJ7M9b2zxQKgPYfh`
- VintedTips: Kacper – Dynamic and Punchy `F5pq2Z4ErldyzbvE0mdZ`
- @vint3dziaarzz (głos właściciela, klony): Kapi `n8brXIwJdzNRN3aigVne` (aktualny), Kacper `hrO7XfzGEAFBRpujkQH2`.
  **Właściciel wybrał: Kapi na eleven_v4, bez przyspieszania** (jak w `rolki/3011/K1–K3`, `tools/reels_3011.py`). Multilingual v2 i wersja przyspieszona (`atempo`, `rolki/0112`) brzmiały jak robot, nie używać.
  Tekst do "wy/macie", bez "słuchaj".
- Lektor: ok. 400–500 kredytów na rolkę (2 wersje). Wideo AI / animacja ust: bardzo drogie (~1000 kredytów/s), nie używać bez zgody.

## Muzyka (własna, bez praw autorskich): `rolki/muzyka/`
- `phonk_glodsukcesu.mp3`: GłódSukcesu
- `bounce_vinted.mp3`: VintedTips
- `lofi_vs_1.mp3`, `lofi_vs_2.mp3`: formaty VS / Lepsze jutro

Popularne dźwięki z TikToka można dodać tylko ręcznie w aplikacji (Metricool `autoPublish:false` = powiadomienie).

## Główne konto: analiza 29.11 (108 filmów, 1.10–28.11, `research/main_history.csv`)
- **Godzina ma znaczenie:** filmy wrzucone **5:00–9:59** (czas PL) miały medianę **4 196** wyświetleń i 29% hitów ≥10 tys. (6/21). Filmy z 10:00–13:59: mediana 1 358, 0 hitów. Metricool pokazuje szczyt aktywności obserwujących o 10:00, 12:00 i 18:00. **Wrzucamy ok. 8:00–9:00, przed szczytem.**
- **Kilka filmów dziennie NIE obniżało wyświetleń:** przy 1 filmie dziennie mediana wynosiła 1 171, przy 2 filmach 1 808, przy 3 filmach 1 656. Drugi i trzeci film dnia nie radził sobie gorzej od pierwszego. Jedynie odstęp **< 3 h** wypadał nieco słabiej (1 402 wobec 1 752 przy 3–6 h), więc zachowujemy min. 3–4 h przerwy.
- 29.11: krótkie filmy o banie (12:30 i pon. 18:30) połączono w jeden (`rolki/glowne/ban_polaczony_3_kroki.mp4`, 25 s, bez obietnicy „odszkodowania”), opublikowany 08:41. „Lista pod odsprzedaż” (17:00) i oryginał „ban, co dalej” (pon. 18:30) zostały przestawione na **wersje robocze** w Metricool. Film o podatkach przeniesiony na **czw. 3.12, 08:30**.


## Lepsze jutro → LEKTURY I MATURA (od 30.11.2026)
**Dlaczego zmiana:** od 27.11 prawie każdy nocny VS miał ok. 700 wyświetleń i 3–8 polubień (<1%), obserwujący 48 → 49 w 3 dni; przetestowane 4 formaty (nocne VS, smutne slajdy, ADHD, czat „Tłumacz overthinkera”) i żaden nie przebił się na stałe. Lektury = duża grupa odbiorców (uczniowie), treść „do zapisania” (zapisy dają drugą falę), matury próbne w grudniu, matura w maju. Stare nocne VS / czaty przestawione w Metricool na wersje robocze (nic nie usunięte).

**Format:** `tools/lektury.py <nazwa>` (silnik `anim.py`): ludziki `stickman` odgrywają fabułę, postacie podpisane imionami, sceny przełączane po słowach lektora (znaczniki z faster-whisper, błędy transkrypcji poprawiane ręcznie w `rolki/lektury/<nazwa>_voice_words.json`), napisy słowo po słowie (x ≤ 860, y 1395). 30–45 s. Muzyka: `phonk_glodsukcesu.mp3` ściszana pod lektorem (`mix_music.sh`, −17 dB), potem loudnorm −15 LUFS. Lektor przyspieszany `atempo` do ≤ 45 s.
- **Głos (stały dla konta): Milan – Expressive, Friendly, Crisp, `Pi85ZJmCbQNBRhQJ2nsi`, eleven_v4** (ok. 730–860 kredytów na rolkę). Inny niż na GłódSukcesu i VintedTips.
- Hook w 1. sekundzie na ekranie i w głosie („Lalka w 40 sekund, zanim ktoś zapyta Cię na maturze”).
- Koniec: 1 rzecz na maturę (motyw/kontekst) + „Zapisz przed sprawdzianem” + „Obserwuj, jutro kolejna lektura”.

**Zasady treści:** prawda przede wszystkim (tylko fakty pewne, zgodne z lekturą; cytaty tylko krótkie i znane, w razie wątpliwości pomijamy); bez „linku w bio”, dopóki nie ma e-booka („Ściąga: lektury na maturę”); opis = pytanie do widza + `#matura #lektury #maturapolski #jezykpolski #szkoła #liceum`; `tiktokData.title` wymagany, `autoPublish: true`, `isAigc: false`; maks. 2 filmy dziennie, odstęp ≥ 4 h. Kolejność lektur: Lalka, Zbrodnia i kara, Wesele, Dziady cz. III, Pan Tadeusz, Ferdydurke, Przedwiośnie, Inny świat, Tango, Chłopi. (Listę na maturę 2027 trzeba jeszcze potwierdzić na stronie CKE: wyszukiwarka nie zwróciła oficjalnej listy 2027, a media piszą o nowej, okrojonej podstawie programowej.)

**Rolki:**
| Data | Godz. | Lektura | Hook | Plik |
|---|---|---|---|---|
| 30.11 | 20:00 | Lalka | „Lalka w 40 sekund, zanim ktoś zapyta Cię na maturze” | `rolki/lektury/LEK_lalka.mp4` |
| 1.12 | 15:30 | Zbrodnia i kara | „Zbrodnia i kara w 40 sekund” | `rolki/lektury/LEK_zbrodnia.mp4` |
| 1.12 | 20:00 | Wesele | „Wesele w 40 sekund, czyli jak stracić szansę przez czapkę” | `rolki/lektury/LEK_wesele.mp4` |

**Analiza:** po 24 h i 48 h: wyświetlenia, % obejrzeń do końca, udostępnienia, polubienia (i zapisy, jeśli dostępne). Lektura, która się wybije, dostaje serię „cz. 2” (postacie, motywy, cytaty).

**YouTube (od 30.11):** marka Metricool 8412339 nazywa się teraz „LekturyWminute” i ma podpięty kanał YouTube `UCDeITD1pGnTs-me-vbtBW0A`. Każdą rolkę z lekturą wrzucamy też na YT: (1) **Shorts = cała rolka 9:16** (`youtubeData.type: short`, tytuł z `#shorts`, `category: EDUCATION`, `madeForKids: false`), bo pełna historia trzyma widza lepiej niż urywek; (2) **film 16:9** (`rolki/yt_lektury/YT_<lektura>_16x9.mp4`: rolka w środku, po bokach tytuł i „na maturę”, 6 s planszy „Subskrybuj” na końcu) + miniatura 1280×720 (`videoThumbnailUrl`, pokazuje się tylko na zweryfikowanym kanale). 30.11: Lalka – film 21:00, Shorts 21:15. Powiązanie Shorts → film („Powiązany film”) ustawia się ręcznie w YouTube Studio.
- **Długi film YouTube = osobna wersja ok. 3 min** (`tools/lalka3.py`, własny lektor ok. 2:35, ok. 2 400 kredytów): pionowe sceny w środku 16:9, z lewej rozdział, z prawej „NOTATKA” do zapisania, na dole pasek rozdziałów; w opisie rozdziały (każdy ≥ 10 s, inaczej YouTube ich nie pokaże). 45-sekundowa wersja 16:9 okazała się za krótka i została przestawiona na wersję roboczą. 30.11: „Lalka w 3 minuty” 21:30 (YouTube), Shorts z rolki 21:15.

### Lektury w minutę: wyniki pierwszej rolki i poprawki (30.11, dane od właściciela)
- **„Lalka w 40 sekund” po 3 h:** 1 578 wyświetleń, **26 zapisów**, 19 udostępnień, +8 obserwujących; średni czas oglądania 8,5 s z 45,7 s, do końca ogląda 2,4%. Wniosek: temat i „zapisz” działają (zapisy ≈ 1,6% wyświetleń, wcześniej nocne VS ok. 0,1–0,3%), zawodzi budowa filmu: widz odpada po kilku sekundach.
- **Nazewnictwo:** konto nazywa się „Lektury w minutę”, więc w tytułach piszemy „X w minutę” (nie „w 40 sekund”, filmy mają ok. 45 s). Tytuły jutrzejszych rolek już zmienione.
- **Opis:** konkretny hook + zapis + pytanie, np. „Zbrodnia i kara w minutę 🪓 Zapisz przed sprawdzianem! Którą lekturę następną? 👇” + `#matura #lektury #maturapolski #jezykpolski #szkoła #liceum`.
- **Budowa rolki (nowe zasady):** 35–45 s; **pierwsze 2 s = najmocniejszy moment, bez wstępu i bez planszy z tytułem**; co 5–7 s coś nowego (zwrot akcji, ludzik pada, licznik, „i wtedy…”); koniec: 1 rzecz na maturę + „Zapisz przed sprawdzianem” + „Obserwuj, jutro cz. 2”.
- **Serie zamiast pojedynczej rolki:** „X w minutę” → „3 motywy z X na maturę” → „X: zakończenie wyjaśnione”.
- **Kolejka:** stare nocne VS, czaty i ADHD zostają jako wersje robocze (nic nie usuwamy). Rolki z 30.11 i 1.12 (Lalka, Zbrodnia i kara, Wesele) są jeszcze w starej budowie (z planszą tytułową na początku): to dane do porównania.
- **Porównanie po 48 h:** średni czas oglądania, % do końca, zapisy i udostępnienia dla Zbrodni i kary oraz Wesela vs Lalka (1 578 / 8,5 s / 2,4%); przypomnienie ustawione na 2.12 21:00 (jeśli Metricool zwraca null dla TKPO13/15, trzeba liczb z aplikacji).
- **YouTube:** film „Lalka w 3 minuty” opublikowany 30.11 21:30 z ostrzeżeniem „Could not upload video thumbnail” (miniaturę trzeba wgrać ręcznie w YouTube Studio, plik `rolki/yt_lektury/LALKA3_thumb.jpg`); Shorts z rolki opublikowany 21:15 (https://www.youtube.com/shorts/S3-4grV5je4), film 16:9 (https://www.youtube.com/watch?v=gX34QvpDsqg); do ręcznego powiązania w Studio: „Powiązany film”.

### VintedTips (@vintedtips8): wnioski z 30.11 i nowy lejek „Napisz SŁOWA”
- **Wynik:** „North Face za 76 zł z zagranicy” (29.11): ok. 71,5 tys. wyświetleń, ok. 4 tys. zapisów, +249 obserwujących, ale **sprzedaż 0 zł** (dane od właściciela). Zasięg i zapisy są, brakuje kroku od widza do rozmowy o poradniku.
- **Diagnoza:** zasięg i zapisy są, ale nikt nie zrobił następnego kroku (nikt nie napisał „SŁOWA”, sprzedaż 0 zł); CTA musi być w samym filmie, a nie w opisie.
- **Nowy lejek:** w opisie i na końcu lektora: „Napisz SŁOWA, a wyślę Ci listę 40 słów z różnych krajów 🫡 Zapisz, żeby nie zgubić!” (w nowych rolkach lektor: „Napisz SŁOWA, a wyślę Ci całą listę”, ekran końcowy „NAPISZ SŁOWA”). Zamiast „Zapisz te słowa! Obserwuj, jutro kolejny trik”. Opisy wszystkich 12 zaplanowanych postów (TikTok 1.12 ×3, YouTube Shorts 1–5.12 ×9) podmienione 30.11; same filmy sprzed tej zmiany mają jeszcze w lektorze „Obserwuj, jutro kolejny trik”. Sprzedaż poradników z listy w bio (linktr.ee/vintedTips) prowadzi właściciel w rozmowach; po 48 h zapytać go o liczbę komentarzy „SŁOWA” i sprzedaży.
- **Weryfikacja słów (30.11):** z piaskownicy nie da się odpytać Vinted (proxy blokuje vinted.lt, HTTP 403). „tapkutės” (lit. kapcie/klapki, w rolce opisane poprawnie jako „kapcie i klapki”) i „joped” (est. kurtki) są **tytułami prawdziwych zamówień właściciela** („Moteriškos tapkutės” 52,30 zł, „Bomberi joped” 89,73 zł), więc zostają. Zasada na przyszłość: do rolki bierzemy tylko słowa, które widać w tytule prawdziwego zamówienia (karty `rolki/zakupy/zam_XX.png`), a cena przy słowie = cena z tej karty.
- **Format „marka + kwota + słowa po obcemu”** (silnik `tools/reels_3011v.py`, rolki `reels_0112v.py`, `reels_0212v.py`): hook z kwotą z zamówienia w 1. sekundzie, 3–4 słowa z cenami, przegląd kart zamówień, na końcu „Napisz SŁOWA”. Kolejne: North Face cz. 3 (gotowe: `rolki/0212v/V15_north_face_cz3.mp4`), buty zimowe, kurtki narciarskie, Levi's. **Brakuje prawdziwych zamówień** na narciarskie, Levi's i zimowe buty (są tylko Moon boot 71,76 zł i kilka par butów): potrzebne zrzuty „Moje zamówienia → Kupione” z tych kategorii, inaczej nie wolno podawać kwot.
- **Harmonogram:** TikTok 13:00 / 18:30 / 21:30; YouTube Shorts 12:00 i 19:00 (max 2 dziennie, każdy po premierze na TikToku). Nie wrzucamy na YT filmów o banach, podatkach ani z niepotwierdzoną kwotą (np. literówka 260 zł: „kupiłem za 89, sprzedałem za 349” nie ma pokrycia w zrzutach).

**1.12 (Lektury w minutę): 3 rolki dziennie, wszystkie na TikTok + YouTube Shorts** (konto ma podpięte tylko te dwie platformy; Instagram nie jest podpięty). Plan na 1.12: 13:30 Pan Tadeusz (nowa budowa: zero planszy tytułowej, hak „Ksiądz Robak nie jest tym, za kogo się podaje”, nowa scena co 5–7 s; `tools/lektury.py pantadeusz`), 18:00 Zbrodnia i kara, 22:00 Wesele (przesunięte z 15:30 i 20:00, żeby odstępy wynosiły ≥ 4 h). Jutro cz. 2: motywy z Pana Tadeusza. Fakty w Panu Tadeuszu sprawdzone: Robak = Jacek Soplica, który zabił Stolnika Horeszkę; spór o zamek; zajazd; Robak ginie; Tadeusz i Zosia; epopeja narodowa.

### Wyniki po 24 h (1.12, 20:00; Metricool 8412339)
- **Lalka (30.11 20:00, TikTok):** 1 809 wyświetleń, 103 polubienia, 0 komentarzy, 26 udostępnień wg Metricool (właściciel podawał po 3 h: 19 udostępnień i 26 zapisów, więc liczby „udostępnień/zapisów” z Metricool i z aplikacji trzeba porównywać ostrożnie). Obserwujący: 48 (27.11) → 49 → 49 → **57 (30.11)**, czyli +8 w dniu pierwszej rolki z lekturą. **Do końca i średni czas oglądania: Metricool nadal zwraca null** (TKPO13/15), potrzebne liczby z aplikacji.
- **Baza starych nocnych VS (poprzedni tydzień):** ok. 700 wyświetleń i 3–11 polubień, 0 komentarzy; Lalka ma ok. 2,6× więcej wyświetleń i kilkanaście razy więcej polubień. Temat lektur działa; problem to retencja (2,4% do końca, średnio 8,5 s) i brak komentarzy.
- **Zbrodnia i kara (1.12 15:30 → przesunięta na 18:00) i Pan Tadeusz (1.12 13:30):** opublikowane na TikToku i YouTube Shorts, ale w Metricool jeszcze bez statystyk (opóźnienie danych). Wesele (22:00) jeszcze nie wyszło. Porównanie z Lalką dopiero po 48 h (przypomnienie 2.12 21:00).
- W linkach publikacji konto widnieje jako **@lekturywminute** (po zmianie nazwy); profil w Metricool nazywa się „LekturyWminute”.

### Lektury w minutę: wnioski z 1.12 i plan na 2.12 (dane od właściciela)
- **Lalka** po ok. 1,5 doby: 3 017 wyświetleń, 65 udostępnień, +23 obserwujących (konto 57 → 77). **Pan Tadeusz** (hook-tajemnica „Ksiądz Robak nie jest tym, za kogo się podaje 😮”): średni czas oglądania 9,7 s. **Zbrodnia i kara** („w minutę” jako hook): tylko 4,6 s i 0,9% do końca. Wniosek: **hook = tajemnica/zwrot akcji z lektury, nie „X w minutę”**; „X w minutę” zostaje tylko jako nazwa konta, nie hook.
- **Zasady budowy:** 35–45 s; pierwsze 2 s najmocniejsze (tajemnica, bez planszy tytułowej); co 5–7 s nowy element (zwrot, ludzik pada, licznik); koniec: 1 rzecz na maturę + „Zapisz przed sprawdzianem”. **Seria na lekturę:** fabuła z hookiem-tajemnicą → „3 motywy na maturę” → „zakończenie wyjaśnione”.
- **2.12:** 15:30 **Pan Tadeusz cz. 2: 3 motywy** (hak: „Za czym tęsknił Mickiewicz?”; motywy: ojczyzna, zgoda, wina i pokuta; `lektury.py pantadeusz2`); 20:00 **Antygona** (hak: „Antygona wiedziała, że zginie. I zrobiła to”; kluczowe fakty: Kreon zakazuje pochować Polinika, Ismena odmawia, Antygona sypie ziemię na ciało brata, zamurowanie w grocie, Hajmon, Tejrezjasz, Eurydyka; na maturę: prawo boskie vs prawo państwa; `lektury.py antygona`). Temat samobójstwa w Antygonie: sceny bez drastyki, w opisie „116 123”. Obie na TikTok + YouTube Shorts. Następnie: „Pan Tadeusz: zakończenie wyjaśnione” i „Antygona: motywy”.
- **Porównanie po 48 h:** średni czas oglądania i % do końca nowych rolek vs Pan Tadeusz (9,7 s); przypomnienie 2.12 21:00.

### VintedTips: zasady sprzedażowe i wnioski z 1.12 (obowiązują od 2.12)
- **VintedTips to osobna marka.** Nigdy nie wspominamy, nie oznaczamy i nie kierujemy do konta @vint3dziaarzz ani jego produktów (ani w filmie, ani w opisie, ani w komentarzach). Marki i lejki sprzedażowe się nie łączą.
- **Dane (1.12):** North Face „76 zł z zagranicy” ma 86,8 tys. wyświetleń, 4 931 zapisów i +316 obserwujących, a sprzedaż 0 zł i nikt nie napisał „SŁOWA”. Konto ma 578 obserwujących, więc **link w bio prawdopodobnie nie jest klikalny** (TikTok daje klikalny link zwykle od 1 000): w filmach nie odsyłamy do „linku w bio” ani „poradnika w bio”. Kolejne rolki „po obcemu” miały 826 → 580 → 179 wyświetleń: format się przejada.
- **CTA w filmie, nie w opisie:** lektor na końcu mówi „Napisz SŁOWA, a wyślę Ci całą listę”, na ekranie plansza „NAPISZ SŁOWA”. **Co druga rolka** kończy się zamiast tego: „Obserwuj, przy tysiącu obserwujących wrzucam pełną listę dwustu słów” (plansza z paskiem celu 1 000). Cel: **1 000 obserwujących** (klikalny link w bio).
- **Limit i różnorodność:** na TikToku max 3 rolki dziennie. Format „marka + kwota + słowa po obcemu” **najwyżej raz dziennie**; pozostałe sloty: warianty zapisu marek i literówki (hit „literówka” ok. 16–20 tys.), ukryte filtry, sprawdzanie oryginału, negocjacje, triki z rozmiarami (dziecięce/junior). Kwoty tylko z prawdziwych zamówień właściciela (`rolki/zakupy/zam_XX.png`), słowa tylko z tytułów tych zamówień.
- **Montaż (po analizie):** hook „Kupiłem X za Y” w 2 s, bez „Część N”; 17–20 s; jedna karta-dowód na słowo w momencie słowa; CTA od ok. 16 s. Silniki: `tools/reels_0212n.py` (beaty), `tools/reels_0212p.py` (końcówki CTA).
- **2.12:** North Face cz. 3 (13:00) przestawiony na wersję roboczą (zbyt podobny do już opublikowanych); zostają 3 rolki: 16:00 dziecięce/junior, 19:00 Ralph Lauren z Finlandii (koniec: cel 1 000), 22:00 skrót tnf. YouTube Shorts 2.12: 12:00 puchowa bez marki (koniec: „Napisz SŁOWA”), 19:00 Peak Performance (koniec: cel 1 000).

## GłódSukcesu: wnioski 1.12 i nowe zasady (kierunek „prokrastynacja / rozproszenie")
- Dane 1.12: prokrastynacja 705 i 714 wyśw. (wieczorny 361); motywacyjne rywalizacje schody 235, lina 265. Kierunek lepszy, ale nadal <1000. 166 obserwujących. Link w bio nieklikalny: sprzedaż tylko przez wiadomości.
- 2.12: zostaje tylko deska (21:00). Podium i morsowanie to wersje robocze (draft). Nowe: 14:00 „dwie" (zasada 2 minut), 17:30 „godzina" (zamień „zaraz" na plan).
- Zasady: każda nowa rolka = jeden praktyczny trik + słowo-klucz w głosie i na planszy: „Napisz START, a wyślę Ci plan na 7 dni bez odkładania". Zawsze „to nie diagnoza", bez obietnic leczenia. isAigc false.
- Produkt: produkty/Plan_7_dni_bez_odkladania.pdf (generuje tools/plan7.py), gotowa odpowiedź: produkty/odpowiedz_na_START.txt. Odpowiedzi na START wysyła człowiek ręcznie (komentarz/DM).
- Do zrobienia ok. 4.12 18:30 (48 h): porównać wyświetlenia, komentarze „START" i obserwujących nowych rolek vs motywacyjne; dopisać wnioski tutaj.

## Test dźwięku, wynik wersji A (2.12, 48 h; Windsor, dane z cache)
- A = SCHODY z phonkiem (30.11, 26,6 s): 235 wyśw., średni czas oglądania 7,38 s (28% długości), obejrzane do końca 4,89%, 13 polubień, 1 komentarz, 0 nowych obserwujących. Powtórek brak (średni czas znacznie poniżej długości).
- B (sam głos + dźwięk dodany ręcznie 30.11 ok. 18:00): w danych Windsor NIE ma takiego filmu (z 30.11 są tylko schody 10:08 i lina 14:05). Wersja B albo nie została opublikowana, albo nie trafiła jeszcze do danych, więc porównania A/B nie da się rozstrzygnąć. Nie wyciągać wniosków o dźwięku.
- Kontekst: lina (30.11) 268 wyśw., 9,81 s, 7,84% do końca. Nowe filmy o rozproszeniu 1.12: 650–720 wyśw., 8,5–10,4 s, 8–13% do końca. Najlepsze na koncie wciąż to rywalizacja 29.11 (2408 wyśw., 15,4 s, 28,8% do końca).
- Uwaga: Windsor zwraca dane z cache (bez odświeżania), liczby mogą być niższe od TikToka.

## Test dźwięku A/B: wniosek (2.12 wieczór, Windsor, dane z cache)
- Wersji B (schody, sam głos + popularny dźwięk dodany ręcznie 30.11 ok. 18:00) nadal NIE MA w danych Windsor. Z 30.11 widać tylko schody z phonkiem (10:08) i linę (14:05). Najpewniej publikacja ręczna nie doszła do skutku albo poszła na inne konto. Bez B nie da się porównać średniego czasu, obejrzeń do końca, powtórek ani udostępnień.
- Decyzja: test dźwięku NIEROZSTRZYGNIĘTY, brak podstaw do zmiany dźwięku. Wynik A: 235 wyśw., 7,38 s, 4,89% do końca, 0 udostępnień, brak powtórek. Zostaje dotychczasowy dźwięk (lofi pod lektorem w nowych rolkach). Test powtórzyć tylko jeśli B zostanie faktycznie opublikowana, z tą samą porą dnia.
- Pierwsze dane rolek START z 2.12 (jeszcze bardzo wczesne, <6 h): „dwie" (13:05) 683 wyśw., 7,43 s, 5,4% do końca, 1 nowy obserwujący, 0 komentarzy. „godzina" (16:31) 278 wyśw., 15,59 s (58% długości), 5,1% do końca, 1 komentarz. Pełne porównanie dopiero 4.12 po 48 h.

### Wyniki po 48 h (2.12, 20:00; Metricool 8412339, dane TikTok)
| Rolka | Wyśw. | Polubienia | Komentarze | Udostępn. |
|---|---|---|---|---|
| Lalka (30.11 20:00) | 3 189 | 173 | 0 | 72 |
| Pan Tadeusz, hook Robak (1.12 13:30) | 883 | 42 | 1 | 3 |
| Zbrodnia i kara (1.12 18:00) | 810 | 46 | 0 | 10 |
| Wesele (1.12 22:00) | 739 | 79 | 0 | 8 |
| Nocne VS (30.11, telefon / ruch) | 703 / 720 | 9 / 11 | 0 | 0 / 1 |
- **Obserwujący:** 49 (29.11) → 57 (30.11, +8) → 92 (1.12, +35).
- **Średni czas oglądania i % do końca: Metricool nadal zwraca null (TKPO13/15)**, więc porównanie z Panem Tadeuszem (9,7 s) nie jest możliwe z tego narzędzia. Rolki z 2.12 (Pan Tadeusz cz. 2 15:30, Antygona 20:00) są opublikowane na TikToku i YT Shorts, ale statystyk jeszcze nie ma (opóźnienie danych). **Potrzebne liczby z aplikacji TikTok** (średni czas, % do końca, zapisy) dla: Lalka, Pan Tadeusz, Zbrodnia i kara, Wesele, Pan Tadeusz cz. 2, Antygona.
- **Wnioski (z danych, które mamy):** (1) Lalka jest wyjątkiem (ok. 3,2 tys.), trzy kolejne lektury mają 0,7–0,9 tys., czyli nadal ok. 4× więcej niż nocne VS (ok. 0,7 tys. przy 9–11 polubieniach), ale **bez jednoznacznego efektu zmiany hooka**: Pan Tadeusz z hookiem-tajemnicą ma najmniej wyświetleń z tej trójki. (2) Wesele ma najwięcej polubień (79 przy 739 wyśw. ≈ 10,7%), najwyższy stosunek: warto sprawdzić, co w nim działa (czapka, róg?). (3) Zbrodnia i kara ma najwięcej udostępnień z trzech (10). (4) Obserwujący rosną najmocniej w dniu pierwszej doby publikacji kilku rolek (1.12: +35). (5) Komentarzy prawie nie ma: pytanie „Którą lekturę następną?” ich nie wywołuje; zamienić na konkretne („Robak czy Jacek? Napisz 1 lub 2”).
- **Kolejna rolka z serii „cz. 2/3”:** na razie Wesele (najwyższe polubienia) i Lalka (najwyższe zasięgi); decyzja po liczbach z aplikacji.

### VintedTips: wynik nowego montażu i plan 3.12 (dane z 2.12 wieczorem)
- **Krótszy montaż działa na retencji:** rolki 18–20 s z kartą-dowodem na słowo mają **9% obejrzeń do końca** (Ralph Lauren Finlandia 9,1%, dziecięce 9,0%) wobec 1,5–3% przy 23–26 s. Zasięg po kilku godzinach nadal niski (525 i 753 wyśw.), a obserwujący 0: sam montaż nie wystarcza, potrzebny jest hook/temat o sile hitu (hit North Face: ok. 100 tys. wyśw., +385 obserwujących).
- **3.12:** nowe formaty (ranking „5 tanich zakupów” z prawdziwych zamówień; „kolor i rozmiar po obcemu”: sort, gröna, strl). TikTok 12:00 i 18:00, YouTube Shorts 13:00 i 19:00. Starsze shorty Botki i Bomber przesunięte na 8.12 (12:00, 19:00): **przed 8.12 poprawić**: stare zakończenie „Obserwuj, jutro kolejny trik”, a Bomber ma planszę „poradnik w bio / linktr.ee”.
- Pliki: `rolki/0312/`, silnik `tools/reels_0312.py`.

## Styl ilustrowany: wyniki 3 rolek z 1.12 (sprawdzone 2.12 wieczór, Windsor, dane z cache)
| rolka | wyśw. | śr. czas | % długości | do końca | komentarze | nowi obs. |
|---|---|---|---|---|---|---|
| „zaraz" (12:45, 35,2 s) | 721 | 10,35 s | 29% | 8,1% | 0 | 3 |
| „termin" (16:30, 31,5 s) | 713 | 8,51 s | 27% | 8,9% | 0 | 0 |
| „pokój" (20:30, 31,1 s) | 676 | 10,07 s | 32% | 13,1% | 0 | 0 |
- Porównanie: hity w danych to drążek 27.11 (4481 wyśw., 12,9 s = 55% długości, 33% do końca, 11 udostępnień) i „Czterech ludzi, jeden cel" 29.11 (2414 wyśw., 15,4 s = 56%, 28,8% do końca, 4 udostępnienia, 3 komentarze). Klapy to schody 236 i lina 273 (7,4 s i 9,8 s, 4,9% i 7,7% do końca). Liczby hitów z zadania (6742/4435/2381) nie zgadzają się z Windsor (cache), więc trzymam się tego, co widać w danych.
- Wniosek 1: ilustrowany styl daje stabilnie ~680–720 wyśw. (2,5–3x więcej niż klapy), ale nie przebija hitów. Wszystkie trzy utknęły w tym samym pułapie, co sugeruje ograniczenie dystrybucji konta (166 obserwujących), a nie temat.
- Wniosek 2: oglądalność w % długości (27–32%) jest o połowę niższa niż w hitach (55%). Rolki są za długie (31–35 s). Hity miały 23–27 s i licznik/stawkę. Skracać do ok. 20–25 s.
- Wniosek 3: „pokój" (krótki, jedno pytanie, bez triku) ma najlepsze obejrzenia do końca (13,1%). Wniosek: prostota i jedno relatable pytanie lepiej trzymają niż rozbudowane triki.
- Wniosek 4: 0 komentarzy pod wszystkimi trzema. Pytanie na końcu nie generuje komentarzy. Sprawdza się to w rolkach START (1 komentarz pod „godzina").
- Ostatnie rolki 2.12: „dwie" 683 wyśw. (7,4 s, 5,4% do końca), „godzina" 674 wyśw. (10,5 s, 3,9% do końca, 1 komentarz), deska 308 wyśw. po ok. 30 min (19,7% do końca, wczesny odczyt).

### Lektury w minutę: 3.12 (cz. 2 serii)
- 19:00 **Lalka cz. 2: 3 motywy** (hak: „Dlaczego Lalka tak się nazywa?”; motywy: miłość bez wzajemności, klasy, idealizm; tytuł: Izabela jak lalka, proces o lalkę, ludzie grają role), 22:30 **Antygona cz. 2: 3 motywy** (hak: „Kto w Antygonie naprawdę przegrywa?”; prawo boskie vs państwa, hybris Kreona, rodzina i lojalność). Obie na TikTok + YouTube Shorts, ok. 42 s, nowa scena co 4–7 s (`lektury.py lalka2`, `lektury.py antygona2`). Pytanie na końcu opisu konkretne („1, 2 czy 3?”, „Kreon czy Antygona?”), żeby wywołać komentarze. Odstęp tylko 3,5 h (zamówienie zrobione w ciągu dnia). Jutro (cz. 3): zakończenie wyjaśnione dla obu (kolejne po Panu Tadeuszu).

### GłódSukcesu: plan 3-4.12 (START, jeden trik na rolkę, ~22 s)
- 3.12: 19:30 „telefon" (telefon do drugiego pokoju na 25 min), 21:30 „kroki" (zadanie na 3 części po 10 min). 4.12: 17:30 „nagroda" (20 min pracy, potem kawa), 20:30 „swiadek" (sztuczny termin). Wszystkie auto, isAigc false, CTA „Napisz START", „to nie diagnoza".
- Skrócone do ok. 22 s (wniosek z analizy: hity miały 23–27 s). Kod: tools/reels_ilustr2.py, pliki rolki/ilustr/{telefon,kroki,nagroda,swiadek}_final.mp4. Deska z 2.12 i deska/podium/morsowanie bez zmian (podium i mors w draftach).

### VintedTips: diagnoza „rolki nie przebijają 1 000 wyświetleń” i montaż v2 (3.12)
- **Retencja (Windsor, `video_view_retention_*`):** hit North Face 76 zł trzymał 62% widzów po 2 s, 53% po 3 s, 44% po 5 s. Rolki z 30.11–3.12: 43–53% po 2 s, 32–45% po 3 s, 22–34% po 5 s. Każda dostaje ok. 800–1 000 wyświetleń (pierwsza paczka „Dla Ciebie”, ok. 98% ruchu) i nie idzie dalej: **przegrywamy pierwsze 2–3 sekundy**.
- **Błędy montażu (pierwsza klatka):** (1) cały film był pomniejszany do 880 px z czarną ramką (`scale=880:1564,pad=...`), wyglądał jak mały slajd; (2) produkt był miniaturą wielkości paznokcia; (3) rysunkowy narrator zajmował ok. 35% ekranu; (4) dużo pustego tła; (5) w lektorze zdania-wypełniacze przed konkretem.
- **Montaż v2 (`tools/reels_v2.py`, od 4.12):** pełny ekran 1080×1920 **bez** pomniejszania (treść w strefie bezpiecznej x 70–960, y 200–1450), duże zdjęcie produktu wycięte z karty zamówienia (`rolki/zakupy/zam_XX.png`, wycinek 48–192 × 47–205, powiększenie + wyostrzenie) z powolnym najazdem, cena-naklejka, nagłówek marka+cena w 1. klatce, karta zamówienia pod zdjęciem jako dowód, pasek postępu u góry, bez narratora, nowe zdjęcie co 2–4 s, ≤ 18 s. Wypełniacze wycinamy z lektora po znacznikach czasu słów (ElevenLabs podaje je w odpowiedzi; zapisujemy jako `*_words.json`). Muzyka bez zmian (`mix_music.sh`), **bez** kroku z ramką.
- **Kwoty:** zaokrąglamy poprawnie (115,70 zł = 116 zł, nie 115). Wcześniejsza rolka „tnf” podała 115 zł.
- **4.12 (pierwszy test v2):** TikTok 12:30 ranking North Face (62/87/211 zł, koniec: cel 1 000), 17:00 warianty zapisu marek (PeakPerformance/polo/tnf, koniec: Napisz SŁOWA), 20:30 „Którą bierzesz? 1, 2, 3” (koniec: „Napisz 1, 2 albo 3”). YouTube Shorts: 4.12 13:30 i 19:00, 5.12 12:00. Starsze shorty (okazje, oryginał, negocjacje) przesunięte na 9.12 12:00, 9.12 19:00 i 10.12 12:00.
- **Ocena po 24–48 h:** retencja po 2 s ≥ 60% i po 3 s ≥ 50% = poprawka działa; wtedy przerabiamy też starsze shorty w kolejce na v2.

## 3.12.2026 (wieczór) – zakończenia + filmy YT 2 min
- Nowe rolki (seria „zakończenie wyjaśnione”, hak = pytanie/tajemnica, 32–42 s): `LEK_lalkakoniec`, `LEK_antygonakoniec`, `LEK_pantadeuszkoniec` (generator: tools/lektury.py, funkcje `*koniec`; głos Milan eleven_v4, słowa z timestampów ElevenLabs).
- Plan 4.12 (TikTok + YT Shorts): 13:30 Lalka-zakończenie, 18:00 Antygona-zakończenie, 22:30 Pan Tadeusz-zakończenie. Opisy: hak + „Zapisz przed sprawdzianem” + pytanie + hashtagi; Lalka i Antygona z dopiskiem 116 123.
- Filmy YouTube 16:9 (tools/yt_film.py: sklejka fabuła + motywy + zakończenie, panel rozdziałów/notatki, pasek postępu, outro 6 s, miniatura 1280×720): `YT_antygona2min` (3.12, 20:45) i `YT_pantadeusz2min` (4.12, 15:45), rozdziały 0:00 / 0:45 / 1:27 w opisie, videoThumbnailUrl ustawiony (może nie zadziałać, jeśli kanał niezweryfikowany).
- Do sprawdzenia po 24/48 h: wyświetlenia zakończeń vs fabuła/motywy; czy film 2 min przyciąga subskrypcje.

## Diagnoza „odgrzewane kotlety” i nowe formaty (3.12 wieczór)
**Dane TikTok (Windsor, rolki VintedTips od 28.11):**
- Hity: North Face za 76 zł z zagranicy (29.11) **103,6 tys.** wyśw., +397 obs.; literówka 260 zł (28.11) **26,9 tys.**, +61 obs.
- Średnie 2–4 tys.: blokady/portfel (temat zakazany od 29.11), DAC7, „2 zdjęcia przy wysyłce” (sprzedający, 2,4 tys., 18% do końca), „okazje znikają w 3 minuty” (2,1 tys.).
- Od 30.11 **11 rolek z rzędu w tym samym schemacie** „Kupiłem marka za X zł + słowa po obcemu” (NF cz.2, RL, Peak, botki, bomber, tnf, dziecięca, RL Finlandia, sort, torebka): **646–1 033 wyśw.**, 0–8 obs., niezależnie od montażu (v1, v2, 18–25 s).
**Wniosek:** to nie montaż, tylko temat. Ten sam pomysł powtórzony 11 razy: widzowie już go znają (nie zatrzymują się), a TikTok nie wypuszcza go poza pierwszą paczkę. Hity były „nowym odkryciem” (pierwszy raz słowa po obcemu, pierwszy raz literówka).
**Zmiany (od 4.12):**
1. Format „słowa po obcemu” wstrzymany co najmniej na tydzień (wraca najwyżej 1×/tydz., z nową kategorią).
2. Każdy dzień = 3 różne formaty: interaktywny („Zgadnij cenę” z odliczaniem 3-2-1 i odsłoną na prawdziwym zamówieniu: komentarze + oglądanie do końca), bezpieczeństwo kupującego (oszuści, czerwone flagi), poradnik dla sprzedających / rozmiary / literówki.
3. Kolejne rolki z jednego zamówienia nie częściej niż co 7 dni.
4. Silnik `tools/reels_0412n.py` (n1–n6), rolki w `rolki/0412n/`.
5. Plan: 4.12 N1 zgadnij sweter (12:30), N2 oszuści (17:00), N3 ogłoszenie (20:30); 5.12 N4 zgadnij kurtka, N6 literówki, N5 rozmiar. YouTube Shorts po 2 dziennie (13:30, 19:00). Stare rolki V21–V23 i NF cz.3 przeniesione do wersji roboczych (nie usunięte).
**Kryterium oceny (6.12):** ≥ 2 tys. wyśw. średnio na rolkę i komentarze pod „Zgadnij cenę”; jeśli zgadywanie zadziała, robić je 1×/dzień.
- 3.12 wieczór, POPRAWKA (uwaga właściciela): filmy YT mają być na PEŁNY EKRAN 16:9, nie pionowa rolka z czarnymi pasami. yt_film.py: scena z ludzikami 1080×1080 z lewej (wycinek y 260–1340 rolki, bez skalowania), prawa kolumna: tytuł, rozdział, notatka, napisy w żółtej ramce. Miniatury tylko z tools/yt_miniatura.py (styl Lalki: postacie, hak, kolor; „sam tekst na ciemnym tle” = nikt nie klika).
- Antygona 2 min: stara wersja (pasy) wyszła 20:45; poprawiona zaplanowana 3.12 21:30 – starą właściciel usuwa w YT Studio. Pan Tadeusz 2 min (4.12 15:45) podmieniony na wersję pełnoekranową.

## GłódSukcesu: DIAGNOZA z krzywych retencji (3.12) i nowy format „Rozproszony mózg ma jedno zadanie"
- Każdy film dostaje ten sam pułap ok. 680–740 wyśw. (pierwsza pula testowa TikToka) i jej nie przechodzi. Temat nie zmienia pułapu, decyduje retencja.
- Hity (drążek 27.11, cel 29.11) i deska 2.12: po 5 s zostaje 50–59%, krzywa potem płaska, na końcu 20–23% (wynik nieznany do końca). Ilustrowane porady: po 5 s zostaje 35–38%, potem ciągły spadek, na końcu 4–9%.
- Zapowiedź sprzedażowa w głosie zabija końcówkę: „telefon" 14% w 16. s → 3% w 20. s; to samo w rolkach „link w bio" 28.11 (19% → 3%). Rolki START mają przez to 2–5% obejrzeń do końca (gorzej niż ADHD z 1.12: 8–13%).
- Hook „Dlaczego…?/Chcesz…?" + porada traci widza w sekundach 3–8 (koniec hooka, początek wykładu). Najlepszy start z ilustrowanych miał „pokój" (konkretna sytuacja + ruch, 60% po 3 s).
- NOWY FORMAT: relatable ADHD jako historyjka z licznikiem i puentą na końcu (ZACZĘTE/SKOŃCZONE, KARTY/POGODA, PLAN 5 min/MINĘŁO), 15–18 s, bez porad i bez sprzedaży w głosie. START tylko jako mała plakietka na ostatniej planszy; pytanie o liczbę w komentarzu. Kod: tools/reels_ilustr3.py.
- Plan: 3.12 21:30 „pranie" (zamiast „kroki" → draft); 4.12 17:30 „karty", 20:30 „minuty" (zamiast „nagroda", „swiadek" → drafty). Miara sukcesu: ≥50% po 5 s i ≥15% do końca.

### 3.12 wieczór: plan 5–8.12, filmy YT, algorytm
- Nowe rolki: Dziady 1–2, Zbrodnia 2–3, Wesele 2–3, Przedwiośnie 1–3 (tools/lektury.py; teksty w tools/teksty_lektury.py; czasy słów: tools/align_words.py).
- Filmy YT pełny ekran 16:9: YT_zbrodnia2min (5.12), YT_wesele2min (6.12), YT_lalka_3min_full (7.12, nowa miniatura lalka3min_miniatura.jpg), YT_przedwiosnie2min (8.12). Wszystkie o 16:30, miniatury z tools/yt_miniatura.py.
- Tytuły YT pod wyszukiwanie: „<Lektura> – streszczenie w 2 minuty | fabuła, motywy, zakończenie | matura” (ludzie szukają „streszczenie”, „opracowanie”), rozdziały w opisie.
- Algorytm YT (research 3.12): Shorts i długie filmy mają osobne rekomendacje; długie rankują po CTR miniatury × średnim czasie oglądania (retencja < 40% = słabo). Rytm: 1 długi film dziennie/kilka w tygodniu o stałej porze + Shorts codziennie. Pora: popołudnie 15–18 (uczniowie po szkole), najlepiej sprawdzić w YT Studio „Kiedy widzowie są na YouTube”.
- Głosy na zapas (kredyty ElevenLabs kończą się ~6.12): Makbet 1–3, Dżuma 1–3, Kordian 1–3, Chłopi 1–3 (rolki/lektury/*_voice.mp3 + _words.json); sceny do napisania.

## Format „WYŚCIG / OBSTAW” (4.12), próba przebicia 1000 wyświetleń
- Powód: ilustrowane porady stoją na ok. 680–740 wyśw. i 4–9% obejrzeń do końca. Hity (drążek, cel, deska) miały zakład, numery, licznik i wynik nieznany do końca.
- Nowy format łączy mechanikę hitów z tematem rozproszonego mózgu: ciemne tło, 4 tory, 4 typy ludzi, dymki z wymówkami, licznik (dni / godzina), phonk na pełnej głośności w środku, lektor tylko na start i na wynik. Zero sprzedaży w filmie, pytanie do komentarzy na końcu, „to nie diagnoza” w opisie.
- Rolki: „mozgi” (4 mózgi, 1 zadanie, 7 dni; wygrywa Rozproszony minutę przed terminem; „Który to ty?”, 22,7 s) i „wyjscie” (Kto pierwszy wyjdzie z domu; Rozproszony 3 razy wraca, wygrywa Drzemka; „Po co wracasz?”, 24,1 s).
- Kod: tools/reels_wyscig.py, pliki rolki/wyscig/. Plan 4.12: 17:30 mozgi, 20:30 wyjscie; „karty” i „minuty” do wersji roboczych.
- Do sprawdzenia po 24 h: wyświetlenia > 1000?, % po 5 s (cel ≥ 50%), % do końca (cel ≥ 20%), komentarze z numerem.
- **Instagram @lekturywminute_ (od 3.12 22:40):** osobne posty tylko na IG (Reels, showReelOnFeed, isAiGenerated false), nadrabianie zaległych rolek po kolei seriami: 3 dziennie 11:00 / 15:30 / 20:00 (odstęp 4,5 h, inne godziny niż TikTok). Plan: 3.12 Lalka; 4.12 Lalka 2, Lalka koniec, Antygona; 5.12 Antygona 2, koniec, Pan Tadeusz; 6.12 PT 2, PT koniec, Zbrodnia; 7.12 Zbrodnia 2, 3, Wesele; 8.12 Wesele 2, 3, Dziady; 9.12 Dziady 2, Przedwiośnie 1, 2; 10.12 Przedwiośnie 3 (15:30). Od 10.12 IG dogania TikTok: nowe rolki planować od razu na tiktok + youtube + instagram.

## Kontrola „Licznik / Obstaw” z 2.12 (odczyt 3.12 ok. 22:30)
- Z trzech rolek wyszła tylko deska (2.12 21:00); podium i morsowanie zostały w wersjach roboczych, więc nie ma ich wyników.
- Deska: 736 wyśw., śr. 12,7 s, 25,8% do końca, 14 polubień, 1 komentarz, +1 obserwujący.
- Ilustrowane 1.12 (pokój, termin, zaraz): 685 / 713 / 725 wyśw., śr. 8,5–10,3 s, 8–13% do końca, 18–39 polubień, 0 komentarzy.
- Wniosek: zasięg ten sam (ok. 680–740, pula startowa), ale deska trzyma widza 2–3 razy lepiej do końca. Ilustrowane zbierają więcej polubień. Sama retencja deski nie wystarczyła do wyjścia z puli, więc format wyścigu z 4.12 jest testem, nie pewniakiem.
- Wczesne odczyty 3.12: telefon 206 wyśw. (5,1% do końca), pranie 88 wyśw. po ok. 1 h (14,9% do końca).
- **3.12 23:05:** IG rozłączył się przy podpinaniu FB (post 22:40 = ERROR, zostawiony). Po ponownym połączeniu marka LekturyWminute ma też **stronę Facebook** (id 1556737074180174). Lalka wyszła 23:05 na IG + FB (facebookData type REEL + title). Wszystkie 19 zaplanowanych postów IG (4–10.12) mają dopisany Facebook (Reels). Nowe rolki: tiktok + youtube + instagram + facebook.


## Rolki START po 48 h (odczyt 4.12 18:30)
- „dwie” (2.12 14:00): 686 wyśw., śr. 7,5 s, 5,4% do końca, 34 polubienia, 0 komentarzy, +1 obserwujący.
- „godzina” (2.12 17:30): 681 wyśw., śr. 10,3 s, 3,9% do końca, 19 polubień, 1 komentarz, +1 obserwujący.
- Deska (2.12 21:00) dla porównania: 738 wyśw., śr. 12,9 s, 26,0% do końca, 14 polubień, 1 komentarz, +1 obserwujący. Starsze motywacyjne: schody 235, lina 265.
- Komentarze START: najwyżej 1 (treści komentarzy Windsor nie pokazuje, do sprawdzenia ręcznie). Wezwanie „napisz START” nie działa: 2 rolki, 1367 wyświetleń, 1 komentarz, a końcówkę ogląda 4–5%.
- Wniosek: koniec z „napisz START” w lektorze i w opisie. Zostaje pytanie do komentarzy bez sprzedaży. Rolki START „nagroda” i „świadek” zostają w wersjach roboczych.
- Niepokojące: rolki z 3.12 stanęły dużo niżej niż zwykle: telefon 212 wyśw. (4,8% do końca), pranie 202 wyśw. (18,6% do końca) po ok. dobie. Pula startowa spadła z ok. 700 do ok. 200.
- Pierwszy odczyt wyścigu: „4 mózgi” po ok. 1 h: 229 wyśw., śr. 10,5 s, 16,4% do końca, 10 polubień, +2 obserwujących. Start szybszy niż pranie (88 po 1 h), ale za wcześnie na ocenę.

## Wyścig po pierwszej nocy (odczyt 5.12 10:00) i plan 5.12
- „4 mózgi” (4.12 17:30): 257 wyśw., śr. 12,2 s, 18,0% do końca, 11 polubień, 0 komentarzy, +2 obserwujących.
- „Kto pierwszy wyjdzie z domu” (4.12 20:30): 283 wyśw., śr. 15,8 s, 24,2% do końca, 8 polubień, 1 komentarz.
- Dla porównania z 3.12: telefon 213 wyśw. (4,8% do końca), pranie 215 wyśw. (18,0%).
- Wniosek: wyścig trzyma widza najlepiej z ostatnich rolek (śr. 12–16 s, 18–24% do końca) i ma trochę więcej wyświetleń, ale do 1000 daleko. Problem jest na poziomie konta: pula startowa spadła z ok. 700 (1–2.12) do ok. 200–280 (3–4.12), niezależnie od stylu.
- Plan 5.12: 17:30 „sen” (Kto pierwszy zaśnie? wygrywa Serial, Rozproszonego budzą myśli; „Co nie daje ci spać?”), 20:30 „pokoj” (Kto pierwszy posprząta? wygrywa „Do szafy”; „Który numer to ty?”). Bez START.
- Jeśli po 5.12 wyścig dalej stoi na 200–300, zmiana samego stylu nie wystarczy: do rozważenia 1 rolka dziennie zamiast 2–3 i przerwa od tematów, które TikTok już ocenił słabo.

## Wyścig po 24 h (odczyt 5.12 ok. 18:00) – werdykt formatu

| Rolka | Wyświetlenia | Śr. czas | Do końca | Zostaje po 5 s | Polub. | Kom. | Obserw. |
|---|---|---|---|---|---|---|---|
| mozgi (4.12 17:30) | 259 | 12,4 s | 18,2% | 41% | 11 | 0 | +2 |
| wyjscie (4.12 20:30) | 286 | 15,8 s | 24,3% | 49% | 8 | 1 | 0 |
| sen (5.12 17:30, po ~30 min) | 162 | 13,1 s | 19,7% | 51% | 10 | 0 (1 udost.) | 0 |

Wnioski:
- Cel >1000 NIE osiągnięty. Po pierwszej nocy mozgi/wyjscie praktycznie stanęły (257→259, 283→286) – TikTok nie puścił ich do drugiej fali.
- Oglądalność w środku jest najlepsza z ostatnich dni: 18–24% do końca i 12–16 s średnio vs telefon 4,8%, START 4–5%. Porównywalnie z praniem (18%) i deską (26%, 738 wyśw.).
- Słaby punkt to pierwsze 2 sekundy: po 2 s zostaje 62–69%, po 5 s 41–51%. Tu ucieka połowa ludzi, zanim wyścig ruszy → hak (pierwszy kadr + pierwsze zdanie) do zmiany, nie środek.
- "Obstaw 1–4" nie generuje komentarzy (0–1 na rolkę) – tak samo jak "napisz START".
- Sen startuje szybciej (162 w ~30 min) – sprawdzić 6.12 rano, czy to coś zmienia.
- Zasięg zależy bardziej od konta niż od stylu: 3–4.12 każda rolka kończy na 210–290 niezależnie od formatu.

Decyzja na 6.12: nie robić kolejnych 2 wyścigów na ślepo. Rano 6.12 odczyt sen+pokoj, potem 1 rolka dziennie (test: czy jedna rolka dostaje większą pulę niż dwie) z mocniejszym hakiem w 1. sekundzie.

## VintedTips: audyt kanału 5.12 (rola: growth manager)
Źródło: Windsor tiktok_organic, 37 filmów z 30 dni (trial Windsor nie daje >30 dni; YouTube i Instagram nie są podpięte do Windsor, więc brak ich danych).

**Baza (16 rolek od 30.11):** mediana 850 wyśw., razem +26 obserwujących, śr. oglądanie 5–8 s, ~95–99% ruchu z „Dla Ciebie”.
**Hity:** NF 76 zł (29.11) 106k, oglądanie 11,2 s, zapisy 5,5%, udost. 0,72%, +400 obs.; literówka (28.11) 27,6k, 12,3 s, zapisy 1,9%.

Retencja (% widzów po 2 s / 3 s / 10 s):
- hity: NF 62/53/34, literówka 63/56/45; z tej samej partii 28–29.11: okazje 57/51/34, oryginał 63/53/25, negocjuj 61/54/32
- od 30.11: 43–55 / 32–47 / 14–27; nowe formaty 4–5.12: N1 47/38/20, N2 45/37/18, N3 49/40/22

Wnioski:
1. Przegrywamy 1–2 s. Hipoteza o montażu obalona: bomber (ten sam silnik co hit) 43% po 2 s, v2 bez narratora (N1) 47%. Różnica jest w treści pierwszego zdania i obrazu, nie w grafice.
2. Hipoteza z 3.12 „wystarczy zmienić temat” też obalona: 6 nowych formatów 4–5.12 = 627–761 wyśw., gorzej niż „słowa po obcemu”. Mój błąd: zmieniłem naraz temat, montaż, długość i CTA, więc nie wiadomo, co szkodzi.
3. Hooki hitów = obietnica korzyści dla widza albo luka ciekawości („Ta literówka zarobiła mi 260 zł”, znana marka + szokująco niska cena + „z zagranicy”). Hooki słabe = suche stwierdzenie bez luki („Kurtka bomber za 90 zł”), pytanie o mnie („Ile zapłaciłem”), „Dostałeś taką wiadomość” (N2: tylko 61% po 1 s, najgorzej).
4. CTA „Obserwuj, przy 1000…” nie działa: 0–1 obserwujący na film. Zapisy/udostępnienia ~0–1%.
5. Brak pomiaru YT/IG; IG nie publikował nic do 5.12.

Zasady od 5.12: jedna zmienna na test; stała: silnik, długość 18–22 s, CTA. Cel testu: ≥60% po 2 s i >2k wyśw.

### LekturyWminute: diagnoza zasięgów i montaż v2 (5.12.2026)
- **Dane (Metricool, 30.11–4.12):** TikTok 600–1100 wyświetleń na rolkę (wyjątek: Lalka 30.11 = 4110, 105 udostępnień). Instagram: 41–57% widzów przewija w pierwszych 3 s, średni czas oglądania 9–11 s z 40 s. YouTube Shorts: średnio 9–18 s z 45 s (wyjątek: Zbrodnia i kara 35 s). Ruch na YT: 4386 z Shorts, 59 z wyszukiwarki. Film 16:9 Lalka: 5 wyświetleń. Facebook: 0 (nowa strona).
- **Wniosek:** problemem jest początek (stojąca plansza z tytułem przez 3 s) i długość (40–45 s + plansza „Zapisz/Obserwuj” na końcu, przy której widz wychodzi).
- **Montaż v2** (`python3 tools/lektury.py <nazwa> v2` → `rolki/lektury/v2/LEK_<nazwa>.mp4`): wejście z przybliżeniem, czerwona obietnica „NA KOŃCU: CO ZAPAMIĘTAĆ NA MATURĘ” (pierwsze 3,6 s), pasek postępu, lekki ruch kamery + pchnięcie i błysk przy zmianie sceny, tempo lektora 1,12x, koniec na planszy maturalnej z plakietką „Zapisz przed sprawdzianem” (bez planszy „Obserwuj”, film się zapętla). Długość 26–35 s. Stare wstępy „X w 40 sekund” (zbrodnia, wesele) wycięte i zastąpione napisem na pierwszej scenie (`V2_HOOKS`).
- **Podmienione 5.12 ok. 20:10:** 7 postów TikTok+Shorts (5.12 22:30 – 7.12 22:30) i 13 postów IG+FB (6–10.12). Media: sha `db3c815`. Filmy 16:9 na YT (6–8.12) bez zmian.
- **Do sprawdzenia 7–8.12:** IG „skip rate” i średni czas oglądania v2 vs stare; średni czas na Shorts. Jeśli skip rate nie spadnie poniżej ok. 40%, zmienić sam wygląd (jasne tło/inna kreska) i hak mówiony.

## VintedTips: test hooków 6–8.12 (zaplanowany 5.12)
- 9 rolek (rolki/0612h, skrypt tools/reels_0612h.py), jedna zmienna: pierwsze zdanie. A = „Zapłaciłem X za Y. Wszystko przez jedno słowo w tytule.”, B = „Wpisz to jedno słowo na Vinted…”, C = „Nikt w Polsce nie wpisuje tego słowa…”.
- Kwadrat łaciński: 6.12 A/B/C, 7.12 B/C/A, 8.12 C/A/B o 12:30/17:00/20:30 (TikTok + IG Reels), YouTube Shorts +1 h.
- Stare posty IG/YT z 6–8.12 przeniesione do szkiców (nic nie usunięto).
- Ocena 9.12 (Windsor): cel ≥60% widzów po 2 s, >2k wyświetleń, zapisy ≥1,5%. Wygrany hook zostaje, następny test: CTA (sprzedaż poradnika = 0).

## LekturyWminute: plan 7–20.12 i SEO (zrobione 5.12 wieczorem)
- **TikTok + YT Shorts**: 3 dziennie (13:30 / 18:00 / 22:30) do 20.12. Każda lektura ma 3 rolki (streszczenie, motyw/scena, zakończenie).
- **IG + FB Reels**: 3 dziennie (11:00 / 15:30 / 20:00), 11–20.12.
- **Karuzele IG + FB** (5 slajdów, `rolki/karuzele/`): codziennie 17:30, 7–19.12.
- **Filmy YT** (pełny ekran, miniatura 1280×720, rozdziały w opisie): codziennie 16:30, 9–20.12.
- **SEO, czyli żeby wyskakiwać po wpisaniu lektury**:
  - tytuł zaczyna się od nazwy lektury + „streszczenie” / „opracowanie” + autor;
  - w opisie pełne frazy i rozdziały;
  - tekst na ekranie i w napisach zawiera nazwę lektury;
  - stałe frazy: „X streszczenie”, „X zakończenie”, „X motywy”;
  - IG: nazwa lektury w pierwszej linii podpisu i karuzele do zapisywania.
- **Do zrobienia ręcznie**:
  - playlisty YT dla każdej lektury;
  - w Shortsach „Powiązany film” wskazujący pełny film;
  - avatar i bio strony FB.
- Narzędzia: `tools/lektury_d.py`, `tools/lektury_dane.py`, `tools/ig_karuzela.py`, `tools/yt_miniatura2.py`.

## VintedTips: test montażu 3D 7.12
- 7.12 (H4 B 12:30, H5 C 17:00, H6 A 20:30) idą w nowym montażu 3D: Remotion `remotion/src/VT3D.tsx`, assety `tools/vt3d_prep.py`, pliki `rolki/0712t/`.
- Ten sam lektor, scenariusz, hook, muzyka i opisy co H1–H9 → jedyna zmiana to montaż (tło 3D z pływającymi zdjęciami zamówień, telefon 3D z wyszukiwarką, karta obracana 3D ze znaczeniem słowa, przejścia z rozmyciem + whoosh, napisy słowo po słowie).
- Test hooków dalej zbalansowany: każdy hook ma 1 rolkę w dniu 3D.
- **6.12, poprawka hooka (7 rund ślepej oceny 3 modeli: Sonnet, Haiku, Opus):** wersja końcowa to `remotion/src/VT3D3.tsx` (props `public/vt3d/hX_props3.json`). Co weszło:
  - klatka 0 = pełna obietnica (marka + cena);
  - pasek-zagadka „ZGADNIESZ TO SŁOWO?” z 1. i ostatnią literą od startu, licznikiem „BRAKUJE N” i literami wskakującymi z tyknięciem (0,75 s, 2,6 s), całe słowo dokładnie wtedy, gdy mówi je lektor;
  - twarde cięcie z białym błyskiem 1,2–2,6 s na zbliżenie tytułu ogłoszenia z ukrytym „???” i napisem „TO SŁOWO ZROBIŁO CENĘ”;
  - karta jak w Vinted (zdjęcie bez powiększania, cena), odznaka „DOWÓD: MOJE ZAMÓWIENIE NA KOŃCU” od 3,3 s, spłacona prawdziwym zrzutem zamówienia;
  - ciemne tło zamiast przypadkowych B-rolli, czytelne CTA „💬 w komentarzu”.
- Przewidywanie modeli: ok. 52–60% widzów po 2 s (było 43–55%). Dalsze rundy na stopklatkach już nic nie dawały (sprzeczne rady, prośby o zmyśloną cenę sklepową), więc rozstrzygają dane z 7.12. **9.12 sprawdzić w Windsor: % po 2 s rolek 7.12 vs H1–H6.**
- Odrzucone pomysły: przekreślona cena sklepowa (brak prawdziwej kwoty), B-roll z ludźmi (bez związku z tematem), powiększanie zdjęcia produktu (widać niską jakość).
- Ocena 9.12: retencja 2 s / średni czas oglądania 7.12 vs 6.12 i 8.12. Filmów stockowych nie było (Pexels/Pixabay/Mixkit zablokowane w sieci, Wikimedia limit zapytań).
## Nowy styl „PRO" (6.12) – montaż w Remotion, folder `rolki/pro/`

Na prośbę użytkownika (6.12, noc): zupełnie nowy poziom montażu, inspiracja 5 filmikami z TikToka (zapisane w `rolki/pro/ASSETS/inspiracje_tiktok/`).
Trzy rolki, każda w innym charakterze (opis, źródła i licencje: `rolki/pro/README.md`):
1. **49 dni** (`FINAL/01_49_dni.mp4`, 24 s, 60 kl./s) – czysty motion design pod bit 120 BPM: telefon 3D, licznik 96, pierścień „co 10 min", karta czasu ekranowego, rok jako 365 kropek, „49 dni".
2. **23:47** (`FINAL/02_23_47.mp4`, 24 s) – kinowa z lektorem Darkiem, ujęcia stockowe, napisy słowo po słowie, zegar i timer 2:00.
3. **Dzień 1** (`FINAL/03_dzien_1.mp4`, 19 s) – montaż cięty co do stopy (117 BPM), licznik dni 1→365, drop i finał „1% dziennie = 37,8× po roku".

Ograniczenia: Pexels/Pixabay zablokowane w tej sesji → ujęcia z Mixkit (przez Hugging Face). Dźwięków z TikToka nie da się legalnie wgrać w plik ani podpiąć przez Metricool → własne podkłady (ElevenLabs Music) w tych samych tempach.
Plan: 6.12 17:30 „49 dni", 20:30 „23:47"; 7.12 17:30 „Dzień 1". Porównać z wyścigiem (210–290 wyśw., 18–24% do końca).

### Rolki PRO z dźwiękami z TikToka (6.12, prośba użytkownika: „wytnij dźwięki z tych, co wysłałem")
Trzy kolejne rolki pod dźwięki wycięte z inspiracji: „24 godziny" (dźwięk z filmiku z autem), „5:00 rano" (piosenka z siłowni), „System" (końcówka editu). Szczegóły i ryzyko (wyciszenie przez TikToka) w `rolki/pro/README.md`.
Plan: 7.12 20:30 „24 godziny"; 8.12 17:30 „5:00 rano", 20:30 „System". Test: własny podkład (01–03) vs dźwięk z TikToka (04–06) – porównać zasięg i sprawdzić, czy TikTok podpisał/wyciszył dźwięk.

## Rolki „sala treningowa” (6.12, uwagi właściciela)

- Uwaga po obejrzeniu 04–06: dźwięk z TikToka jest OK; tła mają być poważniejsze (mężczyźni w ciężkim treningu: ring, worek, sztanga), lepszy montaż i przejścia, hak od 1. sekundy.
- Zrobione: 07 „System” (sala), 08 „Nie mam czasu na trening” (godzina = 4% doby), 09 „5:00. Sala jest pusta.” – te same trzy dźwięki, nowe ujęcia i przejścia.
- Nowy rytm publikacji: 3 rolki dziennie – 10:00, 15:00, 20:00.
- Plan: 6.12 → 07, 08, 09; 7.12 → 49 dni, Dzień 1, 23:47. Stare wersje 04–06 przeniesione do szkiców (te same dźwięki, słabsze tła).
- Do sprawdzenia 7–9.12: czy wersje „sala” biją dotychczasowe ~210–290 wyświetleń i czy TikTok nie wyciszył dźwięków.

## Odczyt 6.12 ok. 21:10 (Windsor, dane z pamięci podręcznej)

Uwaga: 6.12 wyszło 5 rolek zamiast 3 (10:15, 15:00, 17:30, 20:00, 20:30) – „49 dni” i „23:47” nie zostały na czas przeniesione na 7.12 (sesja była wstrzymana do wieczora).

| Rolka | Długość | Wyśw. | Śr. czas | Do końca | Polub. | Kom. |
|---|---|---|---|---|---|---|
| wyścig „sen” (5.12, ~28 h) | ~30 s | 232 | 12,4 s | 19,3% | 11 | 0 |
| wyścig „pokój” (5.12, ~25 h) | ~30 s | 202 | 10,8 s | 14,2% | 8 | 2 |
| sala „Nie mam czasu” (6.12 15:00, ~6 h) | 12 s | 227 | 4,6 s | 12,1% | 13 | 0 |
| PRO „49 dni” (6.12 17:30, ~3,5 h) | 24 s | 241 | 2,8 s | 1,5% | 0 | 0 |
| sala „5:00” (6.12 20:00, ~1 h) | 21,7 s | 102 | 1,6 s | 0,9% | 4 | 0 |
| PRO „23:47” (6.12 20:30, ~0,5 h) | 24 s | 87 | 2,4 s | 1,1% | 2 | 0 |

„System sala” (10:15) nie ma jeszcze w danych Windsor.

Wnioski (wstępne, mała próba):
- Pula startowa nadal ~200–240 wyświetleń niezależnie od stylu – żaden format jej nie przebił.
- Długie, nastrojowe rolki (21–24 s, wolny wstęp) przegrywają: średnio 1,6–2,8 s oglądania, ~1% do końca. Wolny wstęp dźwięku `tt_run` (17 s do bitu) zabija retencję.
- Krótka rolka z sali z hakiem-cytatem („Nie mam czasu na trening”) ma najlepszy stosunek polubień (13/227 = 5,7%) i 12% obejrzeń do końca.
- Wyścigi mają najdłuższy czas oglądania (11–12 s), ale 0–2 komentarze.
- Kierunek na 8.12+: tylko krótkie (≤12 s) rolki z sali, tekst-hak od klatki 0, bit od pierwszej sekundy; bez dźwięku `tt_run`.

## LekturyWminute: montaż v3 i 2 posty dziennie na TikToku (6.12)
- **Problem**: TikTok i Shorts stoją na 740–1180 wyświetleniach (1–6.12).
  - Rolki trwały 32–45 s.
  - Obraz: rysowane ludziki na ciemnym tle, dużo pustego miejsca.
  - Hook pojawiał się dopiero po chwili.
  - Najlepszy wynik (4,2k) zrobił post-pytanie „Którą lekturę zrobić następną?”.
- **Nowy montaż v3** (`remotion/src/LekturaV3.tsx`, `tools/lektury_v3.py`):
  - hook w całości od 1. klatki: czerwony tag („NIE CZYTAŁEŚ DŻUMY? 20 SEKUND”, „TO BĘDZIE NA MATURĘ”, „ZAKOŃCZENIE WYJAŚNIONE”) i 2–3 wielkie linie;
  - kolor tła i emoji zmieniają się co zdanie, przy cięciu wstrząs, błysk i „whoosh”;
  - słowa wpadają razem z lektorem, słowo-klucz na żółtym tle;
  - lektor przyspieszony 1.15x, na końcu „CZĘŚĆ 2 ➜ NA PROFILU” (seria 1/3, 2/3, 3/3).
- **TikTok + Shorts: 2 dziennie, 10:00 i 18:00** (szczyty z Metricool). Kolejka 42 rolek trwa do ok. 27.12.
- IG/FB Reels i filmy YT bez zmian.
- **Ocena 9–10.12**: porównać wyświetlenia i średni czas oglądania v3 z bazą 740–1180.
## 7.12 – krótkie rolki z sali (8–9 s)

- Odczyt Windsor 7.12 10:00 (niepełny, tylko 2 wiersze): „49 dni” 242 wyśw., śr. 2,8 s, 1,4% do końca, 0 polubień; „23:47” 222 wyśw., śr. 2,6 s, 1,6% do końca. Rolek z sali z 6.12 nie było w danych – do sprawdzenia przy następnym odczycie.
- Zrobione 4 krótkie rolki (`Gym.tsx`, komponent `Short`): 10 „3 zasady ludzi, którzy nie odpuszczają” (8,3 s, pytanie „Którą łamiesz? Napisz 1, 2 albo 3”), 11 „Nikt nie przyjdzie Cię uratować” (8,4 s), 12 „Zacznę od jutra” (8,3 s), 13 „Masz dość?” (8,4 s).
- Dźwięki `tt_edit` / `tt_auto` startują ze środka pliku, żeby pierwsze uderzenie wypadało w ok. 1. sekundzie; tekst-hak jest na ekranie od klatki 0.
- Plan: 7.12 20:00 → 10 (zamiast starej „5:00”, która trafiła do szkiców); 8.12 → 11 (10:00), 12 (15:00), 13 (20:00).

## GłódSukcesu – AUDYT 30 dni (8.11–7.12, odczyt 7.12 19:35, Windsor)

Zakres: 44 filmy, dane Windsor (wersja próbna = tylko 30 dni wstecz; 90 dni niedostępne). Brak w danych: 3 rolki „sala” z 6.12 (były w odczycie 6.12, teraz ich nie ma w pamięci podręcznej Windsor) i treści komentarzy.

**Konto:** 102 → 174 obserwujących (+72). 46 z nich dały 2 filmy z 17–18.11. Ruch: 90–100% z „Dla Ciebie”, wyszukiwarka i dźwięk ≈ 0%.

**Najlepsze (wyświetlenia / do końca / polubienia / nowi obs.):**
- 18.11 12:50 „#motywacja” (29 s, wgrane ręcznie przez właściciela): 7022 / 11,8% / 514 (7,3%) / 35, 96 zapisów, 28 udostępnień
- 27.11 „Kto zostanie na drążku” (23 s): 4559 / 33,1% / 96 (2,1%) / 5
- 21.11 15:26 „#motywacja #winterarc” (30 s, ręcznie): 2845 / 5,5% / 107 / 3
- 17.11 20:20 „#mentalność #winterarc” (24,5 s, ręcznie): 2741 / 15,8% / 179 (6,5%) / 11
- 29.11 „Czterech ludzi, jeden cel” (27,5 s): 2448 / 28,7% / 60 / 4
Reszta (39 filmów): 190–900 wyświetleń.

**Najgorsze:** 6–7.12 seria „tekst na ciemnym tle” (49 dni, 23:47, Dzień 1, 24 godziny): 196–242 wyśw., po 1. sekundzie zostaje 43–65% (norma konta 74–86%), po 3. sekundzie 14–30% (norma 50–68%), do końca 1,4–1,6% (24 godziny 12,9%, bo trwa 12 s), 0–5 polubień.

**5 problemów:**
1. Brak jednej niszy. W 30 dni: humor o overthinkingu, bar mleczny, motywacja, finanse, „ADHD”, wyścigi ludzików, typografia, sala. Nazwa konta @oszczedzajmadrze nie pasuje do treści. Dowód: obserwujący rosną tylko po filmach motywacja/winter arc (17–21.11: +33 w 5 dni), filmy „ADHD” 1–5.12 dały 0–3 obs. każdy.
2. Pierwsze 3 sekundy. Żaden film nie trzyma powyżej 68% po 3 s; dwa filmy z wynikiem ≥ 0,62 po 3 s i ≥ 28% do końca to jedyne wybicia z automatu (4559 i 2448). Seria tekstowa 6–7.12 traci 35–57% widzów w 1. sekundzie.
3. Spadek puli startowej: 1–2.12 ok. 700 wyśw. na film, od 3.12 ok. 200–290, niezależnie od formatu (wyścigi z 15–24% do końca też utknęły). Przyczyna niepewna; najbardziej prawdopodobna: seria filmów o słabym zaangażowaniu i zmiany tematu. Nie da się tego udowodnić z danych.
4. Wezwania do działania nie działają. „Napisz START”: 3 filmy, 1 komentarz. Filmy z „link w bio” (28.11): 2–7% do końca, 0 obs. W 30 dni łącznie ok. 45 komentarzy na 44 filmy.
5. Za długie w stosunku do treści. 24–35 s przy średnim czasie 8–12 s. Do końca ≥ 15% mają prawie wyłącznie filmy ≤ 20 s albo wyścigi z rozstrzygnięciem na końcu.

**Co działa:** (a) estetyka motywacja / winter arc z 17–21.11: polubienia 6–7%, zapisy, obserwacje (5 obs. na 1000 wyśw.); (b) stawka i rozstrzygnięcie na końcu (drążek, wyścig, deska: 26–33% do końca); (c) godziny 14–20 (aktywność obserwujących 42–45; o 10:00 tylko 30).

**Przestać:** tekst na ciemnym tle bez ruchu, „(to nie diagnoza)”/tematy ADHD na tym koncie, „napisz START”, „link w bio” w opisie, filmy 24–35 s bez rozstrzygnięcia, długie opisy z 5 hashtagami.

**Strategia od 7.12:**
- Jedna nisza: dyscyplina / winter arc / mentalność. Ujęcia z sali, ciężka praca.
- Długość 7–12 s; wyjątek: wyścig ze stawką do 22 s.
- Hook: w 1. klatce ruch + duże słowa (cytat/zarzut do widza), bez wstępu.
- Opis: 1 zdanie + 1 pytanie, 3 hashtagi. Bez linków.
- 3 dziennie: 10:00, 15:00, 20:00 (życzenie właściciela; dane wskazują, że 10:00 jest najsłabsza, do sprawdzenia po tygodniu).
- Progi oceny po 24 h: po 3 s ≥ 60%, do końca ≥ 25%, polubienia ≥ 5%. Film poniżej 2 z 3 progów = format/hook do odrzucenia.
- Jedna zmiana naraz.

**Test 1 (hook, format stały: sala, 8,4 s, opis krótki):** 7.12 20:00 „3 zasady. Żadnej wymówki.” (lista), 8.12 10:00 „Nikt nie przyjdzie.” (zarzut), 8.12 15:00 „Od jutra? Nie.” (wymówka widza), 8.12 20:00 „Masz dość? Dobrze.” (pytanie). Odczyt 9.12.

**Do wyjaśnienia z właścicielem:** co było w 3 filmach wgranych ręcznie 17.11 20:20, 18.11 12:50 i 21.11 15:26 (jakie ujęcia, jaki dźwięk z TikToka). To najlepsze filmy konta i wzorzec do odtworzenia.

## LekturyWminute: format „opowieść” na wzór @olekzcs (7–8.12)

Co robi Olek (4 filmy, klatka co 3 s):
- Hook od 1. klatki: „Jeśli X, jesteś bezpieczny. Dopóki nie Y.” albo kontrast („W klasie łamaga, w Europie najgroźniejszy”).
- Historia z czasem i eskalacją (Sobota → Godzina 3 → Tydzień ciszy), zwrot akcji na czerwonym tle, puenta i „część 2?”.
- 60–120 s, nie 30 s. Nowy obraz co 2–3 s: postać z minami, karta profilu, czat, data, licznik.
- Napisy 2 linie pod obrazem: powiedziane słowa białe, reszta szara, jedno słowo w kolorze.

U nas:
- Szablon `remotion/src/LekturaStory.tsx`, skrypt `tools/lektury_story.py` (lektor Azure Marek +20%).
- Pilot: Lalka (76 s), Zbrodnia i kara (62 s), Kamienie na szaniec (61 s): TikTok+Shorts 8, 9, 10.12 o 18:00.
- Pozostałe sloty: montaż v3 (10:00 i 18:00 do 28.12).
- Ocena 11–12.12: wyświetlenia i średni czas oglądania opowieści vs v3. Jeśli opowieść wygrywa, przerabiam kolejne lektury na opowieści i podmieniam sloty v3.

## GłódSukcesu – odczyt 9.12 10:00: test hooków (sala 8,4 s) i muzyka

| Rolka | Wyśw. | Po 1 s | Po 3 s | Do końca | Polub. | Obs. | Inne |
|---|---|---|---|---|---|---|---|
| 7.12 20:00 „3 zasady” (lista) | 252 | 65% | 25% | 5,2% | 12 (4,8%) | +3 | |
| 8.12 10:00 „Nikt nie przyjdzie” (zarzut) | 249 | 71% | 26% | 11,7% | 13 (5,2%) | 0 | 4 udostępnienia |
| 8.12 15:00 „Od jutra” (wymówka widza) | 193 | 60% | 27% | 11,5% | 15 (7,8%) | +1 | 1 komentarz |
| 8.12 20:00 „Masz dość” (pytanie, ~14 h) | 214 | 57% | 19% | 10,9% | 8 (3,7%) | 0 | |

Progi (3 s ≥ 60%, do końca ≥ 25%, polubienia ≥ 5%): żadna rolka nie przeszła 2 z 3. Hook nie rozstrzyga: różnice po 3 s to 19–27%, przy normie starszych filmów z lektorem 50–68%.
- Co zadziałało: polubienia 4–8% (seria tekstowa 0–2%), 4 obserwujących i 4 udostępnienia z 4 filmów; „Nikt nie przyjdzie” najlepiej trzyma 1. sekundę.
- Co nie: między 1. a 3. sekundą odpada 2/3 widzów; zasięg dalej 190–250.
- Najbardziej prawdopodobna przyczyna: brak głosu. Wszystkie filmy z lektorem od pierwszej klatki mają po 3 s 49–68%, wszystkie bez lektora (seria tekstowa, sala) 14–30%. To korelacja, nie dowód (różni się też styl obrazu).
- Test 2 (jedna zmiana): ten sam format sali + lektor Darek od klatki 0. Lektor wygenerowany („Jesteś zmęczony? On też. Różnica jest jedna. On nie przestał. A ty?”, 6,4 s, flow ElevenLabs s3rYho170lk52puyQOAu), montaż NIE zrobiony: polecenia montażu zablokowane przez system uprawnień w tej sesji.

Muzyka własna (01–03) kontra dźwięki w stylu TikToka (04): 242 / 227 / 212 wyśw. kontra 199. Brak oznak wyciszenia (04 opublikowana, status Published). 05 i 06 nie wyszły (szkice), więc porównanie to 3 do 1 i niczego nie rozstrzyga; wszystkie cztery są w tej samej puli ok. 200.

## Vintage Room (11.12): zmiana tematu konta i rolki-zrzuty

Właściciel przerabia konto na sklep vintageroom.pl (używane ubrania markowe, 1 sztuka). Wzorzec stylu: @vintageszafa.pl (nieruchomy zrzut czatu / uwagi z dziennika / DM, żart zahacza o sklep, 10–15 s, dźwięk z TikToka).
- Generator: `tools/vr_memy.py` → `rolki/vintageroom/` (wiadomości wskakują po kolei, puenta na końcu, tekst w strefie x 110–860, y 250–1450, podpis vintageroom.pl, muzyka własna lofi).
- Gotowe: VR1_mama (10,3 s), VR2_babcia (15,4 s), VR3_uwaga (14,8 s), VR4_rozmiar (13,6 s), VR5_tata (11,6 s). Żarty własne, bez kopiowania tekstów wzorca, bez zmyślonych cen i opinii.
- Niezaplanowane: czeka na decyzję, czy stare konto, czy nowe (Metricool 8412651 jest podpięty do starego).

## Vintage Room (12.12): co wybija @vintageszafa.pl i kolejne rolki

Profilu nie dało się otworzyć (tiktok.com zablokowany w tej sesji), więc bez liczb wyświetleń. Wnioski z 7 filmów i 4 zrzutów przysłanych przez właściciela:
1. Jeden nieruchomy zrzut, 10–15 s: czyta się raz-dwa, łatwo obejrzeć do końca i drugi raz.
2. Znajomy interfejs (czat z mamą, uwaga z dziennika, komentarze, DM, czat z AI): wygląda jak prawdziwy zrzut.
3. Sklep jest w środku żartu, nigdy jako reklama.
4. Polskie realia i przekleństwo w puencie (mama, wychowawczyni, wycieczka).
5. Własne „uniwersum”: powracające postacie, odpowiedzi na komentarze widzów jako osobne filmy, serie w odcinkach (Halinka).
6. Dźwięk z trendu dodany w aplikacji.
- Nowe: VR6_paczka (DM), VR7_szkola (DM, nawiązuje do uwagi z WF), VR8_ostatecznie (DM, targowanie), VR9_babcia_sklep (czat), VR10_uwaga_matma (druga uwaga = seria). Generator DM: `tools/vr_dm.py` (bez muzyki w pliku, dźwięk dodaje właściciel).
- Profilowe: `rolki/vintageroom/profilowe/` (A monogram, B napis, C wieszak; generator `tools/vr_profil.py`).

## Vintage Room (12.12 wieczór): rolki pod trendy, bez dźwięku w pliku

Uwaga właściciela: poprzednie żarty „mało śmieszne”, muzyka z pliku ma zniknąć (dźwięk dodaje sam w TikToku). Od teraz wszystkie rolki Vintage Room renderować BEZ muzyki i efektów (cicha ścieżka).
Trend grudnia 2026: przesłyszenie w piosence „Dom” Ewy Makówki („I chodź do Rossmann, to czuję, jak lata mi jajo”), „napiszę do premiera”; do tego święta (choinka, ciocia przy stole, prezenty). Żarty grają frazą z trendu, nie obrażają artystki.
- VR11_jajo (DM), VR12_choinka (mama), VR13_uwaga_jajo (dziennik, muzyka/jasełka), VR14_wycieraczka (DM, prezent), VR15_ciocia (czat), VR16_inwestycja (czat z AI).

### LekturyWminute: upomnienie TikToka i powrót do formatu v2 (12.12)
- 12.12 TikTok **usunął** rolkę v3 „Makbet – zakończenie” (10:00) z powodem „nieoryginalne treści i prawa własności intelektualnej” (wykryte automatycznie) = **pierwsze upomnienie**, kolejne naruszenie = ostrzeżenie. Rolka v3 „Makbet – motywy” (11.12 18:00) dostała „nie kwalifikuje się do polecania” (7 wyśw.). Do 10.12 rolki robiły 700–900 wyśw.; opowieści (8.12) 715–735, czyli bez przewagi.
- Przyczyna nieznana (TikTok jej nie podaje). Podejrzenia: `#shorts` w opisie TikToka + ten sam plik na YT w tej samej minucie; masowo powtarzalny szablon v3.
- **Decyzja właściciela (12.12): wracamy do starego formatu „prezentacji” v2** (`rolki/lektury/v2/LEK_*.mp4`, `tools/lektury_d.py ... v2`), **nie** v3 (LekturaV3) i **nie** opowieści „jak Olek”. W opisach TikToka **bez `#shorts`**.
- 12.12: Mały Książę v2 ×3 na TT+YT (16:36, 19:30, 22:00). Kolejka TT+YT 13–27.12 przestawiona na v2 (Kordian, Dżuma, Kamienie, Chłopi, Romeo i Julia, Ferdydurke, Balladyna, Tango, Quo vadis, Jądro ciemności), 2 dziennie 10:00/18:00; 28.12 oba sloty = wersje robocze (v3, do podmiany). Pliki v2 z sha `2b6667e`.
- Właściciel ma złożyć odwołanie od upomnienia w aplikacji TikTok.

## Vintage Room – odczyt 14.12 23:50 (Windsor, konto sklepu) i zmiana formatu

Opublikowane ręcznie przez właściciela (dźwięk z TikToka), 5 postów:

| Publikacja | Długość | Wyświetlenia | Zasięg | Śr. czas | Do końca | Polubienia |
|---|---|---|---|---|---|---|
| 12.12 11:57 (9,5 s, czat DM „paczka”) | 9,5 s | 1292 | 1175 | 8,1 s | 34% | 13 |
| 12.12 15:17 (post ze zdjęć) | – | 292 | 277 | – | 12% | 7 |
| 12.12 22:23 („Płakał”, 11,4 s) | 11,4 s | 217 | 111 | 5,5 s | 16% | 0 |
| 12.12 22:51 (czat „matura”, 11 s) | 11,0 s | 321 | 24 (?) | 5,5 s | 8% | 31 |
| 13.12 09:41 (czat, 12 s) | 12,0 s | 159 | brak | 7,7 s | 17% | 5 |

Wniosek (hipoteza, próba 5 postów): w czatach 11–12 s widz czyta 4 krótkie linijki w ok. 5 s i wychodzi, więc „do końca” spada do 8–17%. Jedyny film z 34% miał 9,5 s i więcej tekstu (czas czytania ≈ długość). Dwa posty wyszły po 22:00 w odstępie 28 minut. Zasięg 24 przy 321 wyświetleniach i 31 polubieniach wygląda na błąd/opóźnienie danych.

Zmiana od 15.12: czaty 6,5–7 s, wiadomości wskakują po kolei (puenta ok. 4. sekundy), tryb `reveal` w tools/vr_ig.py. Pliki: VR55–VR58. Publikacja 12:00, 16:00, 19:00; nie później niż 20:00, odstęp min. 3 h. Progi po 24 h: do końca ≥ 30%, wyświetlenia ≥ 500.

## Vintage Room – panel 10 jurorów (15.12, memy z klipów)

19 memów (VR82–VR91 = A1–A10, VR93–VR101 = B1–B9) oceniło niezależnie 10 agentów-widzów (licealista 16, studentka 21, mechanik 34, mama 45, admin konta z memami, uczennica 14, kurier 28 bez dźwięku, sprzedawczyni 52, marketingowiec, student 19). Próg: min. 6 głosów „nadaje się”.

| Mem | Głosy | Średnia |
|---|---|---|
| VR93 Skolim „nie ma takiej” | 8/10 | 6,8 |
| VR101 Goździalska „to jest moje życie” | 7/10 | 6,1 |
| VR95 Czarzasty „rok ma 12 miesięcy” | 7/10 | 6,0 |
| VR97 Oliwka Brazil „do Żabki na kasę” | 6/10 | 5,9 |
| VR90 scenka Makówki „proszę wyprowadzić się” | 6/10 | 5,6 (marketingowiec: 1/10, ryzyko prawne) |
| VR91 Szachta „nie będę się tłumaczył” | 6/10 | 5,5 |

Odpadły: VR83 Tusk ping-pong (1/10), VR100 piłkarz (1/10), VR89 Walduś, VR98, VR99, VR94, VR82, VR85 (po 3/10), reszta 5/10.
Wnioski jurorów: puenta musi odpowiadać wprost na napis; krótki napis; osoba znana albo reakcja zrozumiała bez niej; polityka, wulgaryzmy i kpina z klienta obniżają ocenę; bez napisów w klipie puenta ginie przy wyłączonym dźwięku.

### LekturyWminute: serie „cała lektura w 1 minutę” i „kartkówka” (19.12)
- Decyzja właściciela: robimy tylko całe streszczenia w 1 minutę oraz kartkówki (5 pytań nauczyciela + odpowiedzi). Części „motywy” i „zakończenie” odpadają. Dane: „X w minutę” z 1.12 miały 1000–1300 wyśw., części 13–18.12 tylko 200–850.
- Silnik: `tools/lektury_nowe.py` (teksty i sceny; kartkówki generowane z listy pytań), `tools/lektury_tts.py` (lektor Azure Marek, pauzy przed „Pytanie”/„Odpowiedź”), `tools/align_words.py`, `tools/lektury_d.py <nazwa> v2` (nowa scena `q`/`a` = karta pytania i zielona odpowiedź).
- Zrobione: Lalka, Zbrodnia i kara, Wesele, Pan Tadeusz (`_min` i `_kart`), pliki `rolki/lektury/v2/LEK_*_min.mp4` / `LEK_*_kart.mp4`.
- Plan TT+Shorts: 19.12 18:00 Lalka min (opublikowane), 21:30 Lalka kart; 20.12 Zbrodnia; 21.12 Wesele; 22.12 Pan Tadeusz (10:00 min, 18:00 kart). IG/FB Reels: te same filmy 19.12 20:00, 20.12 11:00/15:30/20:00, 21–22.12 11:00 i 20:00.
- Do zrobienia: od 23.12 w kolejce TT+Shorts są jeszcze stare części (Balladyna, Tango, Quo vadis, Jądro ciemności) – podmienić na nowe serie.
- 19.12 wieczorem, partia 2: Antygona, Dziady III, Dżuma, Kamienie na szaniec, Mały Książę (`_min` i `_kart`). TT+Shorts 23–27.12 o 10:00 (min) i 18:00 (kart) – zaplanowane. IG/FB Reels 23–27.12 o 11:00 (min) i 20:00 (kart) – zaplanowane. 28.12 TT+Shorts: wersje robocze (stary Jądro ciemności).
- 19.12 noc, partia 3: Romeo i Julia, Przedwiośnie, Chłopi, Ferdydurke, Quo vadis (`_min` + `_kart`, media sha e6fc7ca5). Zaplanowane 28.12–1.01: TT+Shorts 10:00/18:00 (28.12 = podmienione wersje robocze Jądra), IG/FB Reels 11:00/20:00.


## Vintage Room – reszta klipów, karty produktów i plan 22–31.12 (20.12)
- Memy z pozostałych 38 klipów: `VR111`–`VR148` (pliki z końcówką `c`, podpis „Nowa dostawa: vintageroom.pl”), wpisy w `tools/vr_klipy.py` (tura 3). Wybór numerów: `VR_ONLY="VR111,VR112" VR_BANNER="Nowa dostawa:" VR_SUFFIX=c python3 tools/vr_klipy.py VR1`. Nie zrobiony: `sadownik_milion_obserwujacych` (4,7 s, puenta nie pasuje do sklepu).
- Karty produktów ze zdjęć sklepu (Shoper, 16 rzeczy): `rolki/vintageroom/produkty/VP<id>_*.mp4` (ok. 10 s: zdjęcie poglądowe, ten egzemplarz, detal, metka, plansza końcowa; cena, rozmiar, wymiary z opisu) oraz `VP_nowa_dostawa.mp4` (13 s, przegląd 12 rzeczy). Generator `tools/vr_produkty.py` (dane produktów wpisane w pliku, zdjęcia pobierane z `vintageroom.pl/environment/cache/images/productGfx_<gid>_0_0/<nazwa>.webp`, nie są w repo). Bez muzyki. Ceny i wymiary ze strony z 19.12 – przed ponownym użyciem sprawdzić, czy rzecz nie jest sprzedana.
- Metricool 8412651 (TikTok @oszczedzajmadrze), zaplanowane 20.12: 22.12 16:00 Nowa dostawa; 23.12 16:00 VP147; 24.12 VR141 / VP141 / VR111; 25.12 VR115 / VP144 / VR122; 26.12 VR112 / VP145 / VR117; 27.12 VR114 / VP140 / VR119; 28.12 VR125 / VP154 / VR121; 29.12 VR118 / VP152 / VR129; 30.12 VR116 / VP151 / VR124; 31.12 VR113 / VP149 / VR138 (godziny 12:00 / 16:00 / 19:30). Posty drugiej sesji z 22–23.12 (13:00 i 19:00) bez zmian.
- Niezaplanowane, gotowe: VR120, VR123, VR126–VR128, VR130–VR137, VR139, VR140, VR142–VR148 (ostatnie sześć mają wulgaryzmy albo słabą puentę) oraz karty VP139, VP142, VP143, VP146, VP148, VP150, VP153.
- 20.12, partia 4: Balladyna, Zemsta, Kordian, Tango, Jądro ciemności (`_min` + `_kart`, media sha 58d3ec0a). Zaplanowane 2–6.01: TT+Shorts 10:00/18:00, IG/FB Reels 11:00/20:00. Lektury z serii min/kart zrobione: lalka, zbrodnia, wesele, tadeusz, antygona, dziady, dzuma, kamienie, ksiaze, romeo, przedwiosnie, chlopi, ferdydurke, quovadis, balladyna, zemsta, kordian, tango, jadro.

## Vintage Room – przegląd statystyk i poprawki (20.12, 02:00)

Cel od użytkownika (20.12): budować stałych klientów i realne wejścia na stronę; śledzić statystyki i poprawiać na bieżąco.

Dane z Windsor (konto sklepu, 12–19.12, 10 filmów):
- Najlepszy film: 12.12 11:57 „Wbijaj po itemki na vintageRoom #secondhandfashion #makowka” (wrzucony przez użytkownika): 1415 wyświetleń, 33% do końca. Reszta 166–328.
- 19.12: mem Skolim 308 (30% do końca), mem Goździalska 248 (15%), czat wigilia 265 (12%), czat sesja 220 (6%). Memy trzymają widza lepiej niż czaty.
- Wejścia na profil: 0 przy każdym filmie. Rolki na razie nie prowadzą do sklepu.

Zmiany:
- Test hashtagu: memy 20–23.12 mają w opisie nazwisko osoby z klipu (#czarzasty, #skolim, #oliwkabrazil, #klaudiasadownik, #szachta). Hipoteza: najlepszy film miał hashtag z głośnym nazwiskiem.
- Karta „Nowa dostawa” przeniesiona na 20.12 16:00 (pierwszy test rolki z produktami i cenami); czat VR107 przesunięty na 22.12 16:00.
- Codziennie ok. 21:17 przegląd statystyk (zadanie cykliczne w tej sesji).
- Sesja z klipami dostała prośbę o research konkurencji (rolki/vintageroom/RESEARCH_konkurencja.md).

Ocena po 23.12: porównać mem / czat / karta produktu pod kątem: obejrzane do końca, udostępnienia, komentarze, wejścia na profil.

## Vintage Room – świeże tematy i więcej rolek (20.12, 19:20)

Polecenie użytkownika (20.12 wieczór): więcej rolek, stawiać na świeże wydarzenia dnia, w opisie krótko „Vintage Room”, zasięg ważniejszy niż reszta.

Wyniki z dziś (stan 19:10): karta „Nowa dostawa” (16:00) 15 wyświetleń po 3 h; mem Czarzasty „dam 20 zł” (12:00, hashtag #czarzasty) 107 po 7 h, 15% do końca. Karty produktów nie działają (zgodne z researchem konkurencji).

Panel 10 jurorów, 10 czatów pod bieżące tematy, próg 6/10: barszcz 10/10, kolejka w galerii 9/10, 12 potraw 9/10, Rossmann 7/10, Kevin 7/10, babcia 100 zł 7/10. Odpadły: „lata mi jajo” (1/10), prezent dla dziewczyny, karp, piżama.

Zaplanowane (auto, isAigc=false, opis: krótko + „Vintage Room” + hashtagi tematu):
- 20.12 20:30 VR149 kolejka w galerii (niedziela handlowa)
- 20.12 21:45 VR150 „chodź do vintage room” jako ZDJĘCIE z automatyczną muzyką TikToka (test: czy dźwięk pomaga czatom)
- 21.12 21:00 VR151 Kevin; 22.12 21:00 VR152 babcia 100 zł
- 23.12 16:00 VR153 12 potraw (zamiast karty VP147); 24.12 16:00 VR154 barszcz (zamiast karty VP141)
- Karty produktów zostały jeszcze 25–31.12 o 16:00; do wymiany, gdy będą nowe rolki.

Zadania cykliczne w tej sesji: 13:43 świeże tematy dnia, 21:17 statystyki i poprawki.

## Vintage Room – memy z klipów tury 3 (20.12, 19:30)

Panel 10 jurorów, 8 napisów do 6 świeżych klipów (Wiśniewski/Mandaryna, Nadolny, obrączka), próg 6/10:
- przeszły: „skąd masz taką kurtkę” 9/10 (VR155), „posprzątałeś pokój po zakupach” 9/10 (VR156), „w grudniu miało być mniej paczek” 9/10 (VR157), „wracam z lombardu” 6/10 (VR158; uwaga jurorów: skojarzenie sklepu z lombardem)
- odpadły: Nadolny/geografia 2/10, sprzedawca tłumaczy cenę 1/10, „on dalej gada” 4/10, „po nowej dostawie” 3/10

Zaplanowane (auto, isAigc=false): 21.12 18:00 VR157, 22.12 18:00 VR155, 25.12 16:00 VR156, 26.12 16:00 VR158.
Karty produktów z 25.12 i 26.12 (16:00) przeniesione do roboczych (nieusunięte). Karty 27–31.12 16:00 nadal zaplanowane.

## Vintage Room – paczka 7 czatów (20.12, 19:40)

Użytkownik: więcej rolek, ale dobrych; nie dawać kilku memów z jednego wywiadu tej samej osoby (z trzech memów Wiśniewskiego został VR157, VR155 i VR156 w roboczych).

Panel 10 jurorów, 14 czatów, próg 6/10. Przeszły: elegancki menel 10/10 (VR159), od serca/od portfela 7 (VR160), crush 7 (VR161), wujek i polityka 6 (VR162), dezodorant 6 (VR163, puenta „coś, czym nie da się psiknąć”), siłownia 6 (VR164, „3 stycznia się przyda”), sylwester/balkon 6 (VR165). Odpadły: ciocia, babcia-kasa, poprawka, CV, sylwester z rodzicami, ślub, pożyczka.

Zaplanowane (auto): 22.12 18:00 VR159, 23.12 21:00 VR160, 25.12 16:00 VR162, 26.12 21:00 VR163, 27.12 16:00 VR161, 30.12 16:00 VR164, 31.12 16:00 VR165.
Karty produktów z 27, 30 i 31.12 w roboczych. Zostały karty 28.12 i 29.12 o 16:00.

## Vintage Room – przegląd 20.12 (21:17–23:30) i plan do 3.01

**Statystyki (Windsor, 20.12 ~21:20):** rolki mają 100–300 wyświetleń; najlepsza wciąż własna rolka użytkownika z 12.12 (1427, 33% obejrzeń do końca). 19.12: mem Skolim 309, czat wigilia 271, mem Goździalska 250, czat sesja 220. 20.12: mem Czarzasty 107, karta „Nowa dostawa” 17, czat „kolejka w galerii” 160 po godzinie. Wejścia na profil: 0 przy każdej rolce. Hashtagi z nazwiskami nie podniosły zasięgu. Karty produktów to martwy format.

**Zmiany:** w opisach „Vintage Room, link w bio” (test: czy ruszą wejścia na profil). Zdjęcie „Chodź do Vintage Room” z automatyczną muzyką opublikowane 20.12 21:45 – sprawdzić wynik.

**Ocena 10 jurorów (próg 6/10):**
- 38 gotowych memów VR111–VR148: przeszło 6 (VR111, VR112, VR128, VR129, VR132, VR145). VR132 (Makówka) wstrzymany.
- 16 czatów: przeszło 6 → VR166–VR171.
- 24 czaty: przeszło 10 → VR172–VR181 (D3 6, D4 8, D7 9, D11 7, D13 7, D16 7, D18 6, D22 8, D23 7, D24 6).

**Kalendarz:** podmienione (treść nadpisana, pliki zostają w repo): 27.12 19:30 → VR128, 28.12 12:00 → VR145, 28.12 16:00 → VR171, 28.12 19:30 → VR167, 29.12 12:00 → VR169, 29.12 16:00 → VR170, 31.12 12:00 → VR168. Do roboczych: VR95c (21.12), VR141, VR115, VR122, VR114, VR116, VR124 (memy z Makówką i te z oceną ≤3/10). Nowe: 21.12 16:00 VR166; 24.12 12:00 VR177; 25.12 12:00 VR172, 19:30 VR176; 27.12 12:00 VR175; 30.12 12:00 VR173, 19:30 VR178; 1.01 16:00 VR180; 2.01 12:00 VR174, 19:30 VR181; 3.01 16:00 VR179.
Zostały z oceną 5/10: VR117 (26.12 19:30). Nieocenione: mem 31.12 19:30 „Albo ja, albo te twoje paczki”.

## Vintage Room – 21.12: muzyka i paczka VR182–VR190

- Użytkownik 21.12: każda rolka ma mieć muzykę. Czaty idą odtąd jako karuzela 2 zdjęć (tools/vr_foto.py → rolki/vintageroom/foto/<nazwa>_1.jpg, _2.jpg) z autoAddMusic=true; utwór dobiera TikTok. Zdjęcie z muzyką z 20.12: 291 wyświetleń, 47% do końca (ciche czaty 11–17%).
- Karuzela 21.12 16:00 (VR166) opublikowała się poprawnie. Przerobione na karuzele: 21.12 16:00, 19:30, 21:00 i 22.12 16:00, 18:00, 19:00, 21:00. Czaty-filmy od 23.12 do 3.01 jeszcze do przerobienia (przegląd 21:17).
- Przegląd tematów 13:43: wyszukiwarka nie dała świeżego tematu dnia. 16 czatów → jurorzy → przeszło 9 (E9 10/10, E14 9, E16 9, E6 8, E1 7, E11 7, E3 6, E7 6, E8 6) → VR182–VR190, zaplanowane jako karuzele: 24.12 09:00 VR182; 25.12 21:00 VR187; 27.12 21:00 VR184; 28.12 21:00 VR190; 29.12 21:00 VR189; 30.12 21:00 VR185; 31.12 10:00 VR186; 1.01 12:00 VR183; 3.01 19:30 VR188.

## 22.12.2026 – analiza wzrostu i test „hook + obserwuj”
- Obserwujący 12→21.12: TikTok 195→219 (+2–3/dzień), IG 39→43, YT 29→42 (+1–2/dzień), FB 2→3.
- Seria _min/_kart z planszą tytułową: TT ~700–880 wyśw., IG skip 3 s 66–78%, avg 5–8 s; YT Shorts 367–571 (wcześniej ~1000).
- Zmiana od 22.12 (22–27.12): pierwsze zdanie = tajemnica (hook), kartkówka zaczyna od pytania 1, na końcu „Obserwuj, wieczorem kartkówka / jutro X”; opisy zaczynają się od hooka. Media sha 48fd72ca.
- Ocena 25.12: 22–24.12 vs 19–21.12 (wyśw., IG skip, avg watch, obserwujący/dzień). Jeśli lepiej – przerobić 28.12–6.01 (partie 3 i 4) na ten sam schemat.
## Vintage Room – przegląd 21.12 (wieczór): karuzele z muzyką działają

Dane Windsor (cache, odczyt ok. 21:20):
- Karuzela 2 zdjęć z muzyką TikToka „Na dworze -12” (16:00): 344 wyśw., 58% do końca, śr. 10,9 s – najlepsza retencja na koncie.
- Zdjęcie z muzyką z 20.12 („Chodź do Vintage Room”): 319 wyśw., 46%.
- Cichy czat-film „Szef nie dał premii” (12:00): 239 wyśw., 23%. Ciche czaty z 19–20.12: 6–17% (wyjątek 29%).
- Memy z klipów: 109–278 wyśw., 11–15%. Mem Wiśniewski (18:00): 20 wyśw. w chwili odczytu.
- Karuzele 19:30 i 21:00 opublikowane poprawnie, liczby jeszcze za świeże (10 i 4).
- Wejścia na profil: 0 przy każdym poście, także z dopiskiem „link w bio”.

Zmiany:
- Wszystkie 23 zaplanowane ciche czaty (23.12–3.01) zamienione na karuzele `rolki/vintageroom/foto/<nazwa>_1.jpg/_2.jpg` z autoAddMusic=true; data, opis i tytuł zachowane.
- Do 8 starszych opisów dopisane „link w bio”.
- VR153 (23.12 16:00): tytuł poprawiony na „Sweter XL na 12 potraw”.
- VR177 „Babcia mówi, że jestem za chudy” przeniesiony z 24.12 12:00 na 2.01 16:00 (ten sam początek co VR153 dzień wcześniej).

Wniosek: zdjęcia z muzyką trzymają widza 2–4 razy lepiej niż ciche filmy i memy. Następny test: czy karuzele 22–23.12 powtórzą wynik i czy którakolwiek ruszy wejścia na profil.

## 23.12.2026 – LekturyWminute: seria „hity” (test przebicia 1000 na TikToku)
- Diagnoza (59 filmów od 28.11): próg ok. 700–900 wyśw. niezależnie od tematu; filmy powyżej miały 1,4–2,9% udostępnień, nowa seria 0,1–0,3%. Hooki „Robak”, „Antygona”, „kotwica” były już użyte (1025 / 1007 / 740), więc sam hook nie wystarcza.
- 5 filmów 21–33 s (`tools/lektury_hity.py`, `<nazwa>_hit`): toksyczni 23.12, quiz 24.12, bledy 25.12, trzy 26.12, wstep 27.12. Slot 14:00, wszystkie platformy, dodatkowy (10:00/18:00 i 11:00/20:00 bez zmian, bo poranne filmy zapowiadają kartkówkę wieczorem).
- Sukces: >1500 wyśw. i >1% udostępnień. Dwa z rzędu <500 na TikToku = stop testu. W ferie świąteczne wyniki mogą być zaniżone, ocena po 28.12 i ponownie po powrocie do szkoły.
- Błąd kardynalny = 0 pkt za wypracowanie (zasady CKE, formuła 2023); w opisie zaznaczać, że nie każda pomyłka jest kardynalna.
## Vintage Room – przegląd 22.12: rekord konta i większe odstępy

Dane Windsor (cache, odczyt ok. 21:20):
- Mem z klipem Oliwki Brazil „Idealna kurtka tydzień przed wypłatą” (13:00): 8781 wyśw., 94 polubienia, 5 udostępnień, 55% do końca. Rekord konta (poprzedni: 1428).
- Karuzele z muzyką: „Stary kazał mi się wyprowadzić” (16:00) 352 wyśw., 47%; „Mama mówi, że wyglądam jak menel” (19:00) 272 wyśw., 47%.
- 21.12 dla porównania: trzy posty wrzucone co 1,5 godziny (18:00, 19:30, 21:00) mają 31, 14 i 30 wyśw. – nie weszły do puli testowej; „Na dworze -12” (16:00) 392 wyśw., 58%.
- Wejścia na profil: nadal 0 przy każdym poście.

Zmiany 22.12 (na prośbę użytkownika): odstępy min. 3 godziny (25–30.12: 2,5 godziny między 19:30 a 22:00), najwyżej 4 posty dziennie, ostatni post dnia 22:00. Zaktualizowane oba zadania cykliczne.

Wniosek: odstęp 3 godzin przywrócił wejście do puli testowej (3 z 3 postów powyżej 270 wyśw.). Rekord dał znany twórca + ból portfela w napisie + 7,5 s. Następny test: czy memy z klipów 23.12 (Sadownik, Szachta) powtórzą wynik powyżej 1000.

## Vintage Room (22.12, noc): realistyczne rolki, symulacja 300 widzów

- 18 pomysłów na realistyczne scenki + 4 posty kontrolne; 10 grup po 30 widzów odegranych przez modele (`rolki/vintageroom/symulacja/`).
- Najwyżej: 17 jamnik w swetrze z pralki (53% do końca, 31% reakcji, 10% wysyła), 02 ojciec i 19 stopni (52/22/6), 13 czarny sweter i biały kot (43/21/8), 05 ojciec i wiertarki (39/19/6), 14 kurtka za 1400 zł w galerii (39/18/6).
- KALIBRACJA SŁABA: kontrola 19 (prawdziwy rekord konta, 8781 wyśw., 55% do końca) dostała w symulacji tylko 29% i 15. miejsce na 22. Kontrola 21 (karty produktów) słusznie ostatnia. Symulacja odsiewa nudne pomysły, nie przewiduje virala.
- Generowanie: ElevenLabs plan free = brak wideo w ogóle; zdjęcia ~190 kredytów (gpt-image-2.5-sunburst), ale 22.12 o 23:5x limit dzienny wyczerpany (429). Żadna rolka nie powstała.

### Rundy 2 i 3 symulacji (23.12)
- Próg ustalony z góry: ≥45% do końca, ≥20% lajk lub wysłanie, ≥5% wysyła dalej.
- Runda 2 (zdjęcia z filmów stockowych, VR200–VR210; 270 widzów, brakło grupy 46–65): nic nowego nie przeszło.
- Runda 3 (memy na prawdziwych klipach, VR211–VR220; 300 widzów): przeszedł tylko VR213 „Ciocia: a kiedy ślub?” (52/24/6,7). Po teście skrócony z 12 do 6 s i powiększony kadr (uwagi widzów); tej wersji nie testowano ponownie. Najbliżej: VR214 „Ja 27 grudnia” (62/20/3,0), odpadł na wysyłaniu.
- Kontrola: prawdziwy rekord VR97 (8781 wyśw.) dostał 38/15/3,7, czyli nie przeszedłby progu. Symulacja odsiewa słabe pomysły, nie przewiduje zasięgu.

### Runda 4 symulacji (23.12, 00:30, 300 widzów, ten sam próg 45/20/5)
- Klipy wzięte z memów drugiego konta (rolki/2312_v4, 1912_memy5, 2012_memy6), wycięte bez starych napisów.
- Przeszły: VR213 „Ciocia: a kiedy ślub?” w wersji 11 s (64/42/17,0) i VR227 „Babciu, już jadłem” (68/30/9,0). Odpadło 9 pozostałych (VR221–226, 228–230).
- Najbliżej: VR225 „Ona obrażona” (42/18/5,7). Najgorzej: VR228 „Tata w wojsku” (13/3/1), 14 s bez puenty.
- Wzór, który wygrywa: rodzinna sytuacja ze świąt + pytanie/wymówka + bezczelna riposta znanej z freak fightów twarzy, 10–11 s.

### Runda 5 symulacji (23.12, 00:50, 300 widzów, próg 45/20/5, klipy z tury 4)
- Przeszła jedna z 11: VR234 „Kumpel singiel: nie jestem wybredny” (Załęcki, 60,7/26,0/5,0).
- Tuż pod progiem: VR233 „Kupiłem zieloną kurtkę” (Szachta, 46,0/19,7/5,7) i VR238 „Wypłata 5 minut temu” (48/14/1,7). Do poprawy napisu i ponownego testu.
- UWAGA na wiarygodność: ta sama rolka VR227 „Babciu, już jadłem” dostała w rundzie 4 67,7/29,7/9,0, a w rundzie 5 40,0/11,3/1,3 (razem 53,8/20,5/5,2). Jeden przebieg to za mało, zwycięzców trzeba testować dwa razy.

### Rundy 6 i 7 symulacji (23.12, 02:10, po 300 widzów, próg 45/20/5, liczy się średnia z powtórzeń)
- Przeszły: VR252 „Tata: ja bym wygrał Milionerów” (59,7/25,0/6,3, jeden test), VR234 „Nie jestem wybredny” (3 testy, średnio 57,4/28,0/7,0), VR213 „Ciocia: a kiedy ślub?” (2 testy, średnio 52,2/28,0/9,2; w drugim tylko 40/13,7/1,3).
- Wycofany: VR227 „Babciu, już jadłem” (3 testy, średnio 40,4/14,4/3,7), do roboczych na 6.01.
- Tuż pod progiem: „Nie lecę na kasę / BMW” (2 testy, 43,5/21,7/6,0), „Wujek: jak pokonałem pięciu” (43,3/18,7/4,3), „Pożycz stówę” (43,7/13,3/2,3).
- Wniosek: napis musi dokładnie pasować do tego, co mówi osoba w klipie. Sama zmiana napisu przy klipie z metrem w Łodzi podniosła wynik z 31% do 60% do końca.

### Runda 8 symulacji (23.12, 02:25, 300 widzów, próg 45/20/5): tura 4 partia 3
- Nic nowego nie przeszło: opony 46,3/15,0/5,0; państwa-miasta 36,0/14,0/3,0; tata zmienia zdanie 16,0/1,3/0; „było ich pięciu” 40,0/18,7/5,3; „patrzę tylko na charakter”/BMW 44,7/19,7/7,3 (średnio z 3 testów 43,9/21,0/6,4).
- VR252 „Tata: ja bym wygrał Milionerów”: w powtórce 50,0/18,7/5,0, średnio z 2 testów 54,8/21,8/5,7, zostaje 25.12 19:30.
- Wniosek: osoba z napisu musi pasować do osoby w kadrze (widzom przeszkadzało „ja”, gdy mówi dziewczyna, i „mama”, której nie widać).

## Vintage Room (23.12): rundy 9–11 (symulacja 300 widzów)

- Przeszła: VR271 „Mama: mój syn jest zdolny, tylko leniwy” – średnia z 2 testów 63,0 / 28,5 / 8,0 (do końca / reaguje / wysyła). Klip Kolumb = to samo nagranie co „Skąd masz taką kurtkę?”, więc tylko jeden z nich w planie.
- Prawie: VR269 „Mama 10 sekund przed gośćmi” 45,5 / 20,3 / 2,8 (za mało wysyłania).
- Odpadły pozostałe (VR260–VR268, VR270, VR272–VR276).
- Powtórka zaplanowanych: „Ciocia: a kiedy ślub?” 58,7/27,0/4,3; „Nie jestem wybredny” 39,7/16,7/3,3; „Tata Milionerów” 42,3/12,0/3,3 – w tej rundzie wszystkie trzy pod progiem.
- Ważne: prawdziwy rekord konta (Oliwka, 12 681 wyświetleń) dostał w symulacji tylko 19,3/7,3/0,3. Symulacja odsiewa słabe żarty, ale nie przewiduje zasięgu.

## Vintage Room (23.12, 12:45): rundy 12–20 symulacji i podmiany w planie

- Próg bez zmian: 45% do końca / 20% reaguje / 5% wysyła, liczy się średnia z powtórzeń.
- Najlepsza ze wszystkich: VR294 „Kumpel: ja wszystko robię sam” (Kuchenne rewolucje), 3 testy, średnio 67,9/27,9/7,6. Typ na viral, 26.12 12:00.
- Też nad progiem (średnio): VR271 „zdolny, tylko leniwy” 53,2/24,8/7,1 (5 testów), VR234 „nie jestem wybredny” 52,2/25,8/7,3, VR213 „kiedy ślub” 50,0/24,5/6,1.
- Tuż pod progiem: VR308 „same piątki z geografii” 55,7/16,9/5,0; VR287 angielski w CV 51,6/17,0/5,1; VR296 doświadczenie 50,7/19,2/6,0; VR299 tydzień w Anglii 45,5/19,7/7,0; VR284 między świętami 46,8/17,3/3,9; VR309 „jak poszedł egzamin” 42,9/23,7/7,4.
- Memy o kurtkach i „nowej dostawie” wypadają najgorzej (np. lombard 7/0/0, Tusk 27,7/7/0): wyglądają jak reklama. Zostają żarty z życia i mały adres sklepu.
- Podmiany: 26.12 12:00 VR294, 26.12 16:00 VR287, 27.12 19:30 VR284, 29.12 19:30 VR296, 31.12 19:30 VR308, 1.01 19:30 VR299. Stare memy w roboczych 7–8.01, nic nie usunięte.
- Symulacja nie przewiduje zasięgu: prawdziwy rekord (12 681 wyświetleń) dostał w niej tylko ok. 20% do końca. Typowa rolka konta ma 200–450 wyświetleń.

### Rundy 21–22 (23.12, 15:25), klipy z partii 8

- Przeszła: VR314 „Mama wpada na 5 minut” (Kuchenne rewolucje), średnia z 2 testów 48,4/24,5/5,5.
- Tuż pod progiem: VR308 „same piątki z geografii” 55,9/17,7/5,3 (3 testy), VR316 „ja, który właśnie oblałem” 42,5/22,3/7,5 (2), VR311 „dziś tata robi obiad” 46,2/16,8/3,5 (2).
- Odpadły: VR312 nocna zmiana, VR313 kebab, VR315 randka.
- Rozkład dnia (prośba użytkownika): posty równo na całą dobę, 7:00 / 12:00 / 17:30 / 22:30, zamiast co 3 h i długiej dziury w nocy.
- Prawdziwe wyniki: „Idealna kurtka tydzień przed wypłatą” 12 820 wyświetleń; pozostałe z 21–23.12 od 16 do 437.

### Rundy 23–24 (23.12, 15:45), klipy z tury 5, partia 1

- Przeszły (średnia z 2 testów po 300 widzów): VR317 „Mój cały 2026 rok w 10 sekund” 67,0/27,0/5,0; VR321 „Od stycznia biegamy” 47,0/21,7/6,8.
- Odpadły: głupi pomysł, dieta/ryba, zmień twarz, umyte naczynia (po dwa warianty napisu dla trzech ostatnich).
- Klipy z kłótni pracowników (kubek) i o „wiedźmie” pominięte: prywatne osoby w niekorzystnej sytuacji.

### Rundy 25–26 (23.12, 16:00), klipy z tury 5, partia 2

- Przeszła: VR327 „Kiedy chciałeś być miły dla żony” 58,7/24,3/6,8 (2 testy). VR331 „Mama u mnie, odkąd sam płacę za ogrzewanie” 54,0/24,0/6,0 (1 test, czeka na drugi).
- Odpadły: nie dopinam kurtki, kot (2 napisy), „mogę coś powiedzieć”, „goście” (słabszy napis do klipu VR331).
- Prośba użytkownika z 23.12: najlepiej przetestowane rolki idą NAJPIERW, żeby sprawdzić, czy symulacja ma sens. Kolejność: VR294 23.12 23:00, VR317 24.12 11:30, VR327 24.12 16:00. Do sprawdzenia: prawdziwe wyświetlenia tych trzech wobec zwykłych 200–450.

### Runda 27 i kolejność „najlepsze najpierw” (23.12, 17:00)

- VR308 „z geografii miałem same piątki”: 64,0/30,7/11,3, średnia z 4 testów 57,9/20,9/6,8, przechodzi próg.
- VR331 „zimno u mnie”: 40,3/16,0/4,7, średnia z 2 testów 47,2/20,0/5,4, na styk. VR311 „krupnik” 40,0/18,7/3,3, odpada.
- Terminy sprawdzonych rolek: VR294 23.12 23:00, VR317 24.12 11:30, VR327 24.12 16:00, VR213 24.12 21:00, VR308 25.12 7:00, VR314 25.12 22:30, VR321 27.12 12:00, VR331 3.01 16:00.
- Do porównania: prawdziwe wyświetlenia tych rolek (po ok. 24 h) z wynikiem testu i ze zwykłym poziomem 200–450.

### Rundy 28–29 (23.12, 17:10), klipy z tury 5, partia 3 (źródła z ponad 1% udostępnień)

- VR333 „Mąż: pomogę ci przed świętami” 65,7/27,7/10,0 i 55,0/27,3/9,0, średnia 60,4/27,5/9,5. Termin 24.12 7:00.
- VR337 „Tata 5 sekund po tym, jak nakrzyczał na psa” 61,0/30,7/10,0 (ten sam klip ze słabszym napisem, VR336: 50,0/18,0/6,0). Termin 25.12 17:30.
- Odpadły: „kasa z konta w grudniu” (2 napisy), „Tata, gdy wychodzisz zimą” (Tusk: polityk odpycha widzów).
- Nieużyte: „za gruby” (to samo nagranie co VR294), „bambu” (śmiech z akcentu).
- Wniosek: klipy z dużą liczbą udostępnień u źródła, z ruchem na ekranie, wypadają w teście najlepiej.
- Do porównania test kontra rzeczywistość dochodzą VR333 i VR337.

### Rundy 30–31 (23.12, 17:25), klipy z tury 6, partia 1

- VR342 „Mama: kocham was wszystkich tak samo” 56,7/27,0/10,3 i 54,3/24,0/7,3, średnia 55,5/25,5/8,8. Termin 25.12 12:00.
- VR341 „Kumpel: uczyłem się całą noc” 51,3/23,0/10,0 i 53,0/23,0/7,3, średnia 52,2/23,0/8,7. Termin 27.12 7:00.
- Tuż pod progiem: „Wujek: kiedyś trenowałem karate” 44,3/19,7/5,3 (nie wchodzi).
- Odpadły: cena torebki (2 napisy), „Babcia: nic nowego”, „mózg się zawiesi”.
- Nieużyte: „słabe geny” (przytyk do wyglądu), Bieszczady (temat jak VR341).
- Do porównania test kontra rzeczywistość dochodzą VR341 i VR342.

### Rundy 32–33 (23.12, 18:00), klipy z tury 6, partie 2 i 3

- VR347 „Praca po świętach” 63,3/31,3/9,7 i 68,0/33,3/11,7, średnia 65,7/32,3/10,7: NAJLEPSZY wynik do tej pory. Termin 27.12 17:30 (niedziela przed powrotem do pracy).
- VR351 „Małżeństwo w drugi dzień świąt” 50,3/27,0/8,7 i 48,0/24,0/6,0, średnia 49,2/25,5/7,4. Termin 26.12 12:00.
- Odpadły: podryw „tygrysico” (2 napisy), „nic nie przytyłem”, „jeden komplement”.
- Wzór na zwycięzcę: ktoś robi coś niedorzecznego z kamienną twarzą, a napis przenosi to na codzienną sytuację.
- Do porównania test kontra rzeczywistość dochodzą VR347 i VR351.

### Rundy 34–35 (23.12, 18:45), klipy z tury 7

- VR356 „Ty do kolegi, który nic nie robi” 68,0/38,0/15,3 i 62,7/33,3/12,7, średnia 65,4/35,7/14,0: REKORD wysyłania. Termin 23.12 23:00 (pierwsza próba test kontra rzeczywistość), VR294 przesunięta na 26.12 22:30.
- VR358 „Sylwester: obciach czy klasa?” 53,0/28,7/7,7 (1 test, potrzebny drugi). Ten sam klip z napisem „Sylwester po trzydziestce”: 42,0/19,7/3,3, więc napis robi dużą różnicę.
- Odpadły: listonosz, babcia i teściowa w kuchni, żart mamy.
- W VR356 nie pokazujemy twarzy krytykowanego pracownika (klip zaczyna się od Gessler).

### Czaty bez efektów, plan przechodzi na klipy (23.12, 18:55)

- Użytkownik: „tych czatów to nie widać efektów”. Dane z Windsor (21–23.12): 7 czatów-zdjęć miało 16, 33, 243, 254, 394, 404, 437 wyświetleń (średnio 254), 1 udostępnienie, 0 wejść na profil.
- Memy z klipów też bywają słabe (33, 110, 262, 280, 310), ale tylko one dały przebicie: 12 852.
- 26, 27 i 29.12 rano: czaty zamienione na klipy (ogrzewanie, kumpel singiel, „Mieliśmy oszczędzać”); 28.12 17:30 „Angielski w CV”. Zdjęte czaty czekają w roboczych 12–13.01.
- Czaty od 28.12 do 5.01 zostają tylko jako zapchajdziury: podmieniać na klipy, które przejdą 2 testy. Nowych czatów nie robić.

### Rundy 36 i 37 (23.12, 18:57)

- VR358 „Sylwester: obciach czy klasa?”: drugi test 52,0 / 25,3 / 5,7, średnia 52,5 / 27,0 / 6,7. Zaplanowane 30.12 17:30 zamiast czatu „Kolega kupił kurtkę za 2000”.
- VR360 „Moja dieta od stycznia” (Gessler, kr_jedzenie_po_20_konieczne): 61,7 / 29,3 / 8,3 i 53,0 / 26,7 / 7,0, średnia 57,3 / 28,0 / 7,7. Zaplanowane 28.12 12:00 zamiast czatu o bluzie. Widzowie sugerowali wycięcie fragmentu o herbacie.
- Oba czaty czekają w roboczych 13.01.
- Skill „Social Posts Skills – Automations.app”: 15 instrukcji pisania i planowania postów, bez łączenia z kontami, filmów i publikacji. Nie daje nic ponad to, co już działa.

### Rundy 38 i 39 (23.12, 19:15): klipy z tury 8, nic nie przeszło

- 6 klipów, 10 wersji napisu, żadna nie przeszła progu 45/20/5 w dwóch testach. Do kalendarza nic nie weszło.
- VR362 „Mama próbuje mój obiad z TikToka”: 46,3 / 21,3 / 5,7 i 44,7 / 16,3 / 4,3, średnia 45,5 / 18,8 / 5,0 (za mało reakcji).
- Blisko: VR366/VR367 „Już wychodzę!” 44,0 / 20,0 / 7,3 i 42,0 / 17,3 / 6,7; VR370 „Tata opowiada, jak on zdawał prawko” 48,0 / 18,7 / 5,7 (za długi wstęp, puenta późno).
- Napis musi pasować do puenty wprost: „motywacja” do golonki 21,7%, „nie zmuszaj mnie” do żartu o włosku 23,3%.

### Rundy 40 i 41 (23.12, 19:25): klipy z tury 9

- Przeszła tylko VR371 „Mąż szuka masła w lodówce”: 52,7 / 25,7 / 8,7 i 38,0 / 17,7 / 5,7, średnia 45,3 / 21,7 / 7,2. Ledwo nad progiem (drugi test osobno poniżej). Plan: 28.12 22:30 zamiast czatu „nie mam stylu” (czat do szkiców).
- Odpadły: VR375/VR376 teściowa (46,3 / 16,7 / 3,0 i 45,0 / 14,0 / 2,7), VR373/VR378 część planu, VR372/VR379 lubię zakupy, VR374/VR377 szpilki na wsi.
- Klip z rozmazanym lub nic niemówiącym pierwszym kadrem przegrywa (szpilki na wsi).

### Test kontra rzeczywistość (24.12, 13:45, Windsor)

| Rolka | Test: do końca / wysyła | Naprawdę: wyświetlenia / do końca / udostępnienia |
|---|---|---|
| „Kolega, który nic nie robi” (rekord testu, po ok. 15 h) | 65% / 14% | 252 / 12% / 2 |
| „Mój cały 2026 rok” (po ok. 2 h) | 67% / 5% | 255 / 23% / 2 |
| „Mąż: pomogę ci” (po ok. 7 h) | 60% / 9,5% | 277 / 34% / 1 |
| „Zdolny, tylko leniwy” (po ok. 19 h) | 53% / 7% | 267 / 26% / 0 |

- Symulacja mocno zawyża i nie przewiduje, co pójdzie: rekord testu ma najgorsze „do końca”. Nie traktować jej jako prognozy wyświetleń.
- Czaty-karuzele 22–23.12: 252–437 wyświetleń, czyli nie gorzej niż testowane klipy (252–277).
- Jedyny hit: „Idealna kurtka tydzień przed wypłatą”, 13 467 wyświetleń, 7,5 s, 53% do końca. Temat: ciuchy + wypłata.
- Zmiana: krótkie memy (ok. 7 s) o ciuchach i pieniądzach, bez symulacji jako sita. Pierwsze: VR380 „cała wypłata na kurtkę”, VR381 „5 minut po wypłacie”. Jeszcze niezaplanowane.
- VR371 (28.12 22:30) nadal nie wstawiony: Metricool czekał na zgodę w aplikacji.
- Tura 10 klipów (24.12): VR382 „Mama: ile dałeś za tę kurtkę?”, VR383 „Ona: nic mi nie kupuj”, VR384 „Na koncie: 0 zł”. Po 6–8 s, bez symulacji. Razem z VR371, VR380, VR381 czekają na wstawienie za czaty 28.12 22:30, 29.12 12:00 i 22:30, 30.12 7:00, 12:00 i 22:30.

### Wstawione i przesunięte (24.12, 16:15)

- Sześć czatów z 28–30.12 przeniesionych do szkiców (14–15.01.2027), nic nie usunięte.
- Nowe terminy: VR382 „Mama: ile dałeś za tę kurtkę?” 25.12 12:00; VR380 „Cała wypłata poszła na kurtkę” 26.12 17:30; VR383 „Ona: nic mi nie kupuj” 29.12 22:30; VR371 „Mąż szuka masła” 30.12 7:00; VR381 „Ona 5 minut po wypłacie” 30.12 12:00; VR384 „Na koncie: 0 zł” 30.12 22:30.
- Przesunięte na później: „Mama: kocham was tak samo” z 25.12 12:00 na 28.12 22:30; „Mama u mnie, ogrzewanie” z 26.12 17:30 na 29.12 12:00.
- Powód: rolki z 23–24.12 stoją na 250–280 wyświetleń, a jedyny hit był o kurtce i wypłacie. Chcemy szybciej sprawdzić ten temat na prawdziwych liczbach.
- Oba codzienne zadania (13:43 i 21:17) działają teraz bez symulacji jako sita. Dodatkowe sprawdzenie 25.12 o 9:17.

### Test trzech taktyk (od 25.12) i diagnoza (24.12, 21:25)

- Diagnoza z Windsor: 31 postów od 12.12, prawie wszystkie 220–440 wyświetleń, 95–99% z „Dla Ciebie”, widzowie z Polski. Konto nie wygląda na zablokowane; pierwsza partia widzów nie zostaje do końca (12–33%, hit 53%). Komentarzy praktycznie 0. Hit (13,5 tys.) dał tego dnia 31 wejść na profil, kliknięć w link 0 (na koncie osobistym ta liczba może nie być zbierana).
- „Ciocia: a kiedy ślub?” (24.12 21:00): 216 wyświetleń po kilkunastu minutach, 15% do końca.
- Taktyka A: krótkie memy ciuchy + pieniądze (terminy wyżej).
- Taktyka B, nowa: gry ze zdjęciami prawdziwych rzeczy ze sklepu, pytanie o komentarz, muzyka dodawana przez TikToka. `tools/vr_gra.py`, pliki `rolki/vintageroom/gra/`. G4 „Jedna kosztuje 399 zł. Która?” 25.12 17:30; G1 „Masz 200 zł” 26.12 22:30; G2 „6 swetrów” 27.12 12:00; G3 „Zgadnij cenę” 28.12 17:30. Ceny i dostępność ze strony 24.12 ok. 20:30, przed publikacją sprawdzić ponownie.
- Taktyka C: filmy z telefonu użytkownika (czekamy na nagrania).
- Do szkiców (16–17.01.2027) przeniesione: „Tata… pies”, „ja wszystko robię sam”, „od stycznia biegamy”, „Angielski w CV”.
- Zasada: po 4 postach z taktyki decyzja. Żaden ponad 450 i brak komentarzy = odpada.
- Zdjęć *-00, *-glowne, *-model, *-kostka nie używać (poglądowe, wyglądają sztucznie).

### Zgadywanki odrzucone, nowy kierunek (25.12, 02:00)

- Użytkownik: „nikt nie obejrzy zgadywanek”, zdjęcia z podłogi wyglądają źle. Cztery gry w szkicach (18–19.01.2027), nie wracać do formatu.
- W ich miejsce wróciły klipy: 25.12 17:30 „Tata… pies”, 26.12 22:30 „ja wszystko robię sam”, 27.12 12:00 „od stycznia biegamy”, 28.12 17:30 „Angielski w CV”.
- Badanie największych i najszybciej rosnących sklepów: `rolki/vintageroom/RESEARCH_konkurencja.md` (sekcja z 25.12).
- Do skopiowania: 1) historia właściciela jako karuzela, 2) pakowanie paczki, 3) ubrania na człowieku. Wszystkie wymagają nagrań lub zdjęć i faktów od użytkownika. Nie zmyślać historii ani liczby zamówień.

### Kopiowanie układów z USA (25.12, 02:10)

- Użytkownik: brać amerykańskie virale i robić „praktycznie takie same u nas”. Kopiujemy pomysł i układ, nie pliki wideo.
- Źródło: strony hashtagów TikToka (thrifted, reseller, depop, ralphlauren itd.), 181 postów, ok. 110 otwartych.
- Hity z tekstem na ekranie: „me when I sold 3 items on vinted in one week” 492,5 mln, 5 s (xillasm); „10 for $10” w lumpeksie 35,6 mln (thriftedbyeli); „What people think Ralph Lauren is / what it really is” 29,9 mln (studnioo); „when you're packing a depop order and realize you have free will” 16 mln, 5 s (depop_sky); „Open 100kg of vintage clothing with me” 12,6 mln (domno.store); „did you thrift those jeans? …yes, how could you tell” 11,8 mln (jon.klipp); „when your bestie finds something cute at the thrift before you” 10,6 mln, 6 s (melnazari).
- Pierwsze wersje: `tools/vr_pelny.py` (cały ekran, białe pole z czarnym tekstem, 3–5 s, twarz w pierwszej klatce). VR385 „3 rzeczy na Vinted” 25.12 17:30, VR387 „pierwszy sweter Ralph Lauren” 26.12 22:30, VR386 „w lumpie przed kumplem” 28.12 17:30.
- Do nagrania przez użytkownika: pakowanie paczki z żartem, otwieranie worka z dostawą, „co ludzie myślą / czym jest Ralph Lauren”.

### Rozbiór amerykańskich hitów i 11 polskich wersji (25.12, noc)

- Research i tabela oryginał → wersja polska: `rolki/vintageroom/RESEARCH_usa.md`. Generator: `tools/vr_usa.py`.
- Kalendarz: VR388 27.12 12:00, VR389 28.12 12:00, VR391 31.12 7:00, VR395 31.12 12:00, VR392 31.12 22:30, VR393 2.01 7:00, VR396 2.01 22:00, VR398 3.01 10:00, VR394 3.01 22:00, VR397 4.01 16:00, VR390 4.01 22:00.
- „Od stycznia biegamy” przeniesione na 1.01 14:30, „Moja dieta od stycznia” na 2.01 14:30. Zastąpione czaty: szkice od 21.01.2027.

## 25.12.2026 – LekturyWminute: rolki „w rytm” (montaże jak @cctemplatessz)

- Prośba użytkownika: przeanalizować @cctemplatessz i zrobić rolki z takim montażem, różne montaże, z muzyką, treść dowolna, cel: wybić kanał.
- Analiza: 4,4 mln obserwujących, ok. 30 postów dziennie, mediana ostatnich 60 filmów ok. 5,5 tys., 14 z 60 ponad 20 tys., najlepszy 237,5 tys. To puste szablony CapCut (kolorowe karty „CLIP 1, 2, 3”), wyświetlenia robią ludzie używający szablonu. Przenosimy tylko mechanikę: scenka → błysk → cięcia w bit, napisy końcowe, tunel z liter, jedno słowo w bit, mem.
- Kod: `remotion/src/beat/Beat.tsx` (Olowki, Tunel, Slowa, Mozg, Ladowanie), muzyka własna: `tools/beat_muzyka.py` → `remotion/public/beat/*.mp3`. Bit = całkowita liczba klatek przy 30 fps. Pliki: `rolki/beat/BEAT_*.mp4`.
- Nie używać fontu Anton do polskich tekstów: źle rysuje Ś, Ź, Ć. Barlow Condensed 900 jest dobry.
- Plan (wszystkie 4 platformy): 25.12 21:00 mózg, 26.12 21:00 słowa, 28.12 14:00 tunel (127 dni do 4.05.2027, licznik liczony na 28.12, nie przesuwać), 29.12 14:00 ołówki, 30.12 14:00 ładowanie.
- Ocena po 31.12: sukces to ponad 1500 wyświetleń albo ponad 1% udostępnień na TikToku; najlepszy montaż powtórzyć, reszta odpada.
- Wszystkie 10 postów utworzone w Metricool 25.12.


### Rozbiór amerykańskich hitów i 11 polskich wersji (25.12, noc)

- Research i tabela oryginał → wersja polska: `rolki/vintageroom/RESEARCH_usa.md`. Generator: `tools/vr_usa.py`.
- Kalendarz: VR388 27.12 12:00, VR389 28.12 12:00, VR391 31.12 7:00, VR395 31.12 12:00, VR392 31.12 22:30, VR393 2.01 7:00, VR396 2.01 22:00, VR398 3.01 10:00, VR394 3.01 22:00, VR397 4.01 16:00, VR390 4.01 22:00.
- „Od stycznia biegamy” przeniesione na 1.01 14:30, „Moja dieta od stycznia” na 2.01 14:30. Zastąpione czaty: szkice od 21.01.2027.

### Rolki dłuższe, w 4 etapach (25.12, 12:40)

- Użytkownik: nowe rolki od razu zamiast tych, które wychodzą dziś, i „mega krótkie są”. Pojedyncze żarty 3–5 s połączone w historie 14–20 s: `tools/vr_etapy.py`, VR399 „Lumpeks po świętach”, VR400 „Nowa kurtka na zimę”, VR401 „Paczki po świętach”.
- Sceny z tych rolek nie powinny iść równolegle jako osobne krótkie posty (powtórka).
- Doszły VR402 „Po świętach nic nie kupuję”, VR403 „Ona idzie na zakupy”, VR404 „Kupuję nową kurtkę” (10–17 s). Kalendarz: 25.12 17:30 VR399, 22:30 VR400; 26.12 7:00 VR404, 12:00 VR401, 22:30 VR403; 27.12 12:00 VR402. Krótkie VR385–388 idą do szkiców (te same klipy). VR390, 392–394, 396–398 nieplanowane: czekamy na wynik dłuższych.
- Odczyt 25.12 ok. 16:55: „Mama: ile dałeś za tę kurtkę?” 261 wyśw., 53% do końca (tyle co hit), ale 0 polubień, komentarzy i udostępnień; „geografia” 280, 40% do końca. Wniosek roboczy: samo dooglądanie nie wystarcza, brakuje reakcji. Dłuższe rolki (VR399+) jeszcze bez wyników, pierwsza 25.12 17:30; kalendarz bez zmian.

### LekturyWminute: TikTok 4 razy dziennie (25.12, wieczorem)

- Użytkownik: nie rozkładać testów na długi okres, TikTok co 5–6 h, 4 filmy dziennie. Sloty TikTok + Shorts od 26.12: 8:00, 13:00, 18:00, 23:00.
- Nowe montaże: 26.12 13:00 ładowanie, 23:00 słowa; 27.12 13:00 tunel (`BEAT_tunel_128.mp4`, 128 dni, tylko na 27.12), 23:00 ołówki. IG/FB bez zmian (tunel 127 dni zostaje na 28.12).
- Zapas lektur przyspieszony, 2 lektury dziennie od 29.12. Kolejka TikTok/Shorts kończy się 2.01 o 18:00.

## Vintage Room: dwa nowe formaty na zmianę (25.12, wieczór)

- Prośba użytkownika: rolki „w stylu tym co haem” na zmianę z polskimi wersjami hitów z USA, jak najszybciej do testu.
- Co widać w filmach @haemhype: piosenka jest żartem, ogromne słowa 3D dokładnie w rytm, cięcia mniej więcej co sekundę, mocne kolory, przybliżenia na uderzeniach. Rozgrywki CS nie kopiujemy (cudze nagrania).
- Nasza wersja: `tools/vr_remix.py`. Prawdziwe wypowiedzi z klipów dostrojone do melodii, bit [„Sparta” z Mixkit](https://mixkit.co/free-stock-music/trap/) („Mixkit Stock Music Free License”), 16 s, zapętla się. VR420 (lista zakupów), VR421 (pięć worków).
- Głosów i piosenek z ElevenLabs nie używamy: konto jest na planie darmowym, bez prawa do użytku w sklepie.
- VR399 (4 sceny), pierwszy odczyt po ok. godzinie: 88 wyświetleń, 8% do końca, 0 polubień. Format 4 scen schodzi na dalszy plan.
- Próg: po 4 postach z formatu, jeśli żaden nie przebije 450 wyświetleń i nie ma reakcji, format wylatuje.

### Vintage Room: odczyt 26.12, 0:16 (Windsor)

- VR410 „Ja w dniu wypłaty” (wersja z USA, 25.12 22:30): 165 wyświetleń po ok. 1 h 45 min, 8% do końca, średnio 3,8 s, 0 reakcji. Ludzie wychodzą tuż po niemym ujęciu na początku (2,8 s), więc kolejne wersje zaczynać od razu od głosu i miny.
- VR399 „Lumpeks po świętach” (4 sceny, 25.12 17:30): 247, 10% do końca, 0 reakcji. „Mama: ile dałeś za tę kurtkę?”: 262, 52% do końca, 0 reakcji.
- Kalendarz 26.12: 7:00 VR420 (haem), 12:00 VR412 (USA), 17:30 VR421 (haem), 22:30 VR411 (USA).

### Vintage Room: przegląd 26.12, 13:45 (Windsor)

| Rolka | Format | Wyśw. | Do końca |
|---|---|---|---|
| 25.12 12:00 „Mama: ile dałeś” | krótki mem, 7 s | 262 | 52% |
| 25.12 17:30 VR399 | 4 sceny, 14 s | 252 | 10% |
| 25.12 22:30 VR410 | USA + stock | 275 | 6% |
| 26.12 7:00 VR420 | haem, 16 s | 248 | 5% |
| 26.12 12:00 VR412 (po ok. 1 h 40 min) | USA + stock | 215 | 9% |

- Wniosek: nieme ujęcie stockowe na początku i filmy ponad 12 s tracą ludzi najszybciej. Wzór USA działa z prawdziwym człowiekiem i telefonem, nie ze stockiem.
- Zmiana: 27.12 7:00 „Cała wypłata poszła na kurtkę” i 22:30 „Ona 5 minut po wypłacie” zamiast VR400 i VR404 (szkice 27.01.2027). VR402 zostaje 27.12 12:00 jako drugi test 4 scen.
- 26.12 17:30 puste: VR421 nie wstawiona, okienko ze zgodą nie pokazuje się użytkownikowi.

### Vintage Room (26.12, 14:15): stos ciuchów, kopia układu @domno.store

- Użytkownik: rolki ze stocku są słabe, chce kopie hitów 1:1. Bez Pexels i bez stocku.
- Zrobione: `tools/vr_stos.py` (rzeczy wycięte ze zdjęć sklepu, ściągane ze stosu w rytm darmowego bitu Mixkit 370). VR422 = 14 rzeczy obecnych na stronie 26.12, VR423 = 6 rzeczy Ralph Lauren.
- W wersji 1:1 brakuje dłoni i otwierania worka: to musi nagrać użytkownik.
- Cudzych plików z TikToka nie wstawiamy.
- Kalendarz: VR422 26.12 19:00, VR423 27.12 12:00. Do szkiców: VR411 (28.01.2027 10:00) i VR402 (28.01.2027 20:00). 26.12 22:30 celowo puste.
- Test: „stos” zostaje, jeśli któraś z dwóch rolek przebije 450 wyświetleń albo ma wyraźnie więcej komentarzy; inaczej wylatuje.

### LekturyWminute: rolki „w rytm” zrobione od nowa w 3D (26.12)

- Użytkownik: poprzednie montaże „wogole nie sa podobne, sa bardzo nie profesjonalne”. Nowe: sceny 3D z Blendera (`tools/b3d/`), montaż w Remotion (`remotion/src/beat/Beat3D.tsx`: Klasa3D, Stos3D, Slowa3), muzyka `tools/beat_muzyka.py` (olowki3d, tunel3d).
- Klipy pośrednie leżą w `remotion/public/b3d/` (poza repo): zegnaj 240 kl., wspomnienia 320 (render co 2. klatka), ekipa 60 (ostatnie ujęcie tam i z powrotem), stos 366 (360 + 6 powtórzonych na końcu), tunel 240.
- Podmienione w Metricool:
  - `BEAT_slowa_v2`: IG/FB 26.12 21:00, TT/YT 26.12 23:00
  - `BEAT_matura_v2_128`: TT/YT 27.12 13:00; `BEAT_matura_v2_127`: IG/FB 28.12 14:00
  - `BEAT_olowki_v2`: TT/YT 27.12 23:00, IG/FB 29.12 14:00
- Bez zmian (stary montaż): „Ładowanie 2027”, IG/FB 30.12 14:00.
- Uwaga: klatki renderują się nie po kolei, więc każda funkcja `frame(f)` musi sama ustawiać widoczność wszystkich obiektów. Przez to stary ołówek znikał na 150 klatkach.
- Render: ok. 15–20 s na klatkę, cała scena 1–1,5 h; skrypty wznawiają od brakujących klatek.

### Nowy pomysł: kanał CS2 w stylu @haemhype (27.12)

- Użytkownik odrzucił dalsze lektury, nostalgię i chce spróbować kanału z montażami CS2; przysłał 6 filmów @haemhype jako wzór („takie dokładnie z muzom”).
- Wzór: poziomo 16:9, 25–28 s; 10–14 s biegania z nożem i wielkie słowa piosenki w rytm, drop, potem fragi cięte co 0,3–0,8 s, mocne kolory, błyski, obrysy neonowe.
- Próbka: `remotion/src/beat/Cs.tsx` (kompozycja Cs, 60 kl./s, 150 BPM), muzyka własna z ElevenLabs (plan darmowy, sprawdzić warunki przed publikacją zarobkową).
- Klipy do próbki pochodzą ze zbioru Hugging Face `nyuuzyou/cs2-highlights`: CC0 dotyczy tylko metadanych, nie nagrań. Próbki NIE publikować i NIE wrzucać do repo (`remotion/public/cs/` jest w .gitignore). Do publikacji potrzebne własne nagrania/dema albo zgoda graczy.

### Vintage Room: przegląd 26.12, 21:17 (Windsor)

- VR422 „stos” (19:00, po ok. 2 h): 156 wyśw., 6% do końca, średnio 2,6 s, 0 polubień. Ten sam odpływ co VR412 (249, 9%, 2,65 s). Sam stos rzeczy bez człowieka i bez żartu nie zatrzymuje.
- VR420 (haem): 253, 5%, 2 polubienia. VR410: 277, 6%. VR399 (4 sceny): 254, 10%.
- Najlepiej trzyma krótki mem z mówioną puentą: „Mama: ile dałeś” 263, 52% do końca (ale 0 reakcji).
- Najwięcej polubień: „zdolny, tylko leniwy” 15, „Ciocia: a kiedy ślub?” 9.
- Wejścia na profil z filmów: Windsor pokazuje 0 przy każdym z 15 filmów.
- Zmiany: 28.12 12:00 „Na koncie: 0 zł” zamiast VR401; 29.12 22:30 „Ona: nic mi nie kupuj” zamiast VR403 (szkice 29.01.2027). 30.12 zostają 7:00 i 17:30.
- VR423 (27.12 12:00) zostaje jako drugi i ostatni test stosu: wolniejsze tempo i konkretna marka w napisie.

### Vintage Room: czyszczenie planu (27.12, 0:45)

- Użytkownik: „ostatnich tik toków się nie da oglądać”. Po przejrzeniu klatek: okienko na czarnym tle, wszystkie takie same, w wielu żart nie pasuje do obrazu.
- Nowa zasada: klip na cały ekran, twarz w pierwszej klatce, napis zgodny z tym, co pada. Bez okienek na czarnym tle. Najwyżej 2 posty dziennie (12:00 i 19:00).
- Nowe: VR430–VR434 (`tools/vr_pelny.py`), ta sama treść co VR380, VR381, VR383, VR252, VR91, ale cały ekran i prostsze napisy.
- Do szkiców: VR423, VR347, VR284, VR384, VR342, VR331, VR296, VR371, VR358, VR391, VR395.
- Do szkiców także 9 czatów z 31.12–5.01. Szkice zajęte do 8.02.2027 20:00.
- Zostały w starym wyglądzie: 1.01 14:30, 1.01 22:00, 2.01 14:30 (przerobić na cały ekran albo zdjąć).

### Vintage Room: wątki komentarzy (27.12, 1:00)

- Użytkownik przysłał 5 filmów @vintageszafa.pl i napisał „dokładnie takie mi zrób”. Układ: zmyślone komentarze, sklep oznacza kogoś, ten ktoś gasi jednym zdaniem, statyczny obraz ok. 10 s z popularną muzyką.
- Różnica: zamiast prawdziwych osób z odznaką (Rodowicz, Lewandowski, politycy, makowkamusic) wymyślone postacie: Tata, Mąż, Zima, Mama, Dziewczyna, Portfel.
- `tools/vr_kom.py`, pliki w `rolki/vintageroom/kom/`. Publikacja jako jedno zdjęcie z autoAddMusic=true.
- Plan: 19:00 od 27.12 komentarze, 12:00 memy na cały ekran. Porównać po 24 h.
- Zmiana 27.12, 1:15: użytkownik odrzucił postacie Tata, Mąż, Mama („mają być popularne”). Nowe G1–G6: Lewandowski, Ibisz, Małysz, Elsa, Rodowicz, Gessler, zawsze z dopiskiem „parodia”, bez odznaki, bez ich zdjęć; nie chwalą sklepu, rzeczy ze sklepu są przy komentarzu klienta. Bez polityków i Makówki.
- 27.12, 1:20: użytkownik chce „kontrowersyjnych” jak u Vintage Szafy (Lewy, Tusk, Morawiecki, Makówka). Politycy wchodzą (H1, H3, H4): lekka satyra z obu stron, dopisek „parodia”. Makówki jako rozmówczyni nie ma (sprawa prawna wokół parodii), jest tylko motyw jajka (H2).
- Plan: 27.12 H1, 28.12 G1, 29.12 H2, 30.12 H3 (19:00), 31.12 12:00 H4, 31.12 18:00 rolka 2026→2027 (w robocie). Zapas: G2, G3, G4, G5.
- **VR440 „ja wychodzę z 2026”** (9,5 s): własna wersja przysłanego filmu z wybuchem 2026→2027. Kurtka 116 ze sklepu idzie sama do kamery, za nią wybuch i płonące 2027. Render 3D w Blenderze (`bpy` 5.3.1), nie generator AI; skrypty w tools/vr_2027 (tła, postać, ogień, składanie, dźwięk). Nogi: model Soldier z przykładów three.js (Mixamo), podkład: Mixkit 370. Generator wideo ElevenLabs wymaga płatnego planu. Plan: 31.12 18:00.
- Memy w starym wyglądzie z 1.01 i 2.01 są w roboczych (9–10.02.2027). „Tata: Milionerzy” przeniesiony na 1.01 18:00.
- 27.12, 1:40: na życzenie użytkownika znane osoby mają na awatarach prawdziwe zdjęcia (wolne licencje, `kom/img/av/ZRODLA.md`), nadal z dopiskiem „parodia” i bez odznaki. Emotki zniknęły, w wątkach są śmieszne zdjęcia (jajko sadzone, pies, kot). Autora zdjęcia podajemy w opisie posta.
- 27.12, ok. 2:00, życzenie użytkownika: bez słowa „parodia” przy nickach (zostaje „(PARODIA)” w opisie), zdjęcia profilowe z TikToka, muzyka jak u @vintageszafa.pl. Wątki to teraz filmy 12 s z bitem. Jego dźwięki to głównie „oryginalny dźwięk”, czyli cudze fragmenty; Metricool ich nie podepnie, a do pliku ich nie wgrywamy. Zmierzone w 5 przysłanych filmach: 85–104 BPM (jeden 170), dużo basu. Dobrane darmowe bity w tym tempie, każdy post inny. W Metricoolu autoAddMusic=false.

- **CS2, decyzja użytkownika 27.12:** publikować na koncie LekturyWminute (bez nowego konta na razie). Użytkownik potwierdził, że ma zgodę na klipy użyte w `rolki/cs2/CS2_01_jeszcze_jeden.mp4` (wersja 2). Surowe klipy dalej poza repo. Następny wzór: @brunokenn, akcje pro graczy z nickiem na starcie.

### CS2: rolki z pro graczami (27.12)

- Styl @brunokenn: pion 1080x1920, czarne tło, pełny kadr gry na szerokość, metaliczny nick na wejściu, frag na bicie. `tools/cs_pro.py` (montaż + dźwięk; `AUDIO=<katalog>` = tylko dźwięk) i kompozycja Remotion `CsPro`.
- Gotowe: donk (17 fragów, 2 asy), m0NESY (16), ZywOo (16). Gracze potwierdzeni statystykami z HLTV i innych serwisów: donk 20-7 (100 Thieves, BLAST Bounty S2) i as w 11. rundzie z B8 (EWC), m0NESY 26-6 (magic, PGL Astana), ZywOo 30-11 (FUT, BLAST Rivals).
- Źródło klipów: zbiór CounterStrike-25K (Anirudhh Ramesh, CC BY-NC 4.0, udostępniony do niekomercyjnych badań). Trzeba podać autora i nie zarabiać na filmach. Filmów NIE ma w repo ani w planie: czekają na decyzję użytkownika.
- 27.12, 2:40: użytkownik odrzucił bity Mixkit w wątkach („muzyka ma być taka jak w tamtych filmach”). W jego 5 filmach są piosenki z wokalem (rosyjski kawałek, polski rap, „Madison” Kaśki Sochackiej). Wątki idą znów jako JPG z autoAddMusic=true (piosenkę dokłada TikTok); wersji MP4 z bitem nie używać. Dokładny dźwięk da się dodać tylko ręcznie w aplikacji TikTok: autoPublish=false (powiadomienie Metricool), jeśli użytkownik tak wybierze. Podobny wątek @vintageszafa.pl z Duolingo (142 tys.) ma dźwięk tiktok.com/music/-7152781490140416773.
- 27.12, 13:00: użytkownik chce posty co ok. 5 h („tik toki miały być co 5 h jakoś”). Pory: 7:00, 12:00, 17:30, 22:30. Limit 2 dziennie nieaktualny. Nowe wątki I2, I5–I7, I13–I16, G3, G5 w `tools/vr_kom.py`. Teksty bez zdjęć (Nawrocki, Świątek, Szczęsny, Trump, Strasburger, Pudzianowski, Czubówna, Zenek, Ibisz): czekają na zdjęcia, bo TikTok i Wikimedia ograniczały zapytania (429). Zdjęcia CC0/PD znalezione na Commons: „Krystyna Czubowna 2015.jpg” (CC0), „Zenon Martyniuk.jpg” (PD).
- 27.12, 21:20 (Vintage Room, odczyt z Metricoola, TKPO*): Windsor wstrzymał odczyty (plan darmowy = 1 konto, podłączone 4). Filmy z 23–26.12: 251–290 wyświetleń, polubienia 0–15, komentarzy 0. Posty ze zdjęciem i piosenką od TikToka z 22–23.12: 438, 405, 418 i 253, czyli 3 z 4 ponad 400. Hit „Idealna kurtka” 13 602. Mała próba, ale wspiera zdjęcia (wątki) zamiast filmów. Posty z 27.12 (mem 12:00, Tusk i Morawiecki 17:30) nie mają jeszcze liczb.
- 28.12, 9:05 (Vintage Room, Metricool): wątki ze znanymi osobami działają lepiej od filmów. Mentzen (27.12, 22:30) 602 wyświetlenia, 11 polubień, 4 udostępnienia po ok. 10 h; Tusk i Morawiecki (27.12, 17:30) 471 i 8 po ok. 15 h. Mem „Cała wypłata” (27.12, 12:00) 259, 1 polubienie, 1 komentarz. Kolejne posty robić głównie jako wątki. Avatary z TikToka (`VR_TT`) nie są w repo i po wymianie kontenera trzeba je pobrać ponownie. Na wolne pory 1 i 2.01 zrobione I17–I21 (plan w Metricoolu).
- 28.12, 16:35 (Vintage Room): użytkownik nie chce więcej memów z klipami (Wieniawa, wypłata); wątki ze znanymi osobami „lekko lepiej”, bo wychodzą ponad 300 wyświetleń. Od teraz tylko wątki. Memy z 29.12 12:00, 30.12 12:00 i 1.01 17:30 do szkiców, w ich miejsce I22–I24. Zostaje rolka 2026→2027 (31.12, 17:30), bo użytkownik sam o nią prosił.
- 28.12, 16:50: użytkownik: „z mentzen spoko, ale reszta chujowe”, ma być na czasie, śmiesznie i kontrowersyjnie, po konsultacji z agentami. Trzech agentów napisało 42 pomysły, czterech oceniło 38 (średnie: babcia 8,75; paragon 8,25; pierwsza wypłata i Czubówna 8,0; fifa i półka 7,75; brutto, cło, teściowa ok. 7,3; faktura 7,0). Odrzucone jako ryzykowne przez wszystkich: 23, 33, 35. Nowe wątki K01–K14 w `tools/vr_kom.py`, zastępują słabe z planu 28.12–2.01. K07 Nawrocki, K12 Zenek i K14 Kaczyński czekają na zdjęcia na wolnej licencji. Oceny agentów nie przewidują wyświetleń; o formacie decydują liczby z Metricoola.
- Zdjęte teksty zostają w `tools/vr_kom.py` i `rolki/vintageroom/kom/` (G5, H2–H4, I5–I7, I13–I16, I18–I21, I23, I24).
- 28.12, 17:00: druga tura (K15–K20) na sylwestra i 1–2.01, oceniona przez dwóch agentów. Plan: 28.12 17:30 I22, 22:30 K01; 29.12 K06, K04, K02, K05; 30.12 K03, (12:00 WOLNE), K09, K11; 31.12 K18, K08, rolka 2026, K19; 1.01 K15, I17, K13, K17; 2.01 K16, K10, K20, (22:30 WOLNE). Na wolne miejsca: K07 Nawrocki (lista zakupów, 30.12) i K12 Zenek (była o północy, 2.01), gdy będą zdjęcia na wolnej licencji (Wikimedia zwraca 429, próbować rzadko); autora podać w opisie.
- 28.12, 21:17 (przegląd): Metricool pokazuje te same liczby co rano (Mentzen 602, Tusk i Morawiecki 471, filmy z 24–27.12: 255–292), postów z 28.12 jeszcze nie ma; Windsor wstrzymany limitem. Bez zmian w planie, bo brak nowych danych. Mentzen celowo dwa razy dziennie 28.12 i 30.12: użytkownik wskazał go jako jedynego dobrego. Zdjęcia Nawrockiego i Zenka: Wikimedia dalej 429. Jeśli 29.12 o 13:43 dalej brak, na 30.12 12:00 dać inny nowy tekst z osobą, której zdjęcie już jest.
- 28.12, 23:50: użytkownik chce więcej polskich polityków i Makówki oraz analizę Vintage Szafy. **Co tam śmieszy** (profil + 6 przysłanych filmów): Nawrocki „ewa makówka lata mi jajo mp3 na dzwonek za darmo” → „karol lupka jest u góry” → „marcel usuń mi to”; Morawiecki/Tusk „mati dzwoń do donka” → „nie odbiera” → „zablokowałem”; Rodowicz „ja już siedzę w jaju”; Lewandowski „robert pożycz jednego z kadry”; zmyślone powiadomienia od Makówki (334,4 tys. i 163,9 tys.). Mechanizm: polityk pisze PIERWSZY jak wujek w internecie, sklep mówi „karol/mati/donek/sławek”, politycy mają kosę między sobą, puenta 1–4 słowa z bieżącej sprawy.
- **Makówka:** tylko jako temat (jajo, nucenie, drogeria), bez jej konta, zdjęcia i wypowiedzi. Zapowiada kroki prawne i pisze, że czuje się zastraszana; Vintage Szafa pokazuje zrzut jej skargi o użycie do marketingu (prawdziwość niesprawdzona).
- Wątki L01–L08 (3 jurorów, 20 pomysłów) zaplanowane: 29.12 7:00 L05, 12:00 L01, 17:30 L02, 22:30 K02; 30.12 7:00 K03, 12:00 L06, 17:30 L04, 22:30 L08; 31.12 7:00 L03, 12:00 K08, 17:30 rolka 2026, 22:30 L07; 1.01 7:00 K15, 12:00 I17, 17:30 K06, 22:30 K17; 2.01 7:00 K16, 12:00 K10, 17:30 K20, 22:30 K11. Zdjęte z planu, obrazki w repo: K04, K05, K09, K13, K18, K19.
- L09–L12 (Kaczyński) napisane i dobrze ocenione, czekają na zdjęcie: nie ma konta na TikToku, a Wikimedia odrzuca pobieranie (polityka robotów), tam nie próbować ponownie. Nawrocki: zdjęcie z @nawrocki25 (zweryfikowane, 833 tys.).
- 29.12, 11:40: 11 nowych wątków M01–M11 (24 pomysły, 3 jurorów), w 5 pada Makówka i jej piosenka z nazwiska (M01–M05), ona sama dalej nie pisze. Plan pełny do 4.01 (22:30 4.01 = K03 do założenia, jeśli brak).
- Użytkownik podał kod rabatowy **TIKTOK10** (wysokości rabatu nie podał, nie pisać „10%”). Jest w opisie każdego posta („link w bio, kod TIKTOK10”), a mała linijka „vintageroom.pl · kod TIKTOK10” na co drugim obrazku (pliki *_kod.jpg): L01 M02 M04 L04 K08 M01 K06 K10 K11 M06 M03 M05 K03. Porównać zasięg z wersjami bez linijki.
- Odstępy: 7:00, 12:00, 17:30, 22:30 (5–5,5 h, w nocy 8,5 h). Dane: przy odstępach ok. 2 h (21.12) było 18–35 wyświetleń, przy 5 h wątki mają 301–656. Pora dnia bez wyraźnego wpływu (wątki: 7:00 509; 17:30 485, 301; 22:30 656, 390).
- Tworzenie nowych postów w Metricoolu potrafi wisieć ok. 10 min i restartować sesję: zakładać po jednym, po restarcie sprawdzić plan. Edycja istniejących działa od ręki.
- 29.12, 11:40: 4.01 22:30 (K03) założone, plan pełny. Przekazanie do nowego czatu: PRZEKAZANIE_VINTAGEROOM_2912.md.

## 29.12.2026 – LekturyWminute: długie filmy na YouTube, TikTok bez lektur
- Decyzja użytkownika: Instagram = rolki, YouTube = długie filmy + rolki (Shorts), na TikToku żadnych lektur (konto będzie o czymś innym). TikTok zdjęty ze wszystkich zaplanowanych postów.
- Długie filmy: `tools/yt_dlugi.py`, pliki `rolki/yt_lektury/dlugie/YT_*.mp4` (matura_klasyka 9:58, podstawowka 8:02, matura_cz2 7:36, wszystkie16 14:03). Plan: 29.12, 30.12, 2.01 i 3.01 o 16:30.
- Shorts z 8:00 przesunięte na 10:00 (dzienny limit wgrywania Metricool na YouTube).
- Błędy w tekście lektora do poprawy: Kordian (15 lat ≠ rok 1799), Zemsta (nikt nie strzela do murarzy), Chłopi (bitwa o las pod koniec zimy).

### Zapas do 22.01.2027 i poprawki (29.12, po południu)
- Poprawione teksty, głos i obraz: Chłopi, Zemsta, Kordian (też kartkówka), Ferdydurke; podmienione w kalendarzu. Stara, błędna wersja „Chłopów” wyszła na YT 29.12 o 13:00 (poprawiona: Short 4.01 10:00).
- 16 nowych lektur, 32 rolki `rolki/lektury/v2/LEK_<nazwa>_min|_kart.mp4`: 7–22.01, codziennie 11:00 streszczenie i 20:00 kartkówka, jeden post na YT + IG + FB. Teksty: `tools/lektury_2027.py`, lektor: `tools/lektury_edge.py`.
- Nowe długie filmy (YT, 16:30): 4.01 matura_cz4, 6.01 sprawdzian_cz2, 9.01 matura_cz3, 12.01 klasy46, 14.01 pytania_matura, 17.01 romantyzm, 19.01 pytania_podstawowka, 22.01 dramaty.

## 30.12.2026: nowa seria „Sąsiad wierci” na TikToku konta lektur (Metricool 8412339)
- Właściciel zmienia TikToka lekturywminute na „Sąsiad wierci” (profilowe: kot Prezes). Filmy o lekturach na TikToku ukryte („Tylko ja”), nic nie usunięte. YouTube, Instagram i Facebook z lekturami bez zmian. Nie planować tam lektur na TikToka.
- Odcinek 1: rolki/sasiad_wierci/SW01_1_stycznia_7_00.mp4 (45 s, Voyage Voyage – Electro Edit w pliku). Kod: Claude-montaz/narzedzia/sasiad_wierci.
- Odcinek 2: rolki/sasiad_wierci/SW02_prezent_konsola.mp4 (38 s; kot Prezes jako prezent, karp z Wodociągów). Wstawiany 30.12 na TikToka od razu po zrobieniu, na prośbę właściciela; kolejne odcinki tak samo.
- Odcinek 3: rolki/sasiad_wierci/SW03_koleda.mp4 (33 s; ksiądz po kolędzie, Ty udajesz lodówkę). Wstawiany 30.12 na TikToka od razu po odcinku 2.
- Odcinek 3, nowa wersja: rolki/sasiad_wierci/SW03b_lodowka.mp4 (40 s; nowy początek i zakończenie), TikTok 30.12 o 18:30. Stara SW03_koleda.mp4 ukryta na TikToku, nie publikować ponownie. Odstęp między odcinkami min. 7 h.
- Odcinki na zapas (30.12): SW04_paczka.mp4 (30 s) TikTok 31.12 9:00; SW05_zebranie.mp4 (31 s) 31.12 17:00; SW06_woda_3_w_nocy.mp4 (34 s) 1.01 12:00. Pliki w rolki/sasiad_wierci/.
- 2.01.2027, ok. 3:00 (Vintage Room, Metricool, na zlecenie Kacpra): zaplanowane 11–17.01 po 4 posty (7:00, 12:00, 17:30, 22:30): 19 nowych wątków W01–W19 (`tools/vr_parodia.py`, `rolki/vintageroom/parodia/`) i 9 dawnych szkiców (dymki czatu) na 12:00 i 17:30. 6 szkiców świątecznych zostaje szkicami. 2–10.01 bez zmian. Plan od 18.01 jest do zrobienia.
