"""Bot Okazje - raz dziennie przegląda rynek i podsuwa pomysły do sprawdzenia.

NICZEGO NIE KUPUJE I NIE SPRZEDAJE. Nie ma połączenia z żadnym brokerem ani giełdą.

Użycie:
    python bot.py               zwykły dzienny przebieg (zapis + Discord)
    python bot.py --na-sucho    pokaż raport na ekranie; nic nie zapisuj, nic nie wysyłaj
    python bot.py --wymus       uruchom mimo że bot dziś już działał
    python bot.py --test        sprawdź źródła danych i wyślij wiadomość próbną na Discorda
    python bot.py --wyniki      pokaż bilans i zapisz wyniki.csv (do Excela)
"""
import argparse
import logging
import os
import sys
import time
import traceback
from collections import Counter
from datetime import datetime, timedelta, timezone
from logging.handlers import RotatingFileHandler

from okazje import WERSJA, akcje, baza, discord, krypto, pomysly, raport, sygnaly, ustawienia, wiadomosci, wyniki
from okazje.fmt import dzien, proc, zl
from okazje.siec import BladSieci

KATALOG = os.path.dirname(os.path.abspath(__file__))
ILE_SPRAWDZAC_DOKLADNIE = {"USA": 10, "PL": 6, "KRYPTO": 4}   # tylu najlepszym kandydatom pobieramy dane i nagłówki
log = logging.getLogger("okazje")


def sciezka(*cz):
    return os.path.join(KATALOG, *cz)


def ustaw_logi():
    os.makedirs(sciezka("logi"), exist_ok=True)
    log.setLevel(logging.INFO)
    if not any(isinstance(h, RotatingFileHandler) for h in log.handlers):
        plik = RotatingFileHandler(sciezka("logi", "bot.log"), maxBytes=500_000, backupCount=2, encoding="utf-8")
        plik.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
        log.addHandler(plik)
    for strumien in (sys.stdout, sys.stderr):   # polskie znaki i emoji w oknie Windows
        try:
            strumien.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def pisz(tekst=""):
    try:
        print(tekst, flush=True)
    except (OSError, ValueError):
        pass
    if tekst:
        log.info(tekst)


# --- akcje ------------------------------------------------------------------

def szukaj_akcji(rynek, db, teraz_utc, dzis, niedawne, wymus):
    """Zwraca (pomysły-kandydaci, ile przejrzano, pompki, uwaga-lub-None)."""
    plik = sciezka("dane", "tickery_usa.txt" if rynek == "USA" else "tickery_pl.txt")
    tickery = akcje.wczytaj_tickery(plik)
    if not tickery:
        raise BladSieci(f"pusta lista spółek ({os.path.basename(plik)})")
    indeks = akcje.INDEKS[rynek]
    dodatkowe = [indeks] + ([akcje.KURS_USD] if rynek == "USA" else [])
    notowania = akcje.pobierz_notowania(tickery + dodatkowe, teraz_utc=teraz_utc)
    ile_ok = sum(1 for t in tickery if t in notowania)
    if ile_ok == 0 or ile_ok < len(tickery) // 2:
        raise BladSieci(f"Yahoo zwróciło notowania tylko dla {ile_ok} z {len(tickery)} spółek")

    wszystkie = {}
    for t in tickery:
        if t in notowania:
            m = akcje.metryki(t, notowania[t])
            if m:
                wszystkie[t] = m
    data_rynku = Counter(m["data_danych"] for m in wszystkie.values()).most_common(1)[0][0]
    klucz = f"dane_{rynek}"
    if not wymus and baza.meta(db, klucz) == data_rynku.isoformat():
        return [], 0, [], f"{raport.NAZWA_RYNKU[rynek]}: brak nowej sesji od ostatniego przebiegu (weekend lub święto) - pomijam."

    ind_m = akcje.metryki(indeks, notowania[indeks]) if indeks in notowania else None
    indeks_5d = ind_m["zm_5d"] if ind_m else 0.0
    indeks_cena = ind_m["cena"] if ind_m else None
    kurs_pln = 1.0
    if rynek == "USA":
        kurs_pln = float(notowania[akcje.KURS_USD]["Close"].iloc[-1]) if akcje.KURS_USD in notowania else None

    kandydaci, pompki, zepsute = [], [], []
    for t, m in wszystkie.items():
        if m["data_danych"] < data_rynku - timedelta(days=4):
            continue   # notowania zawieszone / stare dane
        odrz = sygnaly.odrzuc_akcje(m)
        if odrz:
            if odrz[1]:
                pompki.append((t, odrz[0]))
            if odrz[0] == "podejrzane dane" and m["cena"] * 1.0 >= sygnaly.MIN_CENA[rynek]:
                zepsute.append(t)
            continue
        if (rynek, t) in niedawne:
            continue
        lista = sygnaly.sygnaly_akcji(m, indeks_5d)
        if sygnaly.suma_punktow(lista) >= sygnaly.MIN_PUNKTY_KANDYDAT:
            sila = abs(m["zm_1d"]) / m["sigma"] if m["sigma"] > 0 else 0
            kandydaci.append((sygnaly.suma_punktow(lista), sila, m, lista))
    kandydaci.sort(key=lambda k: (-k[0], -k[1]))

    gotowe = []
    for _, _, m, lista in kandydaci[:ILE_SPRAWDZAC_DOKLADNIE[rynek]]:
        szczeg = akcje.szczegoly(m["symbol"], dzis)
        nagl = wiadomosci.naglowki(szczeg["nazwa"], rynek) if szczeg.get("nazwa") else None
        zle = wiadomosci.zle_wiesci(nagl) if nagl is not None else None
        m["_kody"] = tuple(s.kod for s in lista)
        lista = lista + sygnaly.dodatki_akcji(m, szczeg, zle, szczeg.get("dni_do_wynikow"), szczeg.get("dni_od_wynikow"),
                                              ile_naglowkow=len(nagl or []))
        if zle:   # złe nagłówki pokazujemy jako pierwsze
            nagl = zle + [n for n in nagl if n not in zle]
        gotowe.append(pomysly.zbuduj_akcje(m, szczeg, lista, nagl, zle, indeks_cena, kurs_pln, indeks_5d))
        time.sleep(0.4)
    baza.ustaw_meta(db, klucz, data_rynku.isoformat())
    uwaga = None
    if zepsute:
        log.info("Podejrzane dane Yahoo: %s", ", ".join(zepsute))
        uwaga = (f"{raport.NAZWA_RYNKU[rynek]}: pominąłem {', '.join(zepsute[:5])}" + (" i inne" if len(zepsute) > 5 else "")
                 + " - Yahoo ma dla nich dziś zepsute dane (zerowy obrót).")
    return gotowe, len(wszystkie), pompki, uwaga


