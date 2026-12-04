"""Wysyłka na Discorda przez webhook (bez tokenu bota)."""
import logging
import time

import requests

log = logging.getLogger("okazje")
LIMIT_TRESCI = 2000
LIMIT_OPISU = 4096


class BladDiscorda(Exception):
    pass


def wyslij(webhook, tresc=None, embed=None, proby=4, spij=time.sleep):
    dane = {"username": "Bot Okazje", "allowed_mentions": {"parse": []}}
    if tresc:
        dane["content"] = tresc[:LIMIT_TRESCI]
    if embed:
        dane["embeds"] = [embed]
    for nr in range(1, proby + 1):
        try:
            r = requests.post(webhook, json=dane, timeout=20)
        except requests.RequestException as e:
            if nr == proby:
                raise BladDiscorda(f"brak połączenia z Discordem ({type(e).__name__})")
            spij(3 * nr)
            continue
        if r.status_code in (200, 204):
            return
        if r.status_code == 429 or r.status_code >= 500:
            try:
                czekaj = float(r.json().get("retry_after", 2))
            except (ValueError, AttributeError):
                czekaj = 2 * nr
            if nr == proby:
                raise BladDiscorda(f"Discord odpowiada HTTP {r.status_code}")
            spij(min(czekaj + 0.5, 30))
            continue
        if r.status_code in (401, 403, 404):
            raise BladDiscorda("adres webhooka jest nieprawidłowy albo webhook został usunięty (sprawdź ustawienia.ini)")
        raise BladDiscorda(f"Discord odrzucił wiadomość (HTTP {r.status_code}: {r.text[:200]})")


def wyslij_raport(webhook, raport, spij=time.sleep):
    """raport = {'naglowek': str, 'pomysly': [embed, ...], 'stopka': [str, ...]}"""
    wyslij(webhook, tresc=raport["naglowek"], spij=spij)
    for e in raport["pomysly"]:
        spij(0.7)
        wyslij(webhook, embed=e, spij=spij)
    for cz in raport["stopka"]:
        spij(0.7)
        wyslij(webhook, tresc=cz, spij=spij)
