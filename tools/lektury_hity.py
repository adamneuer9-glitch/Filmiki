"""LekturyWminute, seria „hity” (od 23.12.2026): 20–30 s, temat dla każdego maturzysty, powód do wysłania dalej.
Powód: TikTok stoi na 700–900 wyśw., udostępnienia nowej serii 0,1–0,3% (Lalka 30.11: 2,9%).
Nowe typy scen (lektury_d.scene_fn): v = karta z werdyktem, tab = tabelka do zrzutu ekranu. Koniec bez „Zapisz przed…”."""
from lektury_dane import F

TEXTS = {
"toksyczni_hit": "Trzy postacie z lektur, przed którymi trzeba uciekać. Miejsce trzecie: Wokulski. W tajemnicy kupił kamienicę jej ojca, żeby się do niej zbliżyć. Miejsce drugie: Jacek Soplica. Nie dostał ręki Ewy, więc strzelił do jej ojca. Miejsce pierwsze: Balladyna. Chciała bogatego męża, więc pozbyła się własnej siostry. Zgadzasz się z kolejnością? Wyślij osobie, która ma taki gust.",
"quiz_hit": "Czytałeś lektury czy ściemniasz? Prawda czy fałsz? Pierwsze: ksiądz Robak to ojciec Tadeusza. Prawda. Drugie: złoty róg zgubił Gospodarz. Fałsz. Zgubił go Jasiek. Trzecie: Kordian zabił cara. Fałsz. Zemdlał pod drzwiami sypialni. Czwarte, najtrudniejsze: Zośka zginął pod Arsenałem. Fałsz. Zginął w Sieczychach. Ile miałeś dobrze? Wyślij komuś, kto na pewno ściemnia.",
"bledy_hit": "Jeden błąd może wyzerować ci wypracowanie na maturze. Te trzy pomyłki zdradzają, że nie czytałeś. Pierwsza: Raskolnikow zabił tylko lichwiarkę. Nie. Zabił też jej siostrę. Druga: Izabela wyszła za Wokulskiego. Nie. Zerwali przed ślubem. Trzecia: Gustaw i Konrad to dwie osoby. Nie. To ten sam człowiek. Wyślij komuś, kto nie czytał.",
"trzy_hit": "Nie zdążysz przeczytać wszystkiego? Te trzy lektury pasują do mnóstwa tematów rozprawki. Lalka: miłość, pieniądze, samotność. Zbrodnia i kara: wina, sumienie, przemiana. Dziady część trzecia: bunt, cierpienie, wolność. Zrób zrzut ekranu. I wyślij klasie, zanim zrobi to ktoś inny.",
"wstep_hit": "Nie wiesz, jak zacząć rozprawkę? Weź ten wstęp. Zdanie pierwsze: Ludzie od wieków pytają, czy warto się buntować. Zdanie drugie: Uważam, że bunt ma sens, nawet gdy kończy się klęską. Zdanie trzecie: Pokażę to na przykładzie Dziadów części trzeciej. Zmieniasz tylko temat, opinię i lekturę. Zrób zrzut ekranu i wyślij klasie.",
}
PROMISE = {"toksyczni_hit": "NUMER 1 JEST NAJGORSZY", "quiz_hit": "OSTATNIE JEST NAJTRUDNIEJSZE", "bledy_hit": "TRZECIA ZASKAKUJE NAJBARDZIEJ",
           "trzy_hit": "NA KOŃCU TABELKA DO ZRZUTU", "wstep_hit": "NA KOŃCU GOTOWIEC DO ZRZUTU"}
BOOK = {"toksyczni_hit": "KTO POWINIEN BYĆ PIERWSZY?", "quiz_hit": "NAPISZ SWÓJ WYNIK: ?/4", "bledy_hit": "WYŚLIJ KOMUŚ, KTO NIE CZYTAŁ",
        "trzy_hit": "ZRÓB ZRZUT EKRANU", "wstep_hit": "ZRÓB ZRZUT EKRANU"}
R = [("LALKA", "miłość · pieniądze · samotność"), ("ZBRODNIA I KARA", "wina · sumienie · przemiana"), ("DZIADY CZ. III", "bunt · cierpienie · wolność")]
W = [("1. PYTANIE", "Ludzie od wieków pytają, czy warto się buntować."), ("2. TWOJA OPINIA", "Uważam, że bunt ma sens, nawet gdy kończy się klęską."),
     ("3. LEKTURA", "Pokażę to na przykładzie „Dziadów” cz. III.")]


def v(top, q, lab=None, why="", ok=False):
    return dict(v=dict(top=top, q=q, lab=lab, why=why, ok=ok))


