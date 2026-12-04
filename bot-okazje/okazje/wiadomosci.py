"""Nagłówki wiadomości z Google News (RSS) + proste szukanie słów-kluczy złych wiadomości.

Bot NIE rozumie treści wiadomości. Sprawdza tylko, czy w nagłówku pada słowo z listy.
"""
import logging
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

from .siec import BladSieci, pobierz

log = logging.getLogger("okazje")
RSS = "https://news.google.com/rss/search"

ZLE_SLOWA = [
    # angielskie
    r"lawsuit", r"sued\b", r"sues\b", r"probe\b", r"investigat", r"fraud", r"downgrad", r"cuts? (its )?(guidance|forecast|outlook)",
    r"lowers? (its )?(guidance|forecast|outlook)", r"slashes", r"miss(es|ed)? ", r"recall", r"bankrupt", r"layoffs?",
    r"profit warning", r"weak (outlook|guidance|forecast)", r"disappoint", r"antitrust", r"scandal", r"resigns?\b",
    r"data breach", r"hack(ed|ers?)?\b", r"delist", r"short[- ]seller", r"subpoena", r"\bfine[sd]?\b", r"exploit",
    r"sell rating", r"underperform", r"target cut", r"cuts? (price )?target", r"cautious", r"\bwarns?\b", r"warning",
    r"\bweak", r"concerns?\b", r"\bcuts?\b", r"\brisks?\b", r"\bloss(es)?\b", r"shortfall", r"halts?\b", r"fails?\b",
    # polskie
    r"pozew", r"pozw", r"śledztw", r"prokuratur", r"oszust", r"obniż\w+ (prognoz|rekomendacj|wycen)", r"rekomendacj\w+ .?sprzedaj",
    r"\bstrat[ayę]\b", r"upadłoś", r"\bkar[aęy]\b", r"uokik", r"zwolnie", r"ostrzeżeni", r"rozczarow", r"poniżej oczekiwań",
    r"afer[aąy]", r"rezygnacj", r"odwołan\w+ prezes", r"włamani", r"wyciek", r"zarzut", r"słabsz", r"ryzyk", r"tnie\b",
    r"obaw", r"spadek zysk", r"niższ\w+ (zysk|przychod|prognoz)",
]
# strony z samym kursem udające wiadomości
_SMIECI = re.compile(r"stock price|quotes? (&|and) news|news, quote|price today|kurs akcji|notowania", re.IGNORECASE)
_ZLE = re.compile("|".join(ZLE_SLOWA), re.IGNORECASE)
_KONCOWKI = re.compile(
    r"[,.]?\s+(s\.?a\.?|inc\.?|incorporated|corp\.?|corporation|plc|ltd\.?|limited|n\.?v\.?|co\.?|company|holdings?|group|"
    r"se|ag|class [abc]|\(the\)|& co\.?)$", re.IGNORECASE)


def nazwa_do_szukania(nazwa):
    """'Orlen S.A.' -> 'Orlen', 'Apple Inc.' -> 'Apple'."""
    n = (nazwa or "").strip()
    for _ in range(3):
        n2 = _KONCOWKI.sub("", n).strip(" ,.")
        if n2 == n or not n2:
            break
        n = n2
    return n


def rozbierz_rss(xml_tekst, slowo=None, dni=5, teraz=None):
    """Z tekstu RSS robi listę {tytul, zrodlo, link, data}. slowo - musi wystąpić w tytule."""
    teraz = teraz or datetime.now(timezone.utc)
    wynik = []
    try:
        korzen = ET.fromstring(xml_tekst)
    except ET.ParseError:
        return wynik
    for it in korzen.iter("item"):
        tytul = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        zrodlo = (it.findtext("source") or "").strip()
        if not tytul or not link:
            continue
        try:
            data = parsedate_to_datetime(it.findtext("pubDate") or "")
            if data.tzinfo is None:
                data = data.replace(tzinfo=timezone.utc)
        except (TypeError, ValueError):
            continue
        if teraz - data > timedelta(days=dni):
            continue
        if zrodlo and tytul.endswith(" - " + zrodlo):
            tytul = tytul[: -len(zrodlo) - 3]
        if slowo and slowo.lower() not in tytul.lower():
            continue
        if _SMIECI.search(tytul):
            continue
        wynik.append({"tytul": tytul, "zrodlo": zrodlo, "link": link, "data": data})
    wynik.sort(key=lambda x: x["data"], reverse=True)
    bez_powtorek, widziane = [], set()
    for n in wynik:   # ten sam tekst przedrukowany w kilku serwisach liczymy raz
        klucz = n["tytul"].lower()
        if klucz not in widziane:
            widziane.add(klucz)
            bez_powtorek.append(n)
    return bez_powtorek


def naglowki(nazwa, rynek, dni=5):
    """Zwraca listę nagłówków albo None, gdy nie udało się pobrać (to co innego niż 'brak wiadomości')."""
    szukaj = nazwa_do_szukania(nazwa)
    if not szukaj:
        return None
    if rynek == "PL":
        q, jez = f'"{szukaj}" when:{dni}d', {"hl": "pl", "gl": "PL", "ceid": "PL:pl"}
    elif rynek == "KRYPTO":
        q, jez = f'"{szukaj}" crypto when:{dni}d', {"hl": "en-US", "gl": "US", "ceid": "US:en"}
    else:
        q, jez = f'"{szukaj}" stock when:{dni}d', {"hl": "en-US", "gl": "US", "ceid": "US:en"}
    try:
        xml_tekst = pobierz(RSS, params={"q": q, **jez}, jako="tekst", proby=2)
    except BladSieci as e:
        log.info("Google News niedostępne dla %s (%s)", szukaj, e)
        return None
    slowo = szukaj.split()[0] if len(szukaj.split()[0]) >= 3 else szukaj
    return rozbierz_rss(xml_tekst, slowo=slowo, dni=dni)


def zle_wiesci(lista):
    """Nagłówki, w których pada słowo z listy złych wiadomości."""
    return [n for n in (lista or []) if _ZLE.search(n["tytul"])]