# --- krypto -----------------------------------------------------------------

def szukaj_krypto(cfg, db, dzis, niedawne):
    surowe = krypto.pobierz_rynek(cfg.krypto_top)
    if not isinstance(surowe, list) or not surowe:
        raise BladSieci("CoinGecko zwróciło pustą listę")
    surowe = surowe[: cfg.krypto_top]
    trending = krypto.popularne()
    srednie = baza.sredni_wolumen_krypto(db, dzis, sygnaly.KRYPTO_MIN_DNI_HISTORII)
    monety = [krypto.metryki(c, srednie.get(c["id"]), trending) for c in surowe if c.get("current_price")]
    btc = next((m for m in monety if m["id"] == krypto.INDEKS_ID), None)

    kandydaci, pompki, przejrzane = [], [], 0
    for m in monety:
        odrz = sygnaly.odrzuc_krypto(m, cfg.krypto_pomijaj)
        if odrz:
            if odrz[1]:
                pompki.append((m["nazwa"], odrz[0]))
            continue
        przejrzane += 1
        if ("KRYPTO", m["id"]) in niedawne:
            continue
        lista = sygnaly.sygnaly_krypto(m)
        if sygnaly.suma_punktow(lista) >= sygnaly.MIN_PUNKTY_KANDYDAT:
            kandydaci.append((sygnaly.suma_punktow(lista), -(m["ranking"] or 999), m, lista))
    kandydaci.sort(key=lambda k: (-k[0], -k[1]))

    gotowe = []
    for _, _, m, lista in kandydaci[:ILE_SPRAWDZAC_DOKLADNIE["KRYPTO"]]:
        nagl = wiadomosci.naglowki(m["nazwa"], "KRYPTO", dni=3)
        zle = wiadomosci.zle_wiesci(nagl) if nagl is not None else None
        gotowe.append(pomysly.zbuduj_krypto(m, lista, nagl, zle, btc, dzis))
        time.sleep(0.4)
    baza.zapisz_krypto_dzien(db, dzis, surowe)
    return gotowe, przejrzane, pompki


# --- przebieg ---------------------------------------------------------------

