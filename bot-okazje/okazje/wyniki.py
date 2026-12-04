"""Sprawdzanie starych pomysłów: ile bym zarobił / stracił po 7, 30 i 90 dniach."""
import logging
from datetime import date, datetime, timedelta, timezone

from . import akcje, baza, krypto
from .siec import BladSieci

log = logging.getLogger("okazje")


def pierwsza_od(seria, cel):
    """seria: posortowana lista (klucz, cena). Pierwszy wpis z kluczem >= cel albo None."""
    for k, c in seria:
        if k >= cel:
            return k, c
    return None


def ostatnia_do(seria, cel):
    """Ostatni wpis z kluczem <= cel albo None."""
    wynik = None
    for k, c in seria:
        if k <= cel:
            wynik = (k, c)
        else:
            break
    return wynik


def policz(p0, p1, i0, i1, kurs0, kurs1, stawka, koszt_proc):
    """Zwrot instrumentu, zwrot indeksu i wynik w zł na stawce.

    wynik_pln uwzględnia zmianę kursu waluty i założony koszt transakcji (kupno + sprzedaż).
    """
    zwrot = p1 / p0 - 1
    zwrot_indeksu = (i1 / i0 - 1) if (i0 and i1) else None
    waluta = (kurs1 / kurs0) if (kurs0 and kurs1) else 1.0
    wynik_pln = stawka * ((1 + zwrot) * waluta - 1) - stawka * koszt_proc / 100.0
    return {"zwrot": zwrot, "zwrot_indeksu": zwrot_indeksu, "wynik_pln": wynik_pln}


def _seria_dni(df):
    return [(ix.date(), float(c)) for ix, c in df["Close"].items()]


def sprawdz(db, cfg, teraz_utc, dzis):
    """Sprawdza wszystko, czemu minął termin. Zwraca (świeżo policzone wyniki, komunikaty o błędach)."""
    pobierz_notowania, historia_cen = akcje.pobierz_notowania, krypto.historia_cen
    termin = baza.do_sprawdzenia(db, dzis)
    if not termin:
        return [], []
    nowe, bledy = [], []

    # --- akcje: jedno pobranie dla wszystkich ---
    akcyjne = [(p, h) for p, h in termin if p["rynek"] != "KRYPTO"]
    if akcyjne:
        od = min(date.fromisoformat(p["data_danych"]) for p, _ in akcyjne) - timedelta(days=10)
        tickery = {p["symbol"] for p, _ in akcyjne} | {p["indeks_symbol"] for p, _ in akcyjne if p["indeks_symbol"]}
        if any(p["waluta"] == "USD" for p, _ in akcyjne):
            tickery.add(akcje.KURS_USD)
        try:
            notowania = pobierz_notowania(sorted(tickery), start=od.isoformat(), teraz_utc=teraz_utc)
            if not notowania:
                raise BladSieci("Yahoo nie zwróciło żadnych notowań")
        except Exception as e:
            bledy.append(f"Nie udało się sprawdzić starych pomysłów na akcje ({e}). Spróbuję jutro.")
            notowania = None
        if notowania is not None:
            serie = {t: _seria_dni(df) for t, df in notowania.items()}
            for p, h in akcyjne:
                d0 = date.fromisoformat(p["data_danych"])
                cel = d0 + timedelta(days=h)
                s = serie.get(p["symbol"], [])
                trafienie = pierwsza_od(s, cel)
                if trafienie is None:
                    if dzis - cel > timedelta(days=baza.BRAK_DANYCH_PO_DNIACH):
                        baza.zapisz_wynik(db, p["id"], h, dzis, None, None, None, None, None)
                        nowe.append({"pomysl": p, "horyzont": h, "brak": True})
                    continue
                d1, p1 = trafienie
                wej = ostatnia_do(s, d0)
                p0 = wej[1] if wej and wej[0] == d0 else p["cena_wejscia"]
                si = serie.get(p["indeks_symbol"] or "", [])
                i0, i1 = ostatnia_do(si, d0), ostatnia_do(si, d1)
                kurs1 = None
                if p["waluta"] == "USD":
                    k = ostatnia_do(serie.get(akcje.KURS_USD, []), d1)
                    kurs1 = k[1] if k else None
                w = policz(p0, p1, i0[1] if i0 else None, i1[1] if i1 else None,
                           p["kurs_pln"], kurs1, p["stawka_pln"], cfg.koszt_proc)
                baza.zapisz_wynik(db, p["id"], h, dzis, d1, p1, w["zwrot"], w["zwrot_indeksu"], w["wynik_pln"])
                nowe.append({"pomysl": p, "horyzont": h, "data_ceny": d1, **w})

    # --- krypto: jedno zapytanie na monetę (CoinGecko ma ostry limit) ---
    kryptowe = [(p, h) for p, h in termin if p["rynek"] == "KRYPTO"]
    if kryptowe:
        cache = {}

        def seria(coin_id, od_ts):
            if coin_id not in cache:
                dni = (teraz_utc.timestamp() - od_ts) / 86400 + 2
                cache[coin_id] = historia_cen(coin_id, dni)
            return cache[coin_id]

        najstarszy = min(datetime.fromisoformat(p["utworzono"]).timestamp() for p, _ in kryptowe)
        for p, h in kryptowe:
            t0 = datetime.fromisoformat(p["utworzono"]).timestamp()
            cel = t0 + h * 86400
            if cel > teraz_utc.timestamp():
                continue
            try:
                trafienie = pierwsza_od(seria(p["symbol"], najstarszy), cel)
                i1 = None
                if p["indeks_symbol"] and p["indeks_wejscie"]:
                    ti = pierwsza_od(seria(p["indeks_symbol"], najstarszy), cel)
                    i1 = ti[1] if ti else None
            except (BladSieci, KeyError, TypeError, ValueError) as e:
                bledy.append(f"Nie udało się sprawdzić starych pomysłów krypto ({e}). Spróbuję jutro.")
                break
            if trafienie is None:
                continue
            ts1, p1 = trafienie
            d1 = datetime.fromtimestamp(ts1, timezone.utc).date()
            w = policz(p["cena_wejscia"], p1, p["indeks_wejscie"], i1, None, None, p["stawka_pln"], cfg.koszt_proc)
            baza.zapisz_wynik(db, p["id"], h, dzis, d1, p1, w["zwrot"], w["zwrot_indeksu"], w["wynik_pln"])
            nowe.append({"pomysl": p, "horyzont": h, "data_ceny": d1, **w})
    return nowe, list(dict.fromkeys(bledy))
