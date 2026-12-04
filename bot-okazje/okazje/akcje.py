"""Akcje: notowania i dane o spółkach z Yahoo Finance (biblioteka yfinance, nieoficjalna)."""
import logging
import os
import time
from datetime import datetime, timedelta, timezone

from .siec import BladSieci, pobierz

log = logging.getLogger("okazje")

INDEKS = {"USA": "SPY", "PL": "ETFBW20TR.WA"}   # fundusze ETF na S&P 500 i WIG20 (z dywidendami)
INDEKS_NAZWA = {"USA": "S&P 500", "PL": "WIG20"}
WALUTA = {"USA": "USD", "PL": "PLN"}
KURS_USD = "USDPLN=X"
# (strefa czasowa, godzina zamknięcia sesji + zapas)
_SESJA = {"USA": ("America/New_York", 16, 20), "PL": ("Europe/Warsaw", 17, 20)}

SEKTORY = {
    "Technology": "technologia", "Financial Services": "finanse", "Healthcare": "ochrona zdrowia",
    "Consumer Cyclical": "dobra konsumpcyjne (cykliczne)", "Consumer Defensive": "dobra podstawowe",
    "Industrials": "przemysł", "Energy": "energia i paliwa", "Utilities": "media (prąd, gaz, woda)",
    "Basic Materials": "surowce", "Real Estate": "nieruchomości", "Communication Services": "komunikacja i media",
}


def wczytaj_tickery(sciezka):
    if not os.path.exists(sciezka):
        return []
    with open(sciezka, encoding="utf-8-sig") as f:
        linie = [l.split("#")[0].strip().upper() for l in f]
    return list(dict.fromkeys(l for l in linie if l))


def rynek_tickera(t):
    return "PL" if t.upper().endswith(".WA") else "USA"


def _czas_lokalny(rynek, teraz_utc):
    from zoneinfo import ZoneInfo
    return teraz_utc.astimezone(ZoneInfo(_SESJA[rynek][0]))


def utnij_niepelna_sesje(df, rynek, teraz_utc=None):
    """Jeśli sesja jeszcze trwa, ostatni wiersz to niepełny dzień (zaniżony obrót) - wyrzucamy go."""
    if df is None or len(df) == 0 or rynek not in _SESJA:
        return df
    teraz_utc = teraz_utc or datetime.now(timezone.utc)
    lok = _czas_lokalny(rynek, teraz_utc)
    _, godz, minuta = _SESJA[rynek]
    ostatni = df.index[-1].date()
    if ostatni > lok.date() or (ostatni == lok.date() and (lok.hour, lok.minute) < (godz, minuta)):
        return df.iloc[:-1]
    return df


def _ostatnie_zamkniecie(ticker):
    """(dzień, cena) ostatniego kursu wg Yahoo albo None."""
    import yfinance as yf
    try:
        meta = yf.Ticker(ticker).get_history_metadata() or {}
        cena, czas = meta.get("regularMarketPrice"), meta.get("regularMarketTime")
        if not cena or czas is None:
            return None
        if isinstance(czas, (int, float)):
            from zoneinfo import ZoneInfo
            czas = datetime.fromtimestamp(czas, ZoneInfo(meta.get("exchangeTimezoneName") or "UTC"))
        return czas.date(), float(cena)
    except Exception as e:
        log.info("Yahoo: brak ostatniego kursu %s (%s)", ticker, e)
        return None


