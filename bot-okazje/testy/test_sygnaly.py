import unittest

from testy.pomoc import moneta, notowania, plaska
from okazje import akcje, krypto, pomysly, sygnaly


def m_z(ceny, obroty=None, symbol="TEST"):
    return akcje.metryki(symbol, notowania(ceny, obroty))


class Akcje(unittest.TestCase):
    def test_spokojny_kurs_bez_sygnalu(self):
        m = m_z(plaska())
        self.assertIsNone(sygnaly.odrzuc_akcje(m))
        self.assertEqual(sygnaly.sygnaly_akcji(m, 0.0), [])

    def test_duzy_spadek_wzgledem_indeksu(self):
        ceny = plaska()[:-5] + [98, 96, 94, 92, 90]
        m = m_z(ceny)
        kody = [s.kod for s in sygnaly.sygnaly_akcji(m, 0.01)]
        self.assertIn("SPADEK", kody)

    def test_spadek_razem_z_calym_rynkiem_to_nie_sygnal(self):
        ceny = plaska()[:-5] + [99, 98, 97, 96, 95.5]   # -4,5% w 5 sesji, stopniowo
        m = m_z(ceny)
        self.assertEqual([s.kod for s in sygnaly.sygnaly_akcji(m, -0.05)], [])

    def test_spadek_powyzej_sredniej_200_ma_wiecej_punktow(self):
        rosnace = [50 + i * 0.25 for i in range(255)]
        m = m_z(rosnace + [x * rosnace[-1] for x in (0.98, 0.96, 0.94, 0.92, 0.90)])
        s = [x for x in sygnaly.sygnaly_akcji(m, 0.0) if x.kod == "SPADEK"][0]
        self.assertTrue(m["nad_sr200"])
        self.assertEqual(s.punkty, 4)

    def test_kurs_po_stracie_polowy_dostaje_kare(self):
        ceny = [200 - i * 0.5 for i in range(255)] + [70, 66, 62, 58, 54]
        m = m_z(ceny)
        lista = sygnaly.sygnaly_akcji(m, 0.0)
        self.assertIn("TREND_SPADKOWY", [s.kod for s in lista])
        self.assertLess(sygnaly.suma_punktow(lista), sygnaly.MIN_PUNKTY_POMYSL)

    def test_duzy_obrot_przy_wzroscie(self):
        ceny = plaska()[:-1] + [104]
        m = m_z(ceny, [1e6] * 259 + [4e6])
        s = sygnaly.sygnaly_akcji(m, 0.0)
        self.assertEqual([(x.kod, x.punkty) for x in s if x.kod == "OBROT"], [("OBROT", 3)])

    def test_duzy_obrot_bez_ruchu_ceny_to_nie_sygnal(self):
        m = m_z(plaska(), [1e6] * 259 + [5e6])
        self.assertEqual(sygnaly.sygnaly_akcji(m, 0.0), [])

    def test_wybicie_na_roczny_szczyt(self):
        ceny = plaska(238) + [100 + i * 0.45 for i in range(1, 23)]
        m = m_z(ceny, [1e6] * 259 + [1.8e6])
        self.assertIn("WYBICIE", [s.kod for s in sygnaly.sygnaly_akcji(m, 0.0)])

    def test_akcja_groszowa_odrzucona(self):
        m = m_z(plaska(cena=1.5), [50e6] * 260)
        self.assertEqual(sygnaly.odrzuc_akcje(m)[0], "akcja groszowa")
        m = m_z(plaska(cena=1.5), [50e6] * 260, symbol="XYZ.WA")
        self.assertEqual(sygnaly.odrzuc_akcje(m)[0], "akcja groszowa")

    def test_maly_obrot_odrzucony(self):
        m = m_z(plaska(cena=20), [1000] * 260)
        self.assertEqual(sygnaly.odrzuc_akcje(m)[0], "za mały obrót")

    def test_pompka_odrzucona_z_ostrzezeniem(self):
        m = m_z(plaska()[:-1] + [125])
        powod, ostrzec = sygnaly.odrzuc_akcje(m)
        self.assertTrue(ostrzec)
        m = m_z(plaska()[:-5] + [106, 112, 118, 125, 131])
        self.assertTrue(sygnaly.odrzuc_akcje(m)[1])

    def test_zerowy_obrot_to_podejrzane_dane(self):
        m = m_z(plaska(), [1e6] * 250 + [0] * 9 + [1e6])
        self.assertEqual(sygnaly.odrzuc_akcje(m)[0], "podejrzane dane")

    def test_za_krotka_historia(self):
        self.assertIsNone(m_z(plaska(20)))
        self.assertEqual(sygnaly.odrzuc_akcje(m_z(plaska(40)))[0], "za krótka historia notowań")


