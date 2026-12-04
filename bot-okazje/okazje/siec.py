"""Pobieranie z internetu z ponawianiem (limity zapytań, chwilowe błędy)."""
import logging
import time

import requests

log = logging.getLogger("okazje")
_sesja = requests.Session()
_sesja.headers["User-Agent"] = "Mozilla/5.0 (bot-okazje; uzytek prywatny)"


class BladSieci(Exception):
    pass


def pobierz(url, params=None, jako="json", proby=4, timeout=30, max_czekania=65, spij=time.sleep):
    """GET z ponawianiem przy 429 / 5xx / zerwanym połączeniu."""
    ostatni = "?"
    for nr in range(1, proby + 1):
        try:
            r = _sesja.get(url, params=params, timeout=timeout)
        except requests.RequestException as e:
            ostatni = f"brak połączenia ({type(e).__name__})"
            czekaj = 3 * nr
        else:
            if r.status_code == 200:
                try:
                    return r.json() if jako == "json" else r.text
                except ValueError:
                    ostatni = "odpowiedź nie jest poprawnym JSON-em"
                    czekaj = 3 * nr
            elif r.status_code == 429 or r.status_code >= 500:
                ostatni = f"HTTP {r.status_code}"
                try:
                    czekaj = float(r.headers.get("Retry-After", 5 * nr))
                except ValueError:
                    czekaj = 5 * nr
                czekaj += 1
            else:
                raise BladSieci(f"HTTP {r.status_code} z {url.split('?')[0]}")
        if nr < proby:
            log.info("Ponawiam %s za %.0f s (%s)", url.split("?")[0], czekaj, ostatni)
            spij(min(czekaj, max_czekania))
    raise BladSieci(f"{ostatni} z {url.split('?')[0]} (po {proby} próbach)")
