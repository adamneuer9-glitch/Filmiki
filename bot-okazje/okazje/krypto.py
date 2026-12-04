"""Kryptowaluty: dane z CoinGecko (darmowe API bez klucza, ostry limit zapytań)."""
import logging
import statistics

from .siec import BladSieci, pobierz

log = logging.getLogger("okazje")
API = "https://api.coingecko.com/api/v3"
INDEKS_ID = "bitcoin"


def pobierz_rynek(ile=30):
    """Jedno zapytanie: największe monety wg kapitalizacji, ceny w zł."""
    return pobierz(f"{API}/coins/markets", params={
        "vs_currency": "pln", "order": "market_cap_desc", "per_page": max(ile, 10), "page": 1,
        "sparkline": "true", "price_change_percentage": "24h,7d,30d,1y",
    })


def popularne():
    """Lista 'trending' z CoinGecko. Dodatek - jak się nie uda, bot działa dalej."""
    try:
        d = pobierz(f"{API}/search/trending", proby=2)
        return {x["item"]["id"] for x in d.get("coins", [])}
    except (BladSieci, KeyError, TypeError) as e:
        log.info("CoinGecko trending niedostępne (%s)", e)
        return set()


def _ulamek(x):
    return None if x is None else x / 100.0


def metryki(c, sredni_wolumen=None, trending=()):
    """c - jeden wpis z pobierz_rynek(). sredni_wolumen - z własnych zapisów bota (albo None)."""
    ceny = [p for p in ((c.get("sparkline_in_7d") or {}).get("price") or []) if p]
    zakres = sigma_dz = None
    if len(ceny) >= 24:
        zakres = max(ceny) / min(ceny) - 1
        zwroty = [ceny[i] / ceny[i - 1] - 1 for i in range(1, len(ceny))]
        sigma_dz = statistics.pstdev(zwroty) * (24 ** 0.5)   # dane godzinowe -> zmienność dzienna
    wol = c.get("total_volume")
    return {
        "id": c["id"], "symbol": (c.get("symbol") or "").upper(), "nazwa": c.get("name") or c["id"],
        "ranking": c.get("market_cap_rank"),
        "cena": c.get("current_price"),
        "kapitalizacja": c.get("market_cap"),
        "wolumen": wol,
        "zm_24h": _ulamek(c.get("price_change_percentage_24h_in_currency", c.get("price_change_percentage_24h"))),
        "zm_7d": _ulamek(c.get("price_change_percentage_7d_in_currency")),
        "zm_30d": _ulamek(c.get("price_change_percentage_30d_in_currency")),
        "zm_1r": _ulamek(c.get("price_change_percentage_1y_in_currency")),
        "od_szczytu": _ulamek(c.get("ath_change_percentage")),
        "zakres_7d": zakres,
        "sigma_dz": sigma_dz,
        "wolumen_x": (wol / sredni_wolumen) if (wol and sredni_wolumen) else None,
        "trending": c["id"] in trending,
    }


def historia_cen(coin_id, dni):
    """[(znacznik_czasu_s, cena_zl)] - do sprawdzania starych pomysłów."""
    d = pobierz(f"{API}/coins/{coin_id}/market_chart", params={"vs_currency": "pln", "days": max(2, min(int(dni), 365))})
    return [(p[0] / 1000.0, p[1]) for p in d.get("prices", []) if p and p[1]]


def link(coin_id):
    return f"https://www.coingecko.com/pl/waluty/{coin_id}"
