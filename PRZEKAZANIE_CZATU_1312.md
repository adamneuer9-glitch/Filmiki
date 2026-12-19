# Przekazanie do nowego czatu (stan na 13.12.2026, ok. 02:00)

Przeczytaj też `PROJEKT.md` (opis projektu) i `rolki/inspiracje/INSPIRACJE.md` (wzory od właściciela).

## 1. Konta i dostęp
- **Metricool** (strefa czasowa Europe/Warsaw):
  - `8412694`: główne konto **@vint3dziaarzz**. TikTok, Instagram, YouTube (kanał UCUQ3cKQL4zWXqSmJFv-OMEQ).
  - `8411775`: **drugie konto**, dawniej „VintedTips”. Od 12.12 TikTok „Vint3dziarzz_2” **@vint3dziarz0**, Instagram vintedtips7, YouTube UC6b1DYOhmZvvFilBA9qBz8g.
  - `8412339`: LekturyWminute.
  - `8412651`: oszczedzajmadrze.
- **Windsor** (`tiktok_organic`, okres próbny daje tylko ostatnie 30 dni):
  - @vint3dziaarzz `_000tqumVShrO7T_sdQgZStd9qs3tPn8mCvt`
  - drugie konto `_0002nlkGqpj8jRgOW-Dg4H4IgIbhrQVlvGd`
- **Repo** `adamneuer9-glitch/Filmiki`, gałąź robocza **`claude/social-media-posts-reels-n8d1nk`**.
  - Przed push zawsze `git fetch` + `merge`, bo inne sesje też tam pushują.
  - Pliki do Metricool podajemy linkiem: `https://raw.githubusercontent.com/adamneuer9-glitch/Filmiki/<SHA>/<ścieżka>`.
- **ElevenLabs**: głos właściciela „Kapi” (klon). Stutters sprawdzać przez Scribe (`creative_transcribe_audio`), bo Whisper ich nie łapie.
- **Azure TTS** (lektor F0): klucz tylko w sekretach środowiska. Nigdy nie prosić o wklejenie kluczy.
- Sieć w chmurze blokuje TikTok, IG i YT. Takie rzeczy robi **czat lokalny na komputerze użytkownika**: daję mu polecenie przez `spawn_task`, a użytkownik odsyła zip.

## 2. Stałe zasady od użytkownika
- Pisać **krótko, w punktach, po polsku**. Użytkownik nie jest programistą.
- Każda rolka idzie na **TikTok + Instagram Reels + YouTube Shorts**. **Max 3 TikToki dziennie** na konto.
- **Nigdy nie zaznaczać AI**: `isAigc=false`, Instagram `isAiGenerated=false`, YouTube `isAiGeneratedContent=false`.
- Kwoty tylko z **prawdziwych zamówień** (zrzuty w `rolki/ekrany_wlasne/`).
- **Niczego nie usuwać.** Posty przestawiać na szkic, pliki przenosić do scratchpada. Nie ruszać posta, gdy do publikacji zostało mniej niż 30 min.
- Zamazywać cudze loginy i twarze w zrzutach z Vinted.
- Na drugim koncie **nie używać** nazwy ani hasztagu VintedTips. @vint3dziaarzz / vint3dziarz wolno.
- **Koniec formatu „Nikt tego nie wpisuje”.**
- Nie pisać, że okazja jest tania, bo ogłoszenie jest w obcym języku (Vinted tłumaczy).
- W rolkach z głosem właściciela **pokazywać na ekranie to, o czym w danej chwili mówi**.
- Miniatury YouTube w stylu „twarz + duża liczba”, szablon w `tools/yt_miniatury_nowy_styl/`.
- **13.12, aktualne życzenie: „narazie nie wstawiaj tylko je pokaz”.** Nowe rolki najpierw pokazać, planować dopiero po zgodzie. Ostatnie `createScheduledPost` użytkownik odrzucił.
- **Memy:**
  - NIE ze stocków (Mixkit/Pexels).
  - NIE z dokładaną muzyką z repo („okropna muzyka”).
  - NIE same napisy na czarnym tle ani same zrzuty aplikacji („widać, że AI lepiło”).
  - Działają prawdziwe ujęcia, ludzie, miny, paczki, gotówka. Muzykę użytkownik dodaje sam w TikToku.
- **Memy z cudzymi postaciami** (Najman, Pudzian, Załęcki itd.): użytkownik zdecydował, że robimy.
  - Kadrować zamiast rozmywać.
  - Ostry obraz.
  - **Klipy nie za krótkie i nie urwane na końcu**, zostawić reakcję po puencie. Najman jest „czasem dobry”.
- **Napisy w stylu TikToka** (nie „gołe białe”): białe zaokrąglone ramki, czarny pogrubiony tekst, ważne słowa na czerwono (254,44,85), kolorowe emoji, wjazd z dołu.
  - Strefa bezpieczna: napis od **y=330** w 1080×1920 (górny pasek TikToka), boki ok. 95 px.
- Inspiracje przysłane przez użytkownika zapisywać w `rolki/inspiracje/` + wiersz w `INSPIRACJE.md`.

## 3. Narzędzia (tools/)
- `memy_postacie.py`: P1/P2/P4 z cudzych TikToków.
  - Kadr bez starego napisu, `cap_png()` (napisy w stylu TikToka), `upscaled()` (AI-ostrzenie).
- `memy_postacie_1312.py`: memy z zipu klipów (16:9).
  - Kadr 4:3 na mówiącego albo pełne 16:9, napis nad klipem, loudnorm.
  - Uruchomienie: `python3 tools/memy_postacie_1312.py <folder_z_klipami> [numery]`.