def pobierz_notowania(tickery, okres="1y", start=None, teraz_utc=None, paczka=150):
    """Zwraca {ticker: DataFrame z kolumnami Close, Volume} (ceny skorygowane o dywidendy i splity)."""
    from concurrent.futures import ThreadPoolExecutor

    import pandas as pd
    import yfinance as yf
    logging.getLogger("yfinance").setLevel(logging.CRITICAL)
    wynik, bez_zamkniecia = {}, {}
    tickery = list(dict.fromkeys(tickery))
    for i in range(0, len(tickery), paczka):
        czesc = tickery[i:i + paczka]
        kw = dict(interval="1d", group_by="ticker", auto_adjust=True, progress=False, threads=True)
        if start:
            kw["start"] = start
        else:
            kw["period"] = okres
        try:
            df = yf.download(czesc, **kw)
        except Exception as e:  # yfinance rzuca różne wyjątki
            log.warning("Yahoo: paczka %d-%d nie pobrana (%s)", i, i + len(czesc), e)
            continue
        if df is None or len(df) == 0:
            continue
        for t in czesc:
            try:
                sub = df[t] if isinstance(df.columns, pd.MultiIndex) else df
            except KeyError:
                continue
            if "Close" not in sub.columns:
                continue
            sub = sub[["Close", "Volume"]].copy()
            sub["Volume"] = sub["Volume"].fillna(0)
            if getattr(sub.index, "tz", None) is not None:
                sub.index = sub.index.tz_localize(None)
            pelne = sub.dropna(subset=["Close"])
            if len(pelne) == 0:
                continue
            # Yahoo dla GPW często podaje ostatnią sesję bez kursu zamknięcia (jest tylko obrót).
            # Kurs jest wtedy osobno - dociągamy go niżej.
            ogon = sub.loc[sub.index > pelne.index[-1]]
            ogon = ogon[ogon["Volume"] > 0]
            if len(ogon):
                bez_zamkniecia[t] = (ogon.index[-1], float(ogon["Volume"].iloc[-1]))
            wynik[t] = pelne

    if bez_zamkniecia:
        with ThreadPoolExecutor(8) as pula:
            kursy = dict(zip(bez_zamkniecia, pula.map(_ostatnie_zamkniecie, bez_zamkniecia)))
        for t, (dzien_sesji, obrot) in bez_zamkniecia.items():
            k = kursy.get(t)
            if k and k[0] == dzien_sesji.date():
                wynik[t].loc[dzien_sesji] = [k[1], obrot]

    for t in list(wynik):
        if t != KURS_USD:
            wynik[t] = utnij_niepelna_sesje(wynik[t], rynek_tickera(t), teraz_utc)
        if len(wynik[t]) == 0:
            del wynik[t]
    return wynik


def metryki(symbol, df):
    """Liczby z notowań jednej spółki. Zwraca None, gdy danych jest za mało."""
    n = len(df)
    if n < 25:
        return None
    c, v = df["Close"], df["Volume"]
    ostatnia = float(c.iloc[-1])
    if ostatnia <= 0:
        return None

    def zmiana(k):
        return float(c.iloc[-1] / c.iloc[-1 - k] - 1) if n > k and c.iloc[-1 - k] > 0 else 0.0

    sr_obrot = float(v.iloc[-21:-1].mean())
    zwroty = c.pct_change().dropna().iloc[-60:]
    szczyt = float(c.iloc[-252:].max())
    return {
        "symbol": symbol,
        "rynek": rynek_tickera(symbol),
        "data_danych": df.index[-1].date(),
        "n_sesji": n,
        "cena": ostatnia,
        "zm_1d": zmiana(1), "zm_5d": zmiana(5), "zm_21d": zmiana(21), "zm_63d": zmiana(63),
        "obrot_x": float(v.iloc[-1] / sr_obrot) if sr_obrot > 0 else 0.0,
        "sigma": float(zwroty.std()) if len(zwroty) > 5 else 0.0,
        "od_szczytu": ostatnia / szczyt - 1 if szczyt > 0 else 0.0,
        "dolek_52t": float(c.iloc[-252:].min()), "szczyt_52t": szczyt,
        "nad_sr200": bool(ostatnia > float(c.iloc[-200:].mean())) if n >= 200 else None,
        "wartosc_obrotu": float((c.iloc[-20:] * v.iloc[-20:]).mean()),
        # zerowy obrót w kilku z ostatnich sesji = Yahoo ma dla tej spółki zepsute dane
        "podejrzane_dane": bool((v.iloc[-11:-1] == 0).sum() >= 3),
    }


def _f(x):
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return None if x != x else x   # NaN -> None


_puste_z_rzedu = 0   # ile spółek pod rząd Yahoo zbyło pustą odpowiedzią (limit zapytań)