class Dodatki(unittest.TestCase):
    def setUp(self):
        self.m = m_z(plaska()[:-5] + [98, 96, 94, 92, 90])
        self.m["_kody"] = ("SPADEK",)

    def kody(self, szczeg, zle, do=None, od=None, ile=5):
        return {s.kod: s.punkty for s in sygnaly.dodatki_akcji(self.m, szczeg, zle, do, od, ile_naglowkow=ile)}

    def test_mocne_wyniki(self):
        k = self.kody({"przychody_rr": 0.2, "zysk_rr": 0.3, "marza": 0.15}, [])
        self.assertEqual(k["FUNDAMENTY"], 2)

    def test_straty(self):
        self.assertEqual(self.kody({"marza": -0.2}, [])["STRATY"], -1)

    def test_zle_wiesci_odejmuja(self):
        k = self.kody({}, [{"tytul": "x"}])
        self.assertEqual(k["ZLE_WIESCI"], -3)
        self.assertNotIn("BEZ_ZLYCH", k)

    def test_brak_zlych_wiesci_tylko_gdy_sa_naglowki(self):
        self.assertEqual(self.kody({}, [], ile=5)["BEZ_ZLYCH"], 1)
        self.assertNotIn("BEZ_ZLYCH", self.kody({}, [], ile=0))    # zero nagłówków to nie "brak złych wiadomości"
        self.assertNotIn("BEZ_ZLYCH", self.kody({}, None, ile=0))  # nie udało się pobrać

    def test_wyniki_wkrotce_i_analitycy(self):
        k = self.kody({"cel_analitykow": 120.0, "n_analitykow": 10}, [], do=3)
        self.assertEqual(k["WYNIKI"], 1)
        self.assertEqual(k["ANALITYCY"], 1)
        self.assertNotIn("ANALITYCY", self.kody({"cel_analitykow": 120.0, "n_analitykow": 2}, []))


class Ryzyko(unittest.TestCase):
    def test_poziomy(self):
        spokojna = m_z(plaska(szum=0.004))
        self.assertEqual(sygnaly.ryzyko_akcji(spokojna, {"kapitalizacja": 50e9}, [], None)[0], "niskie")
        self.assertEqual(sygnaly.ryzyko_akcji(spokojna, {"kapitalizacja": 5e9}, [], 3)[0], "średnie")
        nerwowa = m_z(plaska(szum=0.03))
        self.assertEqual(sygnaly.ryzyko_akcji(nerwowa, {"kapitalizacja": 1e9}, [], None)[0], "wysokie")

    def test_brak_danych_o_spolce_podnosi_ryzyko(self):
        spokojna = m_z(plaska(szum=0.004))
        self.assertEqual(sygnaly.ryzyko_akcji(spokojna, {}, [], None)[0], "średnie")
        nerwowa = m_z(plaska(szum=0.03))
        self.assertEqual(sygnaly.ryzyko_akcji(nerwowa, {}, [], None)[0], "wysokie")

    def test_krypto_zawsze_wysokie(self):
        self.assertEqual(sygnaly.ryzyko_krypto(krypto.metryki(moneta()))[0], "wysokie")


