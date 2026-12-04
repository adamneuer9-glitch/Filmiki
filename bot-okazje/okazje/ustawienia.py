"""Wczytywanie pliku ustawienia.ini."""
import configparser
import os
from dataclasses import dataclass

RYNKI = ("USA", "PL", "KRYPTO")


@dataclass
class Ustawienia:
    webhook: str = ""
    kwota: float = 300.0          # zł na jedną pozycję
    max_lacznie: float = 3000.0   # zł łącznie
    koszt_proc: float = 1.0       # założony koszt kupna+sprzedaży w % (prowizje, przewalutowanie)
    ile_max: int = 5
    max_krypto: int = 2
    papier_dni: int = 30
    nie_powtarzaj_dni: int = 14
    rynki: tuple = RYNKI
    krypto_top: int = 30
    krypto_pomijaj: tuple = ()


class BladUstawien(Exception):
    pass


def _liczba(cp, sekcja, klucz, domyslna, typ=float):
    surowe = cp.get(sekcja, klucz, fallback="").strip().replace(",", ".").replace(" ", "")
    if not surowe:
        return domyslna
    try:
        w = typ(float(surowe))
    except ValueError:
        raise BladUstawien(f"W ustawienia.ini, [{sekcja}] {klucz}: '{surowe}' to nie liczba.")
    if w < 0:
        raise BladUstawien(f"W ustawienia.ini, [{sekcja}] {klucz}: liczba nie może być ujemna.")
    return w


def wczytaj(sciezka):
    u = Ustawienia()
    if not os.path.exists(sciezka):
        return u
    cp = configparser.ConfigParser(inline_comment_prefixes=(";",), interpolation=None)
    try:
        # utf-8-sig: stary Notatnik w Windows dopisuje niewidoczny znak na początku pliku
        with open(sciezka, encoding="utf-8-sig") as f:
            cp.read_file(f)
    except (configparser.Error, UnicodeDecodeError) as e:
        raise BladUstawien(f"Nie umiem przeczytać ustawienia.ini: {e}")

    u.webhook = cp.get("discord", "webhook", fallback="").strip().strip('"')
    u.kwota = _liczba(cp, "pieniadze", "kwota_na_pozycje_zl", u.kwota)
    u.max_lacznie = _liczba(cp, "pieniadze", "max_lacznie_zl", u.max_lacznie)
    u.koszt_proc = _liczba(cp, "pieniadze", "koszt_transakcji_proc", u.koszt_proc)
    u.ile_max = max(1, min(5, _liczba(cp, "bot", "ile_pomyslow_max", u.ile_max, int)))
    u.max_krypto = _liczba(cp, "bot", "max_krypto", u.max_krypto, int)
    u.papier_dni = _liczba(cp, "bot", "tryb_papierowy_dni", u.papier_dni, int)
    u.nie_powtarzaj_dni = _liczba(cp, "bot", "nie_powtarzaj_przez_dni", u.nie_powtarzaj_dni, int)
    rynki = cp.get("bot", "rynki", fallback="").upper().replace(";", ",").split(",")
    rynki = tuple(r.strip() for r in rynki if r.strip())
    if rynki:
        zle = [r for r in rynki if r not in RYNKI]
        if zle:
            raise BladUstawien(f"W ustawienia.ini, [bot] rynki: nie znam '{zle[0]}'. Dozwolone: USA, PL, KRYPTO.")
        u.rynki = rynki
    u.krypto_top = max(5, min(100, _liczba(cp, "krypto", "ile_najwiekszych", u.krypto_top, int)))
    pom = cp.get("krypto", "pomijaj", fallback="").lower().replace(";", ",").split(",")
    u.krypto_pomijaj = tuple(p.strip() for p in pom if p.strip())
    if u.kwota <= 0:
        raise BladUstawien("W ustawienia.ini kwota_na_pozycje_zl musi być większa od zera.")
    return u


def webhook_ok(url):
    return url.startswith(("https://discord.com/api/webhooks/", "https://discordapp.com/api/webhooks/",
                           "https://ptb.discord.com/api/webhooks/", "https://canary.discord.com/api/webhooks/"))