def przebieg(cfg, db, teraz_utc=None, dzis=None, wymus=False):
    """Cały dzienny przebieg. Zwraca raport (słownik) - wysyłką zajmuje się main()."""
    teraz_utc = teraz_utc or datetime.now(timezone.utc)
    dzis = dzis or datetime.now().date()
    start = baza.dzien_startu(db, dzis)
    dzien_nr = (dzis - start).days + 1
    tryb = "papier" if dzien_nr <= cfg.papier_dni else "po_papierze"
    bledy, uwagi, pompki, kandydaci, przejrzane = [], [], [], [], {}

    pisz("Sprawdzam stare pomysły...")
    try:
        nowe_wyniki, bl = wyniki.sprawdz(db, cfg, teraz_utc, dzis)
        bledy += bl
    except Exception as e:
        log.error("wyniki: %s", traceback.format_exc())
        nowe_wyniki = []
        bledy.append(f"Sprawdzanie starych pomysłów nie zadziałało ({e}).")

    niedawne = baza.niedawno_podsuniete(db, dzis, cfg.nie_powtarzaj_dni)
    for rynek in ("USA", "PL"):
        if rynek not in cfg.rynki:
            continue
        pisz(f"Przeglądam {raport.NAZWA_RYNKU[rynek]} (Yahoo Finance)...")
        try:
            k, n, pm, uwaga = szukaj_akcji(rynek, db, teraz_utc, dzis, niedawne, wymus)
            kandydaci += k
            pompki += pm
            if uwaga:
                uwagi.append(uwaga)
            if n:
                przejrzane[rynek] = n
        except Exception as e:
            log.error("%s: %s", rynek, traceback.format_exc())
            bledy.append(f"{raport.NAZWA_RYNKU[rynek]}: nie udało się pobrać danych ({e}). Dziś bez tego rynku.")
    if "KRYPTO" in cfg.rynki:
        pisz("Przeglądam kryptowaluty (CoinGecko)...")
        try:
            k, n, pm = szukaj_krypto(cfg, db, dzis, niedawne)
            kandydaci += k
            pompki += pm
            przejrzane["KRYPTO"] = n
        except Exception as e:
            log.error("KRYPTO: %s", traceback.format_exc())
            bledy.append(f"kryptowaluty: nie udało się pobrać danych ({e}). Dziś bez tego rynku.")

    wybrane = pomysly.wybierz(kandydaci, cfg.ile_max, cfg.max_krypto)
    for p in wybrane:
        if p["rynek"] == "USA" and not p.get("kurs_pln"):
            uwagi.append("Nie udało się pobrać kursu dolara - wynik w zł dla akcji USA policzę bez zmiany kursu.")
            break
    for p in wybrane:
        baza.zapisz_pomysl(db, p, cfg.kwota, tryb, teraz_utc)
    baza.ustaw_meta(db, "ostatni_przebieg", dzis.isoformat())

    return {
        "naglowek": raport.naglowek(dzis, dzien_nr, cfg, przejrzane, len(wybrane)),
        "pomysly": [raport.embed_pomyslu(i, p, cfg.kwota) for i, p in enumerate(wybrane, 1)],
        "stopka": raport.stopka(dzis, pompki, nowe_wyniki, baza.bilans(db), bledy, uwagi, cfg.koszt_proc),
        "ile": len(wybrane), "bledy": bledy,
    }


def pokaz_wyniki(db):
    bil = baza.bilans(db)
    ile = db.execute("SELECT COUNT(*) AS n FROM pomysly").fetchone()["n"]
    pisz(f"Zapisanych pomysłów: {ile}")
    if not bil:
        pisz("Żaden pomysł nie ma jeszcze wyniku. Pierwsze wyniki pojawią się 7 dni po pierwszym pomyśle.")
    else:
        for l in raport.linie_bilansu(bil, wczytaj_ustawienia().koszt_proc):
            pisz(l)
        for h in baza.HORYZONTY:
            wg = baza.bilans_wg_sygnalu(db, h)
            if wg:
                pisz(f"\nKtóre sygnały działały (po {h} dniach):")
                for kod, b in sorted(wg.items(), key=lambda x: -x[1]["n"]):
                    pisz(f"  {kod:<16} {b['n']:>3} pomysłów, średnio {proc(b['sr'])} (rynek {proc(b['sr_ind'])})")
    cel = sciezka("wyniki.csv")
    try:
        baza.eksport_csv(db, cel)
        pisz(f"\nPełna lista zapisana do pliku: {cel} (otwórz w Excelu)")
    except PermissionError:
        pisz("\nNie mogę zapisać wyniki.csv - zamknij ten plik w Excelu i spróbuj ponownie.")


