"""Sztuczne dane do testów (bez internetu)."""
import logging
import os
import sys
from datetime import date, timedelta

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
logging.getLogger("okazje").addHandler(logging.NullHandler())   # cisza w testach


def notowania(ceny, obroty=None, koniec=date(2026, 12, 3)):
    """DataFrame jak z Yahoo: indeks = dni robocze kończące się w dniu 'koniec'."""
    n = len(ceny)
    dni = pd.bdate_range(end=pd.Timestamp(koniec), periods=n)
    if obroty is None:
        obroty = [1_000_000] * n
    return pd.DataFrame({"Close": [float(c) for c in ceny], "Volume": [float(o) for o in obroty]}, index=dni)


def plaska(n=260, cena=100.0, szum=0.004):
    """Spokojny kurs: na zmianę lekko w górę i w dół."""
    return [cena * (1 + (szum if i % 2 else -szum)) for i in range(n)]


def moneta(id_="bitcoin", symbol="btc", nazwa="Bitcoin", cena=200000.0, zm24=0.0, zm7=0.0, zm30=0.0, zm1r=10.0,
           wolumen=5e9, ranking=1, falowanie=0.03):
    spark = [cena * (1 + (falowanie if i % 2 else -falowanie)) for i in range(168)]
    return {"id": id_, "symbol": symbol, "name": nazwa, "current_price": cena, "market_cap": cena * 1e6,
            "market_cap_rank": ranking, "total_volume": wolumen, "ath_change_percentage": -40.0,
            "price_change_percentage_24h_in_currency": zm24, "price_change_percentage_7d_in_currency": zm7,
            "price_change_percentage_30d_in_currency": zm30, "price_change_percentage_1y_in_currency": zm1r,
            "sparkline_in_7d": {"price": spark}}
