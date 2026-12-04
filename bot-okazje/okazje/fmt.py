"""Polskie formatowanie liczb i dat."""
from datetime import date, datetime


def liczba(x, miejsc=2):
    if x is None:
        return "brak"
    s = f"{x:,.{miejsc}f}"
    return s.replace(",", " ").replace(".", ",")


def proc(x, miejsc=1, znak=True):
    """0.031 -> '+3,1%'"""
    if x is None:
        return "brak"
    s = f"{x * 100:+.{miejsc}f}" if znak else f"{x * 100:.{miejsc}f}"
    return s.replace(".", ",").replace("-", "−") + "%"


def cena(x, waluta):
    if x is None:
        return "brak"
    if abs(x) >= 100:
        m = 2
    elif abs(x) >= 1:
        m = 2
    elif abs(x) >= 0.01:
        m = 4
    else:
        m = 8
    jedn = "zł" if waluta == "PLN" else waluta
    return f"{liczba(x, m)} {jedn}"


def zl(x, znak=False):
    if x is None:
        return "brak"
    s = f"{x:+,.0f}" if znak else f"{x:,.0f}"
    return s.replace(",", " ").replace("-", "−") + " zł"


def duza(x, waluta=""):
    """Kapitalizacja itp.: 1 234 000 000 -> '1,2 mld'"""
    if x is None:
        return "brak"
    jedn = (" zł" if waluta == "PLN" else f" {waluta}") if waluta else ""
    if abs(x) >= 1e12:
        return f"{liczba(x / 1e12, 2)} bln{jedn}"
    if abs(x) >= 1e9:
        return f"{liczba(x / 1e9, 1)} mld{jedn}"
    if abs(x) >= 1e6:
        return f"{liczba(x / 1e6, 1)} mln{jedn}"
    return f"{liczba(x, 0)}{jedn}"


def dzien(d):
    if isinstance(d, str):
        d = date.fromisoformat(d[:10])
    if isinstance(d, datetime):
        d = d.date()
    return f"{d.day}.{d.month:02d}.{d.year}"


def dzien_krotko(d):
    if isinstance(d, str):
        d = date.fromisoformat(d[:10])
    return f"{d.day}.{d.month:02d}"


def odmiana(n, jeden, kilka, wiele):
    """1 pomysł, 2 pomysły, 5 pomysłów."""
    n = abs(int(n))
    if n == 1:
        return f"{n} {jeden}"
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return f"{n} {kilka}"
    return f"{n} {wiele}"


def dni(n):
    return odmiana(n, "dzień", "dni", "dni")