REELS = {
"toksyczni_hit": ("NAJGORSZE POSTACIE Z LEKTUR", [
    ("", 1, dict(h=["3 POSTACIE Z LEKTUR,", "PRZED KTÓRYMI", "TRZEBA UCIEKAĆ"], p=[(230, "", "w", ""), (460, "", "br", "shrug"), (690, "", "v", "")])),
    ("Miejsce", 1, dict(num=(3, "WOKULSKI"), p=[(460, "WOKULSKI", "w", "")])),
    ("tajemnicy", 1, dict(n="kupił w tajemnicy kamienicę jej ojca", o=[("house", 600, F, 0.9)], p=[(200, "WOKULSKI", "w", "pointl")])),
    ("Miejsce", 2, dict(num=(2, "JACEK SOPLICA"), p=[(460, "SOPLICA", "br", "")])),
    ("dostał", 1, dict(n="nie dostał Ewy, więc strzelił do jej ojca", p=[(260, "SOPLICA", "br", "aim"), (670, "STOLNIK", "gr", "up")], o=[("excl", 470, 800)])),
    ("Miejsce", 3, dict(num=(1, "BALLADYNA"), p=[(460, "BALLADYNA", "v", "")])),
    ("Chciała", 1, dict(n="chciała bogatego męża, więc pozbyła się siostry", p=[(260, "BALLADYNA", "v", "pointl"), (670, "ALINA", "p", "up")], o=[("broken", 470, 800, 0.6)])),
    ("Zgadzasz", 1, dict(tab=("RANKING UCIECZKI", [("1. BALLADYNA", "pozbyła się siostry"), ("2. JACEK SOPLICA", "strzelił do ojca Ewy"), ("3. WOKULSKI", "kupił kamienicę jej ojca")], 9))),
]),
"quiz_hit": ("CZYTAŁEŚ CZY ŚCIEMNIASZ?", [
    ("", 1, dict(h=["CZYTAŁEŚ LEKTURY", "CZY", "ŚCIEMNIASZ?"], p=[(460, "", "w", "shrug")], o=[("question", 720, 860)])),
    ("Pierwsze", 1, v("1/4", "Ksiądz Robak to ojciec Tadeusza")),
    ("Prawda", 2, v("1/4", "Ksiądz Robak to ojciec Tadeusza", "PRAWDA", "to Jacek Soplica", True)),
    ("Drugie", 1, v("2/4", "Złoty róg zgubił Gospodarz")),
    ("Fałsz", 2, v("2/4", "Złoty róg zgubił Gospodarz", "FAŁSZ", "zgubił go Jasiek")),
    ("Trzecie", 1, v("3/4", "Kordian zabił cara")),
    ("Fałsz", 3, v("3/4", "Kordian zabił cara", "FAŁSZ", "zemdlał pod drzwiami sypialni")),
    ("Czwarte", 1, v("4/4 · NAJTRUDNIEJSZE", "Zośka zginął pod Arsenałem")),
    ("Fałsz", 4, v("4/4 · NAJTRUDNIEJSZE", "Zośka zginął pod Arsenałem", "FAŁSZ", "zginął w Sieczychach")),
    ("Ile", 1, dict(h=["ILE MIAŁEŚ", "DOBRZE?", "0  1  2  3  4"], p=[(300, "", "w", "shrug"), (620, "", "p", "point")])),
]),
"bledy_hit": ("PO TYM WIDAĆ, ŻE NIE CZYTAŁEŚ", [
    ("", 1, dict(h=["JEDEN BŁĄD", "I MASZ ZERO", "ZA WYPRACOWANIE"], p=[(460, "", "w", "sad")], o=[("big", 720, 900, 1.3, "0")])),
    ("Pierwsza", 1, v("POMYŁKA 1/3", "Raskolnikow zabił tylko lichwiarkę")),
    ("Nie", 2, v("POMYŁKA 1/3", "Raskolnikow zabił tylko lichwiarkę", "NIE", "zabił też jej siostrę Lizawietę")),
    ("Druga", 1, v("POMYŁKA 2/3", "Izabela wyszła za Wokulskiego")),
    ("Nie", 3, v("POMYŁKA 2/3", "Izabela wyszła za Wokulskiego", "NIE", "zerwali przed ślubem")),
    ("Trzecia", 1, v("POMYŁKA 3/3", "Gustaw i Konrad to dwie osoby")),
    ("Nie", 4, v("POMYŁKA 3/3", "Gustaw i Konrad to dwie osoby", "NIE", "Gustaw przemienia się w Konrada")),
    ("Wyślij", 1, dict(h=["ZNASZ KOGOŚ,", "KTO", "NIE CZYTAŁ?"], p=[(300, "TY", "w", "pointl"), (640, "ON", "gr", "shrug")])),
]),
"trzy_hit": ("3 LEKTURY DO WIELU TEMATÓW", [
    ("", 1, dict(h=["NIE ZDĄŻYSZ", "PRZECZYTAĆ", "WSZYSTKIEGO?"], p=[(460, "", "w", "sad")], o=[("clock", 730, 900)])),
    ("trzy", 1, dict(h=["TE 3 LEKTURY", "PASUJĄ DO", "MNÓSTWA TEMATÓW"], p=[(460, "", "w", "up")])),
    ("Lalka", 1, dict(tab=("LEKTURA → TEMATY", R, 1))),
    ("Zbrodnia", 1, dict(tab=("LEKTURA → TEMATY", R, 2))),
    ("Dziady", 1, dict(tab=("LEKTURA → TEMATY", R, 3))),
    ("Zrób", 1, dict(tab=("LEKTURA → TEMATY", R, 9))),
]),
"wstep_hit": ("GOTOWY WSTĘP DO ROZPRAWKI", [
    ("", 1, dict(h=["NIE WIESZ,", "JAK ZACZĄĆ", "ROZPRAWKĘ?"], p=[(460, "", "w", "think")], o=[("question", 720, 860)])),
    ("Zdanie", 1, dict(tab=("WSTĘP W 3 ZDANIACH", W, 1))),
    ("Zdanie", 2, dict(tab=("WSTĘP W 3 ZDANIACH", W, 2))),
    ("Zdanie", 3, dict(tab=("WSTĘP W 3 ZDANIACH", W, 3))),
    ("Zmieniasz", 1, dict(tab=("ZMIEŃ TEMAT, OPINIĘ, LEKTURĘ", W, 9))),
]),
}
