import os
import tempfile
import threading
import unittest
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer

from testy.pomoc import notowania, plaska
from okazje import akcje, discord, fmt, siec, ustawienia, wiadomosci


class Serwer:
    """Mały lokalny serwer udający Discorda / źródło danych."""

    def __init__(self, odpowiedzi):
        self.odpowiedzi, self.zadania = list(odpowiedzi), []
        zew = self

        class H(BaseHTTPRequestHandler):
            def _odp(self):
                dl = int(self.headers.get("Content-Length") or 0)
                zew.zadania.append(self.rfile.read(dl).decode("utf-8") if dl else "")
                kod, naglowki, tresc = zew.odpowiedzi.pop(0) if zew.odpowiedzi else (500, {}, "")
                self.send_response(kod)
                for k, v in naglowki.items():
                    self.send_header(k, v)
                self.end_headers()
                self.wfile.write(tresc.encode("utf-8"))
            do_GET = do_POST = _odp

            def log_message(self, *a):
                pass

        self.srv = HTTPServer(("127.0.0.1", 0), H)
        self.url = f"http://127.0.0.1:{self.srv.server_port}/x"
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def stop(self):
        self.srv.shutdown()
        self.srv.server_close()


class Discord(unittest.TestCase):
    def test_wyslanie(self):
        s = Serwer([(204, {}, "")])
        try:
            discord.wyslij(s.url, tresc="zażółć @everyone", embed={"title": "t", "description": "d"})
            import json
            d = json.loads(s.zadania[0])
            self.assertEqual(d["content"], "zażółć @everyone")
            self.assertEqual(d["allowed_mentions"], {"parse": []})   # bot nikogo nie "pinguje"
            self.assertEqual(d["embeds"][0]["title"], "t")
        finally:
            s.stop()

    def test_limit_zapytan_i_powtorka(self):
        s = Serwer([(429, {"Content-Type": "application/json"}, '{"retry_after": 0.01}'), (204, {}, "")])
        try:
            discord.wyslij(s.url, tresc="x", spij=lambda t: None)
            self.assertEqual(len(s.zadania), 2)
        finally:
            s.stop()

    def test_zly_webhook(self):
        s = Serwer([(404, {}, "{}")])
        try:
            with self.assertRaises(discord.BladDiscorda):
                discord.wyslij(s.url, tresc="x")
        finally:
            s.stop()

    def test_caly_raport(self):
        s = Serwer([(204, {}, "")] * 5)
        try:
            discord.wyslij_raport(s.url, {"naglowek": "n", "pomysly": [{"title": "a"}, {"title": "b"}], "stopka": ["s1", "s2"]},
                                  spij=lambda t: None)
            self.assertEqual(len(s.zadania), 5)
        finally:
            s.stop()

    def test_za_dluga_tresc_jest_przycinana(self):
        s = Serwer([(204, {}, "")])
        try:
            discord.wyslij(s.url, tresc="x" * 5000)
            import json
            self.assertEqual(len(json.loads(s.zadania[0])["content"]), 2000)
        finally:
            s.stop()


class Siec(unittest.TestCase):
    def test_ponawia_po_429(self):
        s = Serwer([(429, {"Retry-After": "0"}, ""), (503, {}, ""), (200, {}, '{"ok": 1}')])
        try:
            self.assertEqual(siec.pobierz(s.url, spij=lambda t: None), {"ok": 1})
        finally:
            s.stop()

    def test_poddaje_sie_po_kilku_probach(self):
        s = Serwer([(429, {}, "")] * 4)
        try:
            with self.assertRaises(siec.BladSieci):
                siec.pobierz(s.url, spij=lambda t: None)
        finally:
            s.stop()

    def test_404_bez_ponawiania(self):
        s = Serwer([(404, {}, "")])
        try:
            with self.assertRaises(siec.BladSieci):
                siec.pobierz(s.url, spij=lambda t: None)
            self.assertEqual(len(s.zadania), 1)
        finally:
            s.stop()


