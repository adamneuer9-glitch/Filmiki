"""Test całości bez internetu: udawane źródła danych i 'podróż w czasie' o 7, 30 i 90 dni."""
import os
import shutil
import tempfile
import unittest
from datetime import date, datetime, time, timedelta, timezone
from unittest import mock

import pandas as pd

from testy.pomoc import moneta
import bot
from okazje import akcje, baza, krypto, raport, ustawienia, wiadomosci, wyniki

D0 = date(2026, 12, 3)   # czwartek: sesja, na której AAA spada o 12%


def _cena(ticker, d):
    i = d.toordinal()
    falka = 0.004 if i % 2 else -0.004
    if ticker == "AAA":      # spokojnie 100, 3.12 spadek do 88, potem +10% po tygodniu i +20% po miesiącu
        if d < D0:
            return 100 * (1 + falka)
        if d < date(2026, 12, 10):
            return 88.0
        return 88 * 1.10 if d < date(2027, 1, 4) else 88 * 1.20
    if ticker == "CCC":      # pompka: +40% w jeden dzień
        return 50 * (1 + falka) if d < D0 else 70.0
    if ticker == "SPY":
        if d <= D0:
            return 500.0 + falka
        return 505.0 if d < date(2027, 1, 4) else 510.0
    if ticker == akcje.KURS_USD:
        return 4.00 if d < date(2026, 12, 10) else 4.10
    if ticker == "ZNIKA":    # spada 3.12 i znika z giełdy
        return 100 * (1 + falka) if d < D0 else 88.0
    return 40 * (1 + falka)   # BBB, PKN.WA, ETFBW20TR.WA: nic się nie dzieje


class Swiat:
    """Udaje Yahoo i CoinGecko dla zadanego 'dzisiaj'."""

    def __init__(self):
        self.dzis = date(2026, 12, 4)
        self.btc_start = None

    def teraz(self):
        return datetime.combine(self.dzis, time(6, 30), tzinfo=timezone.utc)

    def pobierz_notowania(self, tickery, okres="1y", start=None, teraz_utc=None, paczka=150):
        koniec = self.dzis - timedelta(days=1)   # ostatnia zamknięta sesja
        od = date.fromisoformat(start) if start else koniec - timedelta(days=370)
        dni = pd.bdate_range(od, koniec)
        wynik = {}
        for t in tickery:
            if t == "ZNIKA" and koniec > D0:
                dni_t = pd.bdate_range(od, D0)
            else:
                dni_t = dni
            if len(dni_t) == 0:
                continue
            obrot = [2e6] * len(dni_t)
            wynik[t] = pd.DataFrame({"Close": [_cena(t, x.date()) for x in dni_t], "Volume": obrot}, index=dni_t)
        return wynik

    def szczegoly(self, symbol, dzis=None):
        return {"symbol": symbol, "nazwa": f"Spółka {symbol} Inc.", "sektor": "Technology", "branza": "Software",
                "kapitalizacja": 50e9, "waluta": "USD", "przychody_rr": 0.2, "zysk_rr": 0.3, "marza": 0.2}

    def naglowki(self, nazwa, rynek, dni=5):
        return [{"tytul": f"{nazwa} launches product {i}", "zrodlo": "Gazeta", "link": f"https://news.google.com/rss/articles/{i}",
                 "data": self.teraz()} for i in range(4)]

    def pobierz_rynek(self, ile=30):
        return [moneta(zm7=-20.0, zm30=-25.0, zm1r=30.0, cena=200000.0),
                moneta(id_="tether", symbol="usdt", nazwa="Tether", cena=4.0, falowanie=0.0003, ranking=3),
                moneta(id_="ethereum", symbol="eth", nazwa="Ethereum", cena=8000.0, ranking=2)]

    def historia_cen(self, coin_id, dni):
        punkty, t = [], self.teraz().replace(hour=0, minute=0) - timedelta(days=int(dni) + 1)
        while t <= self.teraz():
            punkty.append((t.timestamp(), 200000.0 if t < self.btc_start + timedelta(days=7) else 180000.0))
            t += timedelta(days=1)
        return punkty