- `esr_onnx.py`: Real-ESRGAN (realesr-general-x4v3) bez torcha, przez onnxruntime. Wagi `esr.pth` (z releasu GitHub) w scratchpadzie, w razie potrzeby pobrać ponownie.
  - Uruchomienie: `esr_onnx.py wagi.pth in_dir out_dir`. Około 3–6 s na klatkę.
- `yt_kompilacja.py`: składa pionowe rolki w poziomy film YT z rozdziałami (YT6).
- `reels_insp_1312.py`: I1/I2. **Odrzucone przez użytkownika, nie używać tego stylu.**
- `chat_reel.py` + `remotion/src/Czat.tsx`: fałszywy czat w stylu @vintageszafa.pl (CZ1–CZ3).
- `anim.py`: `font(size, bold)`, wspólne czcionki.

## 4. Stan rolek i postów

### Główne konto 8412694
- **YT6** „Ban na Vinted, zablokowana kasa i oszustwa – 8 rzeczy…”: YouTube, 13.12 16:00, miniatura K1.

### Drugie konto 8411775

| Co | Kiedy | Metricool id / uuid | Stan |
|---|---|---|---|
| CZ3 (czat, „obserwuję vint3dziarza”) | 13.12 13:00 | – | zaplanowane |
| weryfikacja | 13.12 21:30 | – | zaplanowane |
| podróbki | 14.12 13:00 | – | zaplanowane |
| P1 gość z podcastu „paczka 3 tygodnie” | 14.12 16:30 | 465691887 / -5602606964780022511 | zaplanowane, **stara wersja pliku** (SHA 9e0fd1e4) |
| P2 rudy „gangster” „150 sprzedaży” | 14.12 20:30 | 465691927 / 478387180763496457 | zaplanowane, stara wersja |
| P4 obiad przed/po | 15.12 17:00 | 465691975 / -774164399860658745 | zaplanowane, stara wersja |
| P3 raper | 13.12 16:30 | 465676261 / 2385197314025212855 | SZKIC (napis na twarzy) |

- Ostrzejsze (AI) wersje P1, P2 i P4 są w repo (`rolki/1212_postacie/`, commity 3d3e6a7 i następny).
- **Do zrobienia po zgodzie:** podmienić media w 3 postach (zachować tekst, godziny, ustawienia; Metricool zmienia id, uuid zostaje).
- Starą wersję P2 (biały napis) użytkownik wrzucił sam na TikTok. Uwagi: ucięty napis, słaba ostrość.

### Gotowe, niewstawione
- `rolki/1312_postacie/M02…M18`: 13 memów z klipów od użytkownika (Pudzian, Materna, Simlat, Kulesza, Boxdel, Adamek, Lil Masti, Najman).
  - Opinia użytkownika: **„za krótkie”, część urwana na końcu**.
  - Czekamy na nowy zip z dłuższymi klipami, potem zrobić od nowa.
- `rolki/1312_insp/I1, I2`: **odrzucone** (muzyka, „AI lepiło”). Nie wstawiać.

## 5. Polecenia dla czatów lokalnych (spawn_task) – czekają na wyniki
- **„Zbierz więcej klipów i aktualnych viralów na memy”**: 40–60 klipów 6–15 s, bez urwań, Najman, aktualne virale (np. „makówka”). Wynik: `Pulpit\Filmy\memy_postacie_2.zip`.
- **„Zbierz materiały pod TikToki z inspiracji”**: kolaż chłopaki/mężczyźni, nocna jazda, tłum w lumpeksie, sigma, reakcje, butelka, paczkomat, lista dźwięków. Wynik: `Pulpit\Filmy\inspiracje_material.zip`.
- **„Codzienne dymy i akcje”**: osobne narzędzie w stylu @fullshoty (FAME MMA, cytat + prześmiewcza piosenka, np. „Mija wiele lat”, Love Theme). Wynik: `Pulpit\Filmy\dymy\`. Poza tematyką Vinted.
- Wcześniej: analiza @vintageszafa.pl, w pliku `rolki/1212czat/vintageszafa_analiza.md`.

## 6. Pomysły czekające na nagrania właściciela (szczegóły w INSPIRACJE.md)
- Powiadomienie Vinted „czemu wysłałeś pustą paczkę?” + „Bo w minutę wszystko może się zmienić”. Potrzebny zrzut ekranu blokady z powiadomieniem.
- „Sprzedawanie na Vinted jest trudne” → budzik 6:00 „Praca” → „dobra, siadam do pakowania”.
- „Kupujący, kiedy paczka w końcu przyjdzie” (z foliopakiem).
- „Kiedy wypłata z Vinted wpada na lekcji…” + przebitka z wybuchem.
- Nocą przy paczkomacie z górą paczek: „A miałem tylko dorobić na nowe najki”.
- „Idź do pracy / Ucz się / Zacznij sprzedawać” z prawdziwą reakcją właściciela: głowa w dół, potem radość.
- Kolaż „Mężczyźni tej zimy” z prawdziwych zdjęć: paczki, gotówka, powiadomienia.

## 7. Wiedza z danych (szczegóły w pamięci Claude i w PROJEKT.md)
- Hity @vint3dziaarzz to głównie The North Face (kurtka 76 zł, 114 tys. wyświetleń).
- @vintageszafa.pl urósł na fałszywym czacie 9–10 s z puentą; nazwę marki wplata w dialog.
- Liczy się retencja w pierwszych 2 s. Sam montaż nie zmieniał wyników.