class Krypto(unittest.TestCase):
    def test_stablecoiny_i_tokeny_opakowane_odrzucone(self):
        for kw in (dict(id_="tether", symbol="usdt", nazwa="Tether", cena=4.0, falowanie=0.0005),
                   dict(id_="dai", symbol="dai", nazwa="Dai", cena=4.0, falowanie=0.0005),
                   dict(id_="wrapped-bitcoin", symbol="wbtc", nazwa="Wrapped Bitcoin"),
                   dict(id_="usd1", symbol="usd1", nazwa="USD1"),
                   dict(id_="tether-gold", symbol="xaut", nazwa="Tether Gold")):
            c = krypto.metryki(moneta(**kw))
            self.assertIsNotNone(sygnaly.odrzuc_krypto(c), kw["nazwa"])

    def test_znane_monety_przechodza(self):
        for kw in (dict(), dict(id_="ethereum", symbol="eth", nazwa="Ethereum"),
                   dict(id_="neutron", symbol="ntrn", nazwa="Neutron"), dict(id_="solana", symbol="sol", nazwa="Solana")):
            self.assertIsNone(sygnaly.odrzuc_krypto(krypto.metryki(moneta(**kw))), kw)

    def test_maly_obrot_i_lista_pomijanych(self):
        self.assertEqual(sygnaly.odrzuc_krypto(krypto.metryki(moneta(wolumen=5e6)))[0], "za mały obrót")
        self.assertIsNotNone(sygnaly.odrzuc_krypto(krypto.metryki(moneta()), pomijaj=("btc",)))

    def test_pompka(self):
        powod, ostrzec = sygnaly.odrzuc_krypto(krypto.metryki(moneta(zm24=45.0)))
        self.assertTrue(ostrzec)

    def test_spadek_i_wzrost(self):
        s = sygnaly.sygnaly_krypto(krypto.metryki(moneta(zm7=-20.0, zm30=-25.0, zm1r=30.0)))
        self.assertEqual([(x.kod, x.punkty) for x in s], [("SPADEK", 4)])
        s = sygnaly.sygnaly_krypto(krypto.metryki(moneta(zm7=-20.0, zm1r=-30.0)))
        self.assertEqual(s[0].punkty, 3)
        s = sygnaly.sygnaly_krypto(krypto.metryki(moneta(zm7=12.0, zm30=20.0)))
        self.assertEqual(s[0].kod, "WYBICIE")
        self.assertEqual(sygnaly.sygnaly_krypto(krypto.metryki(moneta(zm7=2.0, zm30=1.0))), [])

    def test_obrot_z_wlasnej_historii(self):
        c = krypto.metryki(moneta(zm7=-20.0), sredni_wolumen=1e9)
        self.assertAlmostEqual(c["wolumen_x"], 5.0)
        self.assertIn("OBROT", [x.kod for x in sygnaly.sygnaly_krypto(c)])
        self.assertIsNone(krypto.metryki(moneta())["wolumen_x"])


class Wybor(unittest.TestCase):
    def k(self, symbol, punkty, rynek="USA", sektor="Technology", ryzyko="średnie"):
        return {"symbol": symbol, "punkty": punkty, "rynek": rynek, "sektor": sektor, "ryzyko": ryzyko}

    def test_limity(self):
        kand = [self.k(f"T{i}", 6, sektor="Technology") for i in range(4)]
        kand += [self.k(f"C{i}", 7, rynek="KRYPTO", sektor="krypto") for i in range(4)]
        kand += [self.k("E1", 5, sektor="Energy"), self.k("H1", 4, sektor="Healthcare"), self.k("S1", 3, sektor="X")]
        w = pomysly.wybierz(kand, ile_max=5, max_krypto=2)
        self.assertEqual(len(w), 5)
        self.assertEqual(sum(1 for x in w if x["rynek"] == "KRYPTO"), 2)
        self.assertEqual(sum(1 for x in w if x["sektor"] == "Technology"), 2)
        self.assertNotIn("S1", [x["symbol"] for x in w])   # za mało punktów

    def test_nie_naciaga(self):
        self.assertEqual(pomysly.wybierz([self.k("A", 3), self.k("B", 2)], 5, 2), [])


if __name__ == "__main__":
    unittest.main()