class CalyPrzebieg(unittest.TestCase):
    def setUp(self):
        self.kat = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.kat, "dane"))
        with open(os.path.join(self.kat, "dane", "tickery_usa.txt"), "w") as f:
            f.write("AAA\nBBB\nCCC\nZNIKA\n")
        with open(os.path.join(self.kat, "dane", "tickery_pl.txt"), "w") as f:
            f.write("PKN.WA\n")
        self.s = Swiat()
        self.s.btc_start = self.s.teraz()
        self.cfg = ustawienia.Ustawienia()
        self.db = baza.otworz(os.path.join(self.kat, "pomysly.db"))
        laty = [mock.patch.object(bot, "KATALOG", self.kat),
                mock.patch.object(akcje, "pobierz_notowania", self.s.pobierz_notowania),
                mock.patch.object(akcje, "szczegoly", self.s.szczegoly),
                mock.patch.object(wiadomosci, "naglowki", self.s.naglowki),
                mock.patch.object(krypto, "pobierz_rynek", self.s.pobierz_rynek),
                mock.patch.object(krypto, "popularne", lambda: set()),
                mock.patch.object(krypto, "historia_cen", self.s.historia_cen),
                mock.patch.object(bot.time, "sleep", lambda t: None),
                mock.patch.object(bot, "pisz", lambda *a: None)]
        for l in laty:
            l.start()
            self.addCleanup(l.stop)
        self.addCleanup(shutil.rmtree, self.kat, True)
        self.addCleanup(self.db.close)

    def dzien(self, d, **kw):
        self.s.dzis = d
        return bot.przebieg(self.cfg, self.db, teraz_utc=self.s.teraz(), dzis=d, **kw)

    def pomysly(self):
        return [dict(r) for r in self.db.execute("SELECT * FROM pomysly ORDER BY id")]

    def wynik(self, symbol, h):
        r = self.db.execute("SELECT w.* FROM wyniki w JOIN pomysly p ON p.id=w.pomysl_id WHERE p.symbol=? AND w.horyzont=?",
                            (symbol, h)).fetchone()
        return dict(r) if r else None

    def test_od_pierwszego_dnia_do_trzech_miesiecy(self):
        # --- dzień 1 ---
        r = self.dzien(date(2026, 12, 4))
        p = {x["symbol"]: x for x in self.pomysly()}
        self.assertEqual(set(p), {"AAA", "ZNIKA", "bitcoin"})
        self.assertEqual(p["AAA"]["cena_wejscia"], 88.0)
        self.assertEqual(p["AAA"]["data_danych"], "2026-12-03")
        self.assertEqual(p["AAA"]["kurs_pln"], 4.0)
        self.assertEqual(p["AAA"]["tryb"], "papier")
        self.assertEqual(p["AAA"]["stawka_pln"], 300.0)
        self.assertIn("SPADEK", p["AAA"]["sygnaly"])
        self.assertIn("FUNDAMENTY", p["AAA"]["sygnaly"])
        self.assertEqual(p["bitcoin"]["ryzyko"], "wysokie")
        self.assertIn("TRYB PAPIEROWY: dzień 1 z 30", r["naglowek"])
        self.assertIn("4 akcji USA", r["naglowek"])
        self.assertIn("2 kryptowalut", r["naglowek"])        # stablecoin odfiltrowany
        self.assertEqual(len(r["pomysly"]), 3)
        opis = r["pomysly"][0]["description"]
        self.assertLess(opis.index("FAKTY"), opis.index("PRZYPUSZCZENIA"))
        stopka = "\n".join(r["stopka"])
        self.assertIn("CCC", stopka)                          # pompka: pominięta z ostrzeżeniem
        self.assertIn("pompowanie", stopka)
        self.assertNotIn("CCC", p)
        self.assertEqual(r["bledy"], [])

        # --- dzień 2 i 3 (weekend): nic się nie powtarza ---
        self.dzien(date(2026, 12, 5))
        self.assertEqual(len(self.pomysly()), 3)              # te same spółki nie wracają przez 14 dni
        r = self.dzien(date(2026, 12, 6))
        self.assertIn("brak nowej sesji", "\n".join(r["stopka"]))

        # --- po tygodniu ---
        r = self.dzien(date(2026, 12, 15))
        w = self.wynik("AAA", 7)
        self.assertAlmostEqual(w["zwrot"], 0.10)
        self.assertAlmostEqual(w["zwrot_indeksu"], 0.01, places=4)
        self.assertAlmostEqual(w["wynik_pln"], 300 * (1.10 * 4.10 / 4.00 - 1) - 3.0)   # kurs dolara + 1% kosztów
        self.assertEqual(w["data_ceny"], "2026-12-10")
        b = self.wynik("bitcoin", 7)
        self.assertAlmostEqual(b["zwrot"], -0.10)
        self.assertAlmostEqual(b["wynik_pln"], -33.0)
        self.assertIsNone(b["zwrot_indeksu"])                 # Bitcoina nie porównujemy z Bitcoinem
        self.assertIsNone(self.wynik("AAA", 30))              # za wcześnie
        self.assertIsNone(self.wynik("ZNIKA", 7))             # brak notowań, ale jeszcze czekamy
        stopka = "\n".join(r["stopka"])
        self.assertIn("Sprawdzone dziś stare pomysły", stopka)
        self.assertIn("Bilans bota", stopka)
        self.assertIn("niczego nie dowodzi", stopka)

        # --- po miesiącu: koniec trybu papierowego, spółka bez notowań oznaczona ---
        r = self.dzien(date(2027, 1, 8))
        self.assertAlmostEqual(self.wynik("AAA", 30)["zwrot"], 0.20)
        self.assertEqual(self.wynik("AAA", 30)["data_ceny"], "2027-01-04")
        self.assertIsNone(self.wynik("ZNIKA", 7)["cena"])     # zapisane jako "brak danych"
        self.assertIn("Miesiąc papierowy minął", r["naglowek"])
        self.assertIn("najwyżej 10 pozycji", r["naglowek"])
        self.assertIn("brak notowań", "\n".join(r["stopka"]))

        # --- po trzech miesiącach ---
        self.dzien(date(2027, 3, 10))
        self.assertAlmostEqual(self.wynik("AAA", 90)["zwrot"], 0.20)
        bil = baza.bilans(self.db)
        self.assertEqual(bil[7]["brak"], 1)
        self.assertGreaterEqual(bil[90]["n"], 2)
        # każdy wynik liczony dokładnie raz
        ile = self.db.execute("SELECT COUNT(*) AS n FROM wyniki").fetchone()["n"]
        self.dzien(date(2027, 3, 11))
        pierwsze = self.db.execute("SELECT COUNT(*) AS n FROM wyniki WHERE pomysl_id <= 3").fetchone()["n"]
        self.assertEqual(pierwsze, 8)                         # ZNIKA po 90 dniach: jeszcze czekamy na notowania
        self.assertEqual(self.db.execute("SELECT COUNT(*) AS n FROM wyniki").fetchone()["n"], ile)   # nic nie liczy się drugi raz

        self.dzien(date(2027, 3, 25))                         # 15 dni po terminie: zapisane jako brak danych
        self.assertEqual(self.db.execute("SELECT COUNT(*) AS n FROM wyniki WHERE pomysl_id <= 3").fetchone()["n"], 9)
        self.assertIsNone(self.wynik("ZNIKA", 90)["cena"])

        # eksport do Excela
        csv_plik = os.path.join(self.kat, "wyniki.csv")
        baza.eksport_csv(self.db, csv_plik)
        with open(csv_plik, encoding="utf-8-sig") as f:
            tresc = f.read()
        self.assertIn("10,00", tresc)
        self.assertIn("brak danych", tresc)

    def test_awaria_jednego_zrodla_nie_zatrzymuje_reszty(self):
        def padnij(*a, **k):
            raise RuntimeError("Yahoo nie działa")
        with mock.patch.object(akcje, "pobierz_notowania", padnij):
            r = self.dzien(date(2026, 12, 4))
        self.assertEqual([x["symbol"] for x in self.pomysly()], ["bitcoin"])
        self.assertEqual(len(r["bledy"]), 2)
        self.assertIn("Problemy dziś", "\n".join(r["stopka"]))

    def test_awaria_przy_sprawdzaniu_nie_gubi_wynikow(self):
        self.dzien(date(2026, 12, 4))
        from okazje.siec import BladSieci

        def limit(*a, **k):
            raise BladSieci("HTTP 429")
        with mock.patch.object(krypto, "historia_cen", limit):
            r = self.dzien(date(2026, 12, 15))
        self.assertIsNone(self.wynik("bitcoin", 7))
        self.assertTrue(any("krypto" in b for b in r["bledy"]))
        self.dzien(date(2026, 12, 16))                        # następnego dnia nadrabia
        self.assertAlmostEqual(self.wynik("bitcoin", 7)["zwrot"], -0.10)

    def test_na_sucho_nie_rusza_bazy(self):
        self.dzien(date(2026, 12, 4))
        plik = os.path.join(self.kat, "pomysly.db")
        kopia = baza.otworz(plik, w_pamieci=True)
        kopia.execute("DELETE FROM pomysly")
        kopia.commit()
        self.assertEqual(kopia.execute("SELECT COUNT(*) AS n FROM pomysly").fetchone()["n"], 0)
        kopia.close()
        self.assertEqual(len(self.pomysly()), 3)

    def test_wiadomosc_miesci_sie_w_limitach_discorda(self):
        dlugie = [{"tytul": "Bardzo długi nagłówek " * 20, "zrodlo": "Źródło", "link": "https://news.google.com/rss/articles/" + "A" * 700,
                   "data": self.s.teraz()} for _ in range(5)]
        with mock.patch.object(wiadomosci, "naglowki", lambda *a, **k: dlugie):
            r = self.dzien(date(2026, 12, 4))
        self.assertLessEqual(len(r["naglowek"]), 2000)
        for e in r["pomysly"]:
            self.assertLessEqual(len(e["title"]), 256)
            self.assertLessEqual(len(e["description"]), 4096)
            self.assertLessEqual(len(e["title"]) + len(e["description"]), 6000)
        for cz in r["stopka"]:
            self.assertLessEqual(len(cz), 2000)
        tekst = raport.jako_tekst(r)
        self.assertNotIn("news.google.com", tekst)            # w pliku tekstowym bez długich adresów