def _info(symbol, spij=time.sleep):
    """Dane spółki z Yahoo. Przy limicie zapytań Yahoo oddaje prawie pusty słownik - wtedy powtarzamy.

    Zwraca (obiekt Ticker, słownik); słownik pusty = nie udało się.
    """
    global _puste_z_rzedu
    import yfinance as yf
    przerwy = (3, 8) if _puste_z_rzedu < 2 else ()   # gdy Yahoo blokuje wszystko, nie tracimy czasu na powtórki
    tk = None
    for proba in range(len(przerwy) + 1):
        tk = yf.Ticker(symbol)   # nowy obiekt przy każdej próbie: yfinance zapamiętuje pustą odpowiedź
        try:
            info = tk.info or {}
        except Exception as e:
            log.info("Yahoo: brak danych o spółce %s (%s)", symbol, e)
            info = {}
        if info.get("longName") or info.get("shortName") or info.get("marketCap"):
            _puste_z_rzedu = 0
            return tk, info
        if proba < len(przerwy):
            spij(przerwy[proba])
    _puste_z_rzedu += 1
    log.info("Yahoo: pusta odpowiedź o spółce %s (limit zapytań?)", symbol)
    return tk, {}


def _nazwa_z_wyszukiwarki(symbol):
    """Zapasowe źródło nazwy i sektora (gdy główne zapytanie Yahoo jest zablokowane limitem)."""
    try:
        d = pobierz("https://query2.finance.yahoo.com/v1/finance/search",
                    params={"q": symbol, "quotesCount": 3, "newsCount": 0}, proby=2)
        for q in d.get("quotes", []):
            if (q.get("symbol") or "").upper() == symbol.upper():
                return {"nazwa": q.get("longname") or q.get("shortname"), "sektor": q.get("sector"),
                        "branza": q.get("industry")}
    except (BladSieci, AttributeError, TypeError) as e:
        log.info("Yahoo: wyszukiwarka nie zadziałała dla %s (%s)", symbol, e)
    return {}


def szczegoly(symbol, dzis=None):
    """Dane o spółce z Yahoo. Braki danych = brak klucza / None, nigdy wyjątek."""
    dzis = dzis or datetime.now().date()
    w = {"symbol": symbol}
    tk, info = _info(symbol)
    if not info:
        w.update({k: v for k, v in _nazwa_z_wyszukiwarki(symbol).items() if v})
        return w
    w.update({
        "nazwa": info.get("longName") or info.get("shortName") or symbol,
        "sektor": info.get("sector"), "branza": info.get("industry"),
        "kapitalizacja": _f(info.get("marketCap")),
        "waluta": info.get("currency"),
        "przychody_rr": _f(info.get("revenueGrowth")),
        "zysk_rr": _f(info.get("earningsGrowth")) if info.get("earningsGrowth") is not None else _f(info.get("earningsQuarterlyGrowth")),
        "marza": _f(info.get("profitMargins")),
        "cz": _f(info.get("trailingPE")),
        "cel_analitykow": _f(info.get("targetMeanPrice")),
        "n_analitykow": int(_f(info.get("numberOfAnalystOpinions")) or 0),
    })
    # ostatnie (minione) wyniki
    ts = _f(info.get("earningsTimestamp"))
    if ts:
        d = datetime.fromtimestamp(ts, timezone.utc).date()
        if d <= dzis:
            w["dni_od_wynikow"] = (dzis - d).days
        else:
            w["dni_do_wynikow"] = (d - dzis).days
            w["data_wynikow"] = d
    # najbliższe wyniki
    try:
        kal = tk.calendar or {}
        daty = kal.get("Earnings Date") or []
        if not isinstance(daty, (list, tuple)):
            daty = [daty]
        przyszle = sorted(d for d in daty if hasattr(d, "year") and d >= dzis)
        if przyszle:
            w["data_wynikow"] = przyszle[0]
            w["dni_do_wynikow"] = (przyszle[0] - dzis).days
    except Exception as e:
        log.info("Yahoo: brak kalendarza %s (%s)", symbol, e)
    return w


def link_yahoo(symbol):
    return f"https://finance.yahoo.com/quote/{symbol}"


def link_stooq(symbol):
    return f"https://stooq.pl/q/?s={symbol.split('.')[0].lower()}"