RSS = """<?xml version="1.0"?><rss><channel>
<item><title>Orlen z rekordowym zyskiem - Bankier</title><link>https://news.google.com/rss/articles/A</link>
<pubDate>{swiezy}</pubDate><source url="https://bankier.pl">Bankier</source></item>
<item><title>Prokuratura wszczyna śledztwo w sprawie Orlenu - PAP</title><link>https://news.google.com/rss/articles/B</link>
<pubDate>{swiezy}</pubDate><source url="https://pap.pl">PAP</source></item>
<item><title>Orlen kurs akcji notowania - Portal</title><link>https://x/C</link><pubDate>{swiezy}</pubDate><source>Portal</source></item>
<item><title>Stara wiadomość o Orlenie - X</title><link>https://x/D</link><pubDate>{stary}</pubDate><source>X</source></item>
<item><title>Coś zupełnie o czym innym - Y</title><link>https://x/E</link><pubDate>{swiezy}</pubDate><source>Y</source></item>
</channel></rss>"""


class Wiadomosci(unittest.TestCase):
    def setUp(self):
        from email.utils import format_datetime
        self.teraz = datetime(2026, 12, 4, 8, tzinfo=timezone.utc)
        self.xml = RSS.format(swiezy=format_datetime(self.teraz - timedelta(hours=5)),
                              stary=format_datetime(self.teraz - timedelta(days=20)))

    def test_rozbior(self):
        n = wiadomosci.rozbierz_rss(self.xml, slowo="Orlen", dni=5, teraz=self.teraz)
        self.assertEqual([x["tytul"] for x in n], ["Orlen z rekordowym zyskiem", "Prokuratura wszczyna śledztwo w sprawie Orlenu"])
        self.assertEqual(n[0]["zrodlo"], "Bankier")

    def test_zle_wiesci(self):
        n = wiadomosci.rozbierz_rss(self.xml, slowo="Orlen", dni=5, teraz=self.teraz)
        self.assertEqual([x["tytul"] for x in wiadomosci.zle_wiesci(n)], ["Prokuratura wszczyna śledztwo w sprawie Orlenu"])
        for t in ("Acme stock gets SELL rating", "Acme cuts guidance", "Acme sued over data breach", "Spółka obniża prognozy"):
            self.assertTrue(wiadomosci.zle_wiesci([{"tytul": t}]), t)
        for t in ("Acme reports record revenue", "Acme launches new phone", "Spółka podpisała dużą umowę"):
            self.assertFalse(wiadomosci.zle_wiesci([{"tytul": t}]), t)

    def test_zepsuty_xml(self):
        self.assertEqual(wiadomosci.rozbierz_rss("<html>błąd", dni=5), [])

    def test_nazwy(self):
        self.assertEqual(wiadomosci.nazwa_do_szukania("Orlen S.A."), "Orlen")
        self.assertEqual(wiadomosci.nazwa_do_szukania("Apple Inc."), "Apple")
        self.assertEqual(wiadomosci.nazwa_do_szukania("Jack Henry & Associates, Inc."), "Jack Henry & Associates")
        self.assertEqual(wiadomosci.nazwa_do_szukania("Alphabet Inc. Class A"), "Alphabet")


class Ustawienia(unittest.TestCase):
    def wczytaj(self, tresc, kodowanie="utf-8-sig"):
        with tempfile.NamedTemporaryFile("w", suffix=".ini", delete=False, encoding=kodowanie) as f:
            f.write(tresc)
        try:
            return ustawienia.wczytaj(f.name)
        finally:
            os.unlink(f.name)

    def test_domyslne_gdy_brak_pliku(self):
        u = ustawienia.wczytaj("/nie/ma/takiego.ini")
        self.assertEqual((u.kwota, u.max_lacznie, u.ile_max), (300.0, 3000.0, 5))

    def test_plik_z_notatnika_windows(self):
        u = self.wczytaj("[discord]\r\nwebhook = https://discord.com/api/webhooks/1/abc\r\n[pieniadze]\r\n"
                         "kwota_na_pozycje_zl = 250,50   ; komentarz\r\nmax_lacznie_zl = 2 000\r\n[bot]\r\nrynki = usa, krypto\r\n"
                         "ile_pomyslow_max = 9\r\n[krypto]\r\npomijaj = DOGE, shib\r\n")
        self.assertEqual(u.webhook, "https://discord.com/api/webhooks/1/abc")
        self.assertEqual((u.kwota, u.max_lacznie), (250.5, 2000.0))
        self.assertEqual(u.rynki, ("USA", "KRYPTO"))
        self.assertEqual(u.ile_max, 5)   # nie więcej niż 5
        self.assertEqual(u.krypto_pomijaj, ("doge", "shib"))

    def test_bledy_sa_po_ludzku(self):
        with self.assertRaises(ustawienia.BladUstawien):
            self.wczytaj("[pieniadze]\nkwota_na_pozycje_zl = dużo\n")
        with self.assertRaises(ustawienia.BladUstawien):
            self.wczytaj("[bot]\nrynki = USA, MARS\n")
        with self.assertRaises(ustawienia.BladUstawien):
            self.wczytaj("to nie jest plik ini\n")

    def test_webhook(self):
        self.assertTrue(ustawienia.webhook_ok("https://discord.com/api/webhooks/123/abc"))
        self.assertFalse(ustawienia.webhook_ok("https://example.com/x"))
        self.assertFalse(ustawienia.webhook_ok("WKLEJ_TUTAJ"))


