"""Składanie pomysłu: osobno FAKTY (liczby ze źródeł), osobno PRZYPUSZCZENIA bota."""
from . import akcje, krypto, sygnaly
from .fmt import cena, dni, duza, dzien, liczba, proc


def _wiesci_fakt(naglowki, zle, dni):
    if naglowki is None:
        return "Nagłówki: nie udało się dziś pobrać."
    if not naglowki:
        return f"Nagłówki z {dni} dni: bot nic nie znalazł."
    if zle:
        return f"Nagłówki z {dni} dni: {len(naglowki)}, w tym ze słowami-ostrzeżeniami: {len(zle)} - przeczytaj je."
    return f"Nagłówki z {dni} dni: {len(naglowki)}, słów-ostrzeżeń brak (bot zna tylko listę słów, treści nie rozumie)."


def _hipotezy(lista_sygnalow, pole, ile):
    wazne = sorted(lista_sygnalow, key=lambda s: -abs(s.punkty))
    return list(dict.fromkeys(getattr(s, pole) for s in wazne if getattr(s, pole)))[:ile]


def zbuduj_akcje(m, szczeg, lista_sygnalow, naglowki, zle, indeks_cena, kurs_pln, indeks_5d):
    rynek, symbol = m["rynek"], m["symbol"]
    waluta = akcje.WALUTA[rynek]
    kody = [s.kod for s in lista_sygnalow]
    poziom, powody = sygnaly.ryzyko_akcji(m, szczeg, kody, szczeg.get("dni_do_wynikow"))

    sektor = szczeg.get("sektor")
    opis = [akcje.SEKTORY.get(sektor, sektor)] if sektor else []
    if szczeg.get("branza"):
        opis.append(f"ang. {szczeg['branza']}")
    opis.append("giełda w Warszawie" if rynek == "PL" else "giełda w USA")
    co_to = f"{szczeg.get('nazwa') or symbol} - " + ", ".join(opis) + "."

    fakty = [f"Kurs {cena(m['cena'], waluta)} (zamknięcie {dzien(m['data_danych'])}) · 1 dzień {proc(m['zm_1d'])} · "
             f"5 sesji {proc(m['zm_5d'])} ({akcje.INDEKS_NAZWA[rynek]}: {proc(indeks_5d)})"]
    szczyt = "na rocznym szczycie" if m["od_szczytu"] > -0.0005 else f"od rocznego szczytu {proc(m['od_szczytu'])}"
    wiersz = f"Miesiąc {proc(m['zm_21d'])} · 3 mies. {proc(m['zm_63d'])} · {szczyt}"
    if m.get("nad_sr200") is not None:
        wiersz += " · powyżej średniej z 200 sesji" if m["nad_sr200"] else " · poniżej średniej z 200 sesji"
    fakty.append(wiersz)
    fakty.append(f"Obrót ostatniej sesji: {liczba(m['obrot_x'], 1)}× średniej z 20 sesji")
    firma = []
    if szczeg.get("kapitalizacja"):
        firma.append(f"wartość {duza(szczeg['kapitalizacja'], szczeg.get('waluta') or waluta)}")
    if szczeg.get("cz") and szczeg["cz"] > 0:
        firma.append(f"cena/zysk {liczba(szczeg['cz'], 1)}")
    if szczeg.get("przychody_rr") is not None:
        firma.append(f"przychody {proc(szczeg['przychody_rr'])} r/r")
    if szczeg.get("zysk_rr") is not None:
        firma.append(f"zysk {proc(szczeg['zysk_rr'])} r/r")
    if szczeg.get("marza") is not None:
        firma.append(f"marża netto {proc(szczeg['marza'], znak=False)}")
    fakty.append("Spółka: " + " · ".join(firma) if firma else "Spółka: danych finansowych nie udało się dziś pobrać.")
    cel, n_an = szczeg.get("cel_analitykow"), szczeg.get("n_analitykow") or 0
    if cel and n_an >= 5:
        fakty.append(f"Analitycy ({n_an}): średnia cena docelowa {cena(cel, waluta)}, czyli {proc(cel / m['cena'] - 1)} "
                     f"(to ich opinia, nie fakt)")
    if szczeg.get("dni_od_wynikow") is not None and szczeg["dni_od_wynikow"] <= 4:
        kiedy = "dzisiaj" if szczeg["dni_od_wynikow"] == 0 else f"{dni(szczeg['dni_od_wynikow'])} temu"
        fakty.append(f"Wyniki finansowe: podane {kiedy}")
    elif szczeg.get("data_wynikow"):
        fakty.append(f"Najbliższe wyniki finansowe: {dzien(szczeg['data_wynikow'])} (za {dni(szczeg['dni_do_wynikow'])})")
    fakty.append(_wiesci_fakt(naglowki, zle, 5))

    zrodla = [("Yahoo Finance", akcje.link_yahoo(symbol))]
    if rynek == "PL":
        zrodla.append(("Stooq", akcje.link_stooq(symbol)))
    return {
        "rynek": rynek, "symbol": symbol, "nazwa": szczeg.get("nazwa") or symbol, "sektor": sektor or symbol,
        "co_to": co_to, "sygnaly": lista_sygnalow, "punkty": sygnaly.suma_punktow(lista_sygnalow),
        "ryzyko": poziom, "ryzyko_powody": powody, "fakty": fakty,
        "dlaczego": _hipotezy(lista_sygnalow, "dlaczego", 2), "co_zle": _hipotezy(lista_sygnalow, "co_zle", 2),
        "naglowki": (naglowki or [])[:2], "zrodla": zrodla,
        "cena": m["cena"], "waluta": waluta, "data_danych": m["data_danych"], "kurs_pln": kurs_pln,
        "indeks_symbol": akcje.INDEKS[rynek], "indeks_cena": indeks_cena,
    }