class Liczenie(unittest.TestCase):
    def test_policz(self):
        w = wyniki.policz(100, 110, 50, 51, 4.0, 4.0, 300, 1.0)
        self.assertAlmostEqual(w["zwrot"], 0.10)
        self.assertAlmostEqual(w["zwrot_indeksu"], 0.02)
        self.assertAlmostEqual(w["wynik_pln"], 27.0)
        # dolar tanieje o 10%: zysk na akcji +10% znika
        self.assertAlmostEqual(wyniki.policz(100, 110, None, None, 4.0, 3.6, 300, 0)["wynik_pln"], 300 * (1.1 * 0.9 - 1))
        self.assertIsNone(wyniki.policz(100, 90, None, 5, None, None, 300, 0)["zwrot_indeksu"])

    def test_szukanie_w_serii(self):
        s = [(1, 10.0), (3, 30.0), (5, 50.0)]
        self.assertEqual(wyniki.pierwsza_od(s, 2), (3, 30.0))
        self.assertEqual(wyniki.pierwsza_od(s, 5), (5, 50.0))
        self.assertIsNone(wyniki.pierwsza_od(s, 6))
        self.assertEqual(wyniki.ostatnia_do(s, 4), (3, 30.0))
        self.assertIsNone(wyniki.ostatnia_do(s, 0))


if __name__ == "__main__":
    unittest.main()