class AkcjeDane(unittest.TestCase):
    def test_niepelna_sesja_jest_wycinana(self):
        df = notowania(plaska(30))   # ostatni dzień: 3.12.2026 (czwartek)
        w_trakcie_usa = datetime(2026, 12, 3, 18, 0, tzinfo=timezone.utc)   # 13:00 w Nowym Jorku
        po_sesji_usa = datetime(2026, 12, 3, 22, 0, tzinfo=timezone.utc)    # 17:00 w Nowym Jorku
        self.assertEqual(len(akcje.utnij_niepelna_sesje(df, "USA", w_trakcie_usa)), 29)
        self.assertEqual(len(akcje.utnij_niepelna_sesje(df, "USA", po_sesji_usa)), 30)
        w_trakcie_pl = datetime(2026, 12, 3, 12, 0, tzinfo=timezone.utc)    # 13:00 w Warszawie
        po_sesji_pl = datetime(2026, 12, 3, 17, 0, tzinfo=timezone.utc)     # 18:00 w Warszawie
        self.assertEqual(len(akcje.utnij_niepelna_sesje(df, "PL", w_trakcie_pl)), 29)
        self.assertEqual(len(akcje.utnij_niepelna_sesje(df, "PL", po_sesji_pl)), 30)
        nastepny_dzien = datetime(2026, 12, 4, 6, 30, tzinfo=timezone.utc)
        self.assertEqual(len(akcje.utnij_niepelna_sesje(df, "PL", nastepny_dzien)), 30)

    def test_metryki(self):
        ceny = [100.0] * 250 + [100, 100, 100, 100, 90]
        m = akcje.metryki("X", notowania(ceny, [1e6] * 254 + [3e6]))
        self.assertAlmostEqual(m["zm_1d"], -0.10)
        self.assertAlmostEqual(m["zm_5d"], -0.10)
        self.assertAlmostEqual(m["obrot_x"], 3.0)
        self.assertAlmostEqual(m["od_szczytu"], -0.10)
        self.assertFalse(m["nad_sr200"])
        self.assertEqual(m["rynek"], "USA")
        self.assertEqual(akcje.metryki("PKN.WA", notowania(ceny))["rynek"], "PL")

    def test_lista_spolek(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8-sig") as f:
            f.write("# komentarz\r\naapl\r\n\r\nPKN.WA  # Orlen\r\nAAPL\r\n")
        try:
            self.assertEqual(akcje.wczytaj_tickery(f.name), ["AAPL", "PKN.WA"])
        finally:
            os.unlink(f.name)


class Format(unittest.TestCase):
    def test_liczby_po_polsku(self):
        self.assertEqual(fmt.proc(0.0312), "+3,1%")
        self.assertEqual(fmt.proc(-0.5), "−50,0%")
        self.assertEqual(fmt.cena(1234.5, "PLN"), "1 234,50 zł")
        self.assertEqual(fmt.cena(0.000012345, "PLN"), "0,00001234 zł")   # obcięte do 8 miejsc
        self.assertEqual(fmt.zl(-41.3, znak=True), "−41 zł")
        self.assertEqual(fmt.duza(145.3e9, "PLN"), "145,3 mld zł")
        self.assertEqual(fmt.dzien("2026-12-04"), "4.12.2026")
        self.assertEqual([fmt.odmiana(n, "pomysł", "pomysły", "pomysłów") for n in (1, 2, 5, 12, 22, 25)],
                         ["1 pomysł", "2 pomysły", "5 pomysłów", "12 pomysłów", "22 pomysły", "25 pomysłów"])


if __name__ == "__main__":
    unittest.main()