def test_zrodel(cfg):
    """Sprawdza po kolei wszystko, czego bot potrzebuje. Zwraca True, gdy wszystko działa."""
    ok = True

    def punkt(nazwa, fn):
        nonlocal ok
        try:
            pisz(f"[ OK ] {nazwa}: {fn()}")
        except Exception as e:
            ok = False
            pisz(f"[BŁĄD] {nazwa}: {e}")

    pisz(f"Bot Okazje {WERSJA}, Python {sys.version.split()[0]}")

    def yahoo():
        n = akcje.pobierz_notowania(["AAPL", "PKN.WA", akcje.KURS_USD], okres="1mo")
        brak = [t for t in ("AAPL", "PKN.WA", akcje.KURS_USD) if t not in n]
        if brak:
            raise BladSieci("brak notowań dla: " + ", ".join(brak))
        return f"Apple {n['AAPL']['Close'].iloc[-1]:.2f} USD, Orlen {n['PKN.WA']['Close'].iloc[-1]:.2f} zł"

    def gecko():
        d = krypto.pobierz_rynek(10)
        return f"{d[0]['name']} {d[0]['current_price']:.0f} zł"

    def news():
        n = wiadomosci.naglowki("Apple Inc.", "USA")
        if n is None:
            raise BladSieci("nie udało się pobrać")
        return f"{len(n)} nagłówków"

    def dc():
        if not cfg.webhook:
            raise BladSieci("brak adresu webhooka w ustawienia.ini (sekcja [discord])")
        if not ustawienia.webhook_ok(cfg.webhook):
            raise BladSieci("adres webhooka powinien zaczynać się od https://discord.com/api/webhooks/")
        discord.wyslij(cfg.webhook, tresc="✅ Bot Okazje: wiadomość próbna. Połączenie z Discordem działa.")
        return "wysłano wiadomość próbną - sprawdź kanał"

    punkt("Yahoo Finance (akcje)", yahoo)
    punkt("CoinGecko (krypto)", gecko)
    punkt("Google News (nagłówki)", news)
    punkt("Discord", dc)
    pisz("\nWszystko działa." if ok else "\nCoś nie działa - patrz wiersze [BŁĄD] powyżej.")
    return ok


def wczytaj_ustawienia():
    return ustawienia.wczytaj(sciezka("ustawienia.ini"))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Bot Okazje - pomysły do sprawdzenia. Niczego nie kupuje.")
    ap.add_argument("--na-sucho", action="store_true")
    ap.add_argument("--wymus", action="store_true")
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--wyniki", action="store_true")
    a = ap.parse_args(argv)
    ustaw_logi()
    try:
        cfg = wczytaj_ustawienia()
    except ustawienia.BladUstawien as e:
        pisz(f"BŁĄD w ustawieniach: {e}")
        return 2
    plik_bazy = sciezka("pomysly.db")

    if a.test:
        return 0 if test_zrodel(cfg) else 1
    if a.wyniki:
        pokaz_wyniki(baza.otworz(plik_bazy))
        return 0

    db = baza.otworz(plik_bazy, w_pamieci=a.na_sucho)
    dzis = datetime.now().date()
    if not a.wymus and not a.na_sucho and baza.meta(db, "ostatni_przebieg") == dzis.isoformat():
        pisz("Bot już dziś działał - nic nie robię. (Żeby uruchomić mimo to: python bot.py --wymus)")
        return 0
    wysylac = bool(cfg.webhook) and not a.na_sucho
    if cfg.webhook and not ustawienia.webhook_ok(cfg.webhook):
        pisz("BŁĄD: adres webhooka w ustawienia.ini powinien zaczynać się od https://discord.com/api/webhooks/")
        return 2
    try:
        r = przebieg(cfg, db, dzis=dzis, wymus=a.wymus or a.na_sucho)
    except Exception as e:
        log.error("przebieg: %s", traceback.format_exc())
        pisz(f"BŁĄD: bot się wyłożył ({type(e).__name__}: {e}). Szczegóły w logi\\bot.log")
        if wysylac:
            try:
                discord.wyslij(cfg.webhook, tresc=f"❗ Bot Okazje: dzisiejszy przebieg się nie udał ({type(e).__name__}: {e}).")
            except discord.BladDiscorda:
                pass
        return 1

    tekst = raport.jako_tekst(r)
    pisz()
    try:
        print(tekst, flush=True)
    except (OSError, ValueError):
        pass
    if a.na_sucho:
        pisz("[na sucho] Nic nie zapisałem i nic nie wysłałem.")
        return 0
    os.makedirs(sciezka("raporty"), exist_ok=True)
    with open(sciezka("raporty", f"{dzis.isoformat()}.txt"), "w", encoding="utf-8-sig") as f:
        f.write(tekst)
    if not cfg.webhook:
        pisz("Uwaga: brak adresu webhooka w ustawienia.ini - raport jest tylko w folderze 'raporty'.")
        return 0
    try:
        discord.wyslij_raport(cfg.webhook, r)
        pisz("Wysłano na Discorda.")
    except discord.BladDiscorda as e:
        pisz(f"BŁĄD: nie udało się wysłać na Discorda: {e}. Raport jest w folderze 'raporty'.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
