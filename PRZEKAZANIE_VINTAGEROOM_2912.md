# Vintage Room: przekazanie do nowego czatu (29.12.2026, 11:40)

## Co to jest
- Sklep vintageroom.pl (Shoper): używane markowe ubrania, każda rzecz w 1 sztuce. Polo Ralph Lauren oraz outdoor (The North Face, Peak Performance, Haglöfs). InPost 14,99 zł, zwrot 14 dni, BLIK/karta.
- TikTok **@vintageroom4**, link do sklepu jest w bio. Metricool blogId **8412651**. Windsor `tiktok_organic`, konto `_000EQIXQSx0A-2w1uGEG0Wqm2ntMQgv8eqH`.
- Repo adamneuer9-glitch/filmiki, gałąź `claude/social-media-posts-reels-n8d1nk`. Inne czaty też na nią wypychają: najpierw fetch i rebase. Pełna historia: PROJEKT.md.
- Cel: wyświetlenia → wejścia na stronę → zakupy i stali klienci.

## Jak rozmawiać z użytkownikiem
- Po polsku, krótko, w punktach (ma ADHD, nie jest programistą). Na końcu każdej odpowiedzi sekcja „Raport”: dziś, jutro, co zrobić ręcznie.
- Użytkownik chce, żeby poprawki treści i planu robić samemu i opisać po fakcie. Mówi wprost, gdy coś jest słabe. Teksty żartów konsultować z agentami (autorzy + osobni jurorzy); ich oceny nie przewidują wyświetleń.

## Format, który teraz robimy
- Wątek komentarzy jak u @vintageszafa.pl: jedno zdjęcie JPG 1080x1920, `autoAddMusic=true` (piosenkę dobiera TikTok). Generator: `tools/vr_kom.py`, gotowe pliki: `rolki/vintageroom/kom/`.
- Co śmieszy: polityk pisze pierwszy jak wujek w internecie, sklep mówi do niego „karol”, „mati”, „donek”, „sławek”, politycy docinają sobie nawzajem, puenta ma 1–4 słowa. Prosto, na czasie, lekko kontrowersyjnie, z obu stron sceny.
- Użytkownik najbardziej lubi Mentzena; chce więcej polityków i Makówki z piosenką „Dom” („lata mi jajo”).
- Makówka jest tematem (nazwisko, piosenka), ale sama nie pisze: bez jej konta, zdjęcia i zmyślonych słów. Zapowiada kroki prawne.
- Odrzucone przez użytkownika: memy z klipami, dymki czatu, zgadywanki, filmy stockowe (Pexels), stos ciuchów, własne bity, postacie Tata/Mąż/Mama, emotki na avatarach, „parodia” przy nicku.
- Wyjątek: rolka „Ja wychodzę z 2026”, 31.12 17:30, zostaje.

## Granice
- „(PARODIA)” w opisie posta, bez znaczka weryfikacji, kwestie tak absurdalne, że nikt nie weźmie ich za prawdziwe, znane osoby nie chwalą sklepu. Bez zarzutów o prawdziwe przestępstwa.
- Bez małoletnich, osób prywatnych w kłótniach, żartów z wyglądu i akcentu.
- Zdjęcia tylko ze zweryfikowanych kont TikTok albo na wolnej licencji (wtedy autor w opisie, `kom/img/av/ZRODLA.md`). Wikimedia odrzuca automat, nie ponawiać.
- Cudzych piosenek nie wgrywać w plik. Konkretny dźwięk tylko ręcznie w telefonie (autoPublish=false, powiadomienie z Metricoola).
- Nie zmyślać cen, opinii ani sprzedaży, nie obiecywać „oryginał 100%”. Nie namawiać ludzi z Vinted do zakupu poza Vinted. Logo marek nie używać jako własnego. Portfele Prada i YSL tylko na stronie.
- isAigc=false przy tych obrazkach. Niczego nie usuwać: zdjęte posty przenosić do szkiców.
- Tekst w strefie x 110–860, y 250–1450.