def zbuduj_krypto(c, lista_sygnalow, naglowki, zle, btc, dzis):
    poziom, powody = sygnaly.ryzyko_krypto(c)
    fakty = [f"Cena {cena(c['cena'], 'PLN')} (CoinGecko, {dzien(dzis)}) · 24 h {proc(c.get('zm_24h'))} · "
             f"7 dni {proc(c.get('zm_7d'))} · 30 dni {proc(c.get('zm_30d'))}"]
    wiersz = [f"Nr {c['ranking']} na świecie wg wartości ({duza(c['kapitalizacja'], 'PLN')})"]
    if c.get("zm_1r") is not None:
        wiersz.append(f"rok {proc(c['zm_1r'])}")
    if c.get("od_szczytu") is not None:
        wiersz.append(f"od rekordu {proc(c['od_szczytu'])}")
    fakty.append(" · ".join(wiersz))
    obrot = f"Obrót z 24 h: {duza(c.get('wolumen'), 'PLN')}"
    if c.get("wolumen_x") is not None:
        obrot += f" = {liczba(c['wolumen_x'], 1)}× średniej z ostatnich dni (własne zapisy bota)"
    else:
        obrot += " (czy to nietypowo dużo, bot oceni po ok. tygodniu zbierania danych)"
    fakty.append(obrot)
    if btc and c["id"] != krypto.INDEKS_ID:
        fakty.append(f"Bitcoin dla porównania: 24 h {proc(btc.get('zm_24h'))} · 7 dni {proc(btc.get('zm_7d'))}")
    if c.get("trending"):
        fakty.append("Jest dziś na liście najczęściej szukanych w CoinGecko")
    fakty.append(_wiesci_fakt(naglowki, zle, 3))
    return {
        "rynek": "KRYPTO", "symbol": c["id"], "nazwa": f"{c['nazwa']} ({c['symbol']})", "sektor": "krypto",
        "co_to": f"{c['nazwa']} ({c['symbol']}) - kryptowaluta, nr {c['ranking']} na świecie wg wartości rynkowej.",
        "sygnaly": lista_sygnalow, "punkty": sygnaly.suma_punktow(lista_sygnalow),
        "ryzyko": poziom, "ryzyko_powody": powody, "fakty": fakty,
        "dlaczego": _hipotezy(lista_sygnalow, "dlaczego", 2),
        "co_zle": (_hipotezy(lista_sygnalow, "co_zle", 1) + ["Krypto nie ma zysków ani majątku jak firma. Możesz stracić całość."]),
        "naglowki": (naglowki or [])[:2], "zrodla": [("CoinGecko", krypto.link(c["id"]))],
        "cena": c["cena"], "waluta": "PLN", "data_danych": dzis, "kurs_pln": 1.0,
        # punkt odniesienia dla krypto to Bitcoin; samego Bitcoina nie porównujemy z nim samym
        "indeks_symbol": None if c["id"] == krypto.INDEKS_ID else krypto.INDEKS_ID,
        "indeks_cena": None if c["id"] == krypto.INDEKS_ID else (btc or {}).get("cena"),
    }


def wybierz(kandydaci, ile_max, max_krypto, max_na_sektor=2):
    """Najlepsze pomysły: wg punktów, najwyżej 2 z jednego sektora, najwyżej max_krypto kryptowalut."""
    kolejnosc = {"niskie": 0, "średnie": 1, "wysokie": 2}
    dobre = [k for k in kandydaci if k["punkty"] >= sygnaly.MIN_PUNKTY_POMYSL]
    dobre.sort(key=lambda k: (-k["punkty"], kolejnosc.get(k["ryzyko"], 1), k["symbol"]))
    wybrane, sektory, n_krypto = [], {}, 0
    for k in dobre:
        if len(wybrane) >= ile_max:
            break
        if k["rynek"] == "KRYPTO":
            if n_krypto >= max_krypto:
                continue
            n_krypto += 1
        else:
            if sektory.get(k["sektor"], 0) >= max_na_sektor:
                continue
            sektory[k["sektor"]] = sektory.get(k["sektor"], 0) + 1
        wybrane.append(k)
    return wybrane
