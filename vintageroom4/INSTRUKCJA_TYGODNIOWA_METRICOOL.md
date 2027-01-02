# Instrukcja tygodniowa: jeden tydzień Vintage Room do Metricoola

**Zasada:** raz w tygodniu wrzucamy jeden tydzień, czyli 28 postów (7 dni po 4). Nigdy więcej do przodu. Reszta czeka w plikach.

**Kiedy:** w niedzielę na tydzień od poniedziałku. Pierwszy raz: **17.01 na 18-24.01**. Od 27.03 w sobotę. Terminy wszystkich tur są w `INDEX_PACZEK_2027.md`, w tabeli „Kiedy wrzucać”.

## Kacper: ok. 5 minut

1. **Otwórz** `INDEX_PACZEK_2027.md` i znajdź pierwszą turę bez odhaczenia.
2. **Zajrzyj** do wiadomości o osobach z memów. Jeśli któryś żart jest nie na miejscu, dopisz go w „Pomiń”.
3. **Wyślij botowi** tę wiadomość, z datami tury i numerem paczki:

```text
Zaplanuj w Metricoolu turę Vintage Room: [18.01-24.01], paczka nr [1].
Pomiń: [nic].
Zrób to według vintageroom4/INSTRUKCJA_TYGODNIOWA_METRICOOL.md z gałęzi claude/dreamy-fermi-g7uf61. Niczego nie usuwaj.
```

4. **Gdy bot skończy,** otwórz kalendarz w Metricoolu i sprawdź: 4 posty każdego dnia, ostatni dzień tury to koniec kolejki, obrazek i podpis pasują do siebie (wystarczą 2-3 posty).

Pięć minut to Twój czas. Bot zakłada posty po jednym, więc jemu zejdzie dłużej.

## Bot: krok po kroku

1. Pobierz posty już zaplanowane na dni tury (marka oszczedzajmadrze, blogId **8412651**).
2. Weź z paczki tylko posty z datami tury. Ma ich być **28** (w turze 22-27.03: **24**).
3. Termin zajęty przez inny post: **nie dodawaj drugiego**, zapisz go do raportu. Szkice się nie liczą.
4. Zakładaj po jednym: data, godzina, link do zdjęcia, tytuł i podpis **bez zmian**.
5. Ustawienia: tylko TikTok, strefa Europe/Warsaw, publikacja automatyczna, nie szkic, widoczność publiczna, muzyka automatyczna.
6. Po błędzie albo przerwie najpierw sprawdź, czy post się nie zapisał. Dopiero potem ponów.
7. Na końcu pobierz plan jeszcze raz i policz posty. Odhacz turę w `INDEX_PACZEK_2027.md`.
8. Napisz raport: ile dodanych, ile pominiętych i dlaczego, data ostatniego posta.

**Bot nigdy:** nie usuwa postów, nie zmienia cudzych, nie wrzuca dwóch tur naraz.

## Najpierw zapytać Kacpra

- **26.03** Wielki Piątek, **28.03** Wielkanoc, **10.04** rocznica smoleńska (zalecenie: nic nie wrzucać). Bez odpowiedzi pominąć te dni.
- **Raz, przed 17.01:** sprawdzić w koszyku vintageroom.pl, czy kod TIKTOK10 działa.

## Gdy bot nie działa

Wrzuć ręcznie tylko najbliższe 1-2 dni (4-8 postów), kopiując z paczki. Cały tydzień ręcznie zajmie dużo dłużej niż 5 minut. Metricool ma też import z pliku CSV, ale tego nie testowaliśmy.