## Rytm i dane
- **7:00, 12:00, 17:30, 22:30**, najwyżej 4 dziennie; w nocy 8,5 h przerwy. Ta sama osoba najlepiej nie częściej niż 2 razy dziennie.
- Wyświetlenia (Metricool, 29.12 ok. 11:20): Mentzen podwyżka 656, Małysz „wieje” 509, Tusk i Morawiecki 485, Mentzen babcia 390, Mentzen sweter 301. Filmy zwykle 254–294. Rekord 13 635 (klip „Idealna kurtka”, 22.12 13:00).
- 21.12 przy odstępach ok. 2 h było 18–35 wyświetleń. Wyraźnie najlepszej godziny nie widać, próba jest mała.
- Windsor stoi (darmowy plan: 1 konto, podłączone 4), więc nie ma czasu oglądania. Liczby brać z Metricoola: getAnalyticsDataByMetrics, TKPO02, TKPO05, TKPO07–TKPO10.

## Kod TIKTOK10
- W opisie każdego posta od 29.12 12:00: „Vintage Room, link w bio, kod TIKTOK10”. Wysokości rabatu użytkownik nie podał, więc jej nie pisać.
- Test: na 13 obrazkach jest też mała linijka „vintageroom.pl · kod TIKTOK10” (pliki `*_kod.jpg`, lista `KOD` w generatorze). Porównać zasięg z obrazkami bez niej.
- Nie sprawdzono, czy kod działa w koszyku. Oznaczenie „własna marka” (commercialContentOwnBrand) jest wyłączone; TikTok wymaga go przy promowaniu własnego sklepu. Decyzja należy do użytkownika.

## Plan w Metricoolu (wszystko wychodzi samo)
| Dzień | 7:00 | 12:00 | 17:30 | 22:30 |
|---|---|---|---|---|
| 29.12 | kurtka w L (opublikowane) | L01 urząd skarbowy* | nazwa partii | M02 Siri i makówka* |
| 30.12 | M04 makówka na czekanie* | trzeci dzień jajo | L04 drogeria* | polityk roku |
| 31.12 | jajo nad Toruniem | K08 12 zł do wypłaty* | rolka 2026 | życzenia dla Karola |
| 1.01 | M01 tekst makówki* | 20 zł w kurtce | K06 półka* | M10 setka |
| 2.01 | M08 po 22 | K10 teściowa* | ryż po sylwestrze | K11 faktura* |
| 3.01 | M06 klucze* | M11 wolny dzień | M03 ile pokoi* | paragon |
| 4.01 | M07 KSeF | M05 telemark* | M09 ktoś puka | K03 pierwsza wypłata* |

\* = kod widać też na obrazku. Przed zmianą zawsze sprawdzić plan na żywo, id zmienia się po każdej edycji.

## Technika
- Generowanie: `VR_TT=<katalog z avatarami> python3 tools/vr_kom.py <początek nazwy>`.
- Avatary z TikToka nie są w repo (jest publiczne) i trzeba je pobrać od nowa: `python3 -I tools/tt_profil.py <katalog> <nick>`, potem zmienić nazwę na `<osoba>.jpg`, jak w generatorze. Konta: donald_tusk, mateuszmorawieckipl, slawomirmentzen, nawrocki25, _rl9, adammalyszofficial. Przy 429 odczekać, nie obchodzić.
- Kaczyński: teksty L09–L12 są gotowe, brakuje zdjęcia, którego można użyć.
- Posty: createScheduledPost z linkiem raw.githubusercontent.com na konkretny commit; zakładać po jednym (potrafi wisieć) i po przerwie sprawdzić plan, żeby nie zrobić duplikatu. updateScheduledPost wymaga pełnej treści, `draft:true` = szkic.
- Pola posta: providers tiktok, autoPublish true, privacyOption PUBLIC_TO_EVERYONE, autoAddMusic true, isAigc false, strefa Europe/Warsaw.

## Zaplanowane zadania starego czatu
- `trig_016xt6b7dVwK1qdTBUHnmBvb` (13:43) i `trig_015x3RRgZ73zwTBGb6Y73R13` (21:17) budzą stary czat. Nowy czat zakłada własne odpowiedniki, a dopiero potem wyłącza te dwa (enabled=false), żeby dwa czaty nie zmieniały planu naraz. Inne zadania zostawić.

## Co dalej
1. Po 24 h porównać wątki: osoba, temat, z kodem i bez na obrazku.
2. Najlepsze powielić w 2–3 wersjach, najsłabsze podmienić.
3. Od 5.01 plan jest pusty: przygotować kolejne wątki.
