"""Reguły: co bot uznaje za sygnał, co odrzuca i jak ocenia ryzyko.

Same proste progi liczbowe - żadnej "sztucznej inteligencji". Wszystkie progi są tutaj,
w jednym miejscu. Teksty "dlaczego"/"co_zle" to PRZYPUSZCZENIA bota, nie fakty.
"""
import re
from dataclasses import dataclass

from .fmt import liczba, proc

# --- progi (ułamki: 0.08 = 8%) ---------------------------------------------
MIN_CENA = {"USA": 5.0, "PL": 2.0}              # poniżej: akcje groszowe -> odrzucamy
MIN_OBROT_DZIENNY = {"USA": 20e6, "PL": 1e6}    # średnia wartość obrotu z 20 sesji (USD / zł)
MIN_SESJI = 60                                  # za krótka historia -> odrzucamy

SPADEK_5D_VS_INDEKS = -0.08    # spółka spadła o 8 pkt proc. mocniej niż indeks w 5 sesji
SPADEK_1D = -0.05              # albo -5% w jeden dzień...
SPADEK_1D_SIGMA = 2.5          # ...i to co najmniej 2,5x jej typowego dziennego ruchu
OBROT_X = 2.5                  # obrót 2,5x średniej z 20 sesji
OBROT_MIN_RUCH = 0.02          # i ruch ceny co najmniej 2%
WYBICIE_OD_SZCZYTU = -0.02     # najwyżej 2% poniżej rocznego szczytu
WYBICIE_OBROT_X = 1.5
WYBICIE_MIESIAC = 0.05
GLEBOKI_SPADEK_OD_SZCZYTU = -0.50   # kurs stracił ponad połowę od rocznego szczytu: to trend, nie "okazja"
MIN_NAGLOWKOW_DO_OCENY = 3     # mniej nagłówków = za mało, żeby mówić "brak złych wiadomości"
POMPKA_1D = 0.20               # +20% w dzień lub +30% w 5 sesji -> NIE podsuwamy, ostrzegamy
POMPKA_5D = 0.30

KRYPTO_SPADEK_7D = -0.15
KRYPTO_SPADEK_24H = -0.08
KRYPTO_WZROST_7D = 0.10
KRYPTO_WZROST_30D = 0.15
KRYPTO_POMPKA_24H = 0.30
KRYPTO_POMPKA_7D = 0.60
KRYPTO_MIN_OBROT_24H_ZL = 100e6   # mniej niż 100 mln zł obrotu na dobę -> odrzucamy
KRYPTO_OBROT_X = 2.5
KRYPTO_MIN_DNI_HISTORII = 7       # tyle dni własnych zapisów trzeba, żeby oceniać "nietypowy obrót"

MIN_PUNKTY_KANDYDAT = 3   # żeby w ogóle sprawdzać dalej
MIN_PUNKTY_POMYSL = 4     # żeby trafić do wiadomości


@dataclass
class Sygnal:
    kod: str
    nazwa: str
    punkty: int
    fakt: str = ""       # liczba, która uruchomiła sygnał (FAKT)
    dlaczego: str = ""   # PRZYPUSZCZENIE: czemu może urosnąć
    co_zle: str = ""     # PRZYPUSZCZENIE: co może pójść źle


# --- akcje ------------------------------------------------------------------

def odrzuc_akcje(m):
    """Zwraca (powod, czy_ostrzec) albo None, gdy spółka przechodzi dalej."""
    rynek = m["rynek"]
    if m["n_sesji"] < MIN_SESJI:
        return ("za krótka historia notowań", False)
    if m.get("podejrzane_dane"):
        return ("podejrzane dane", False)
    if m["cena"] < MIN_CENA[rynek]:
        return ("akcja groszowa", False)
    if m["wartosc_obrotu"] < MIN_OBROT_DZIENNY[rynek]:
        return ("za mały obrót", False)
    if m["zm_1d"] >= POMPKA_1D or m["zm_5d"] >= POMPKA_5D:
        return (f"{proc(m['zm_1d'])} w 1 dzień, {proc(m['zm_5d'])} w 5 sesji", True)
    return None


def sygnaly_akcji(m, indeks_5d=0.0):
    """m - metryki z akcje.metryki(). Zwraca listę Sygnal (etap 1: sama cena i obrót)."""
    s = []
    wzgl_5d = m["zm_5d"] - (indeks_5d or 0.0)
    duzy_1d = m["zm_1d"] <= SPADEK_1D and m["sigma"] > 0 and m["zm_1d"] <= -SPADEK_1D_SIGMA * m["sigma"]
    if wzgl_5d <= SPADEK_5D_VS_INDEKS or duzy_1d:
        pkt = 3 + (1 if m.get("nad_sr200") else 0)
        fakt = f"Spadek: {proc(m['zm_1d'])} w 1 dzień, {proc(m['zm_5d'])} w 5 sesji (indeks w 5 sesji: {proc(indeks_5d)})."
        if m.get("nad_sr200"):
            fakt += " Kurs nadal powyżej średniej z 200 sesji."
        s.append(Sygnal(
            "SPADEK", "duży spadek", pkt, fakt,
            "Kurs spadł dużo mocniej niż rynek. Jeśli powód jest przejściowy, część spadku bywa odrabiana.",
            "Spadek często ma powód, którego w nagłówkach jeszcze nie widać. Może spadać dalej (\"łapanie spadającego noża\").",
        ))
        if m["od_szczytu"] <= GLEBOKI_SPADEK_OD_SZCZYTU:
            s.append(Sygnal(
                "TREND_SPADKOWY", "kurs stracił ponad połowę od szczytu", -2,
                f"Kurs {proc(m['od_szczytu'])} od rocznego szczytu.",
                "", "Kurs stracił ponad połowę w rok - rynek widzi w spółce poważny problem. To nie jest zwykła przecena.",
            ))
    if m["obrot_x"] >= OBROT_X and abs(m["zm_1d"]) >= OBROT_MIN_RUCH:
        w_gore = m["zm_1d"] > 0
        s.append(Sygnal(
            "OBROT", "nietypowo duży obrót", 3 if w_gore else 2,
            f"Obrót {liczba(m['obrot_x'], 1)}× większy niż średnia z 20 sesji, kurs {proc(m['zm_1d'])} w 1 dzień.",
            ("Duży obrót przy wzroście: ktoś dużo kupuje. Bywa początkiem dłuższego ruchu."
             if w_gore else "Duży obrót przy spadku bywa końcem wyprzedaży."),
            ("Jednorazowy skok obrotu często gaśnie po kilku dniach - możesz kupić na górce."
             if w_gore else "Równie dobrze to może być początek wyprzedaży, nie koniec."),
        ))
    if (m["od_szczytu"] >= WYBICIE_OD_SZCZYTU and m["obrot_x"] >= WYBICIE_OBROT_X
            and m["zm_21d"] >= WYBICIE_MIESIAC):
        s.append(Sygnal(
            "WYBICIE", "roczny szczyt przy większym obrocie", 3,
            f"Kurs {proc(m['od_szczytu'])} od najwyższego zamknięcia z roku, {proc(m['zm_21d'])} w miesiąc, obrót {liczba(m['obrot_x'], 1)}× średniej.",
            "Kurs przy rocznym szczycie rośnie przy większym obrocie - trend bywa kontynuowany.",
            "Kupujesz drogo. Fałszywe wybicia są częste: kurs dotyka szczytu i szybko wraca.",
        ))
    return s


def dodatki_akcji(m, szczeg, zle_naglowki, dni_do_wynikow, dni_od_wynikow, ile_naglowkow=0):
    """Etap 2: dane o spółce i wiadomości. Zwraca dodatkowe Sygnal (punkty mogą być ujemne)."""
    s = []
    kody_ceny = m.get("_kody", ())
    prz, zysk, marza = szczeg.get("przychody_rr"), szczeg.get("zysk_rr"), szczeg.get("marza")
    if prz is not None and zysk is not None and marza is not None and prz >= 0.10 and zysk > 0 and marza >= 0.05:
        s.append(Sygnal(
            "FUNDAMENTY", "mocne wyniki finansowe", 2,
            f"Przychody {proc(prz)} r/r, zysk {proc(zysk)} r/r, marża netto {proc(marza, znak=False)}.",
            "Przychody i zyski rosną - firma realnie się rozwija.",
            "Dobre wyniki mogą być już wliczone w cenę.",
        ))
    elif marza is not None and marza < 0:
        s.append(Sygnal(
            "STRATY", "spółka ma straty", -1,
            f"Marża netto {proc(marza, znak=False)} (spółka traci pieniądze).",
            "", "Firma, która nie zarabia, mocniej spada przy złych nastrojach.",
        ))
    cel, n_an = szczeg.get("cel_analitykow"), szczeg.get("n_analitykow") or 0
    if cel and n_an >= 5 and m["cena"] > 0 and cel / m["cena"] - 1 >= 0.15:
        s.append(Sygnal(
            "ANALITYCY", "analitycy wyceniają wyżej", 1,
            f"Średnia cena docelowa {n_an} analityków jest {proc(cel / m['cena'] - 1)} od kursu (to ich opinia, nie fakt o przyszłości).",
            "Analitycy średnio wyceniają spółkę wyraźnie wyżej niż rynek.",
            "Analitycy często się mylą i obniżają wyceny dopiero po spadkach.",
        ))
    if dni_do_wynikow is not None and 0 <= dni_do_wynikow <= 7:
        s.append(Sygnal(
            "WYNIKI", "wyniki w ciągu tygodnia", 1,
            f"Publikacja wyników za {dni_do_wynikow} dni." if dni_do_wynikow else "Publikacja wyników dzisiaj.",
            "Zbliża się publikacja wyników - to wydarzenie, które potrafi mocno ruszyć kursem.",
            "Po wynikach kurs potrafi skoczyć ±10% w jedną noc - w dowolną stronę.",
        ))
    if dni_od_wynikow is not None and 0 <= dni_od_wynikow <= 4:
        s.append(Sygnal(
            "PO_WYNIKACH", "ruch tuż po wynikach", 0,
            f"Spółka podała wyniki {dni_od_wynikow} dni temu - ruch kursu to prawdopodobnie reakcja na nie.",
            "", "Reakcja na wyniki bywa uzasadniona: sprawdź, co spółka pokazała.",
        ))
    if "SPADEK" in kody_ceny:
        if zle_naglowki:
            s.append(Sygnal(
                "ZLE_WIESCI", "możliwe złe wiadomości", -3,
                f"W nagłówkach są możliwe złe wiadomości ({len(zle_naglowki)}).",
                "", "Spadek ma prawdopodobnie konkretny powód - przeczytaj nagłówki przed jakąkolwiek decyzją.",
            ))
        elif ile_naglowkow >= MIN_NAGLOWKOW_DO_OCENY:
            s.append(Sygnal(
                "BEZ_ZLYCH", "brak oczywistych złych wiadomości", 1,
                "W nagłówkach z 5 dni bot nie znalazł oczywistych złych wiadomości (szuka tylko słów-kluczy - to nie dowód, że ich nie ma).",
                "", "",
            ))
    return s


def ryzyko_akcji(m, szczeg, kody, dni_do_wynikow):
    """Zwraca (poziom, [powody]). 'niskie' = niskie jak na pojedynczą akcję, nie 'bezpieczne'."""
    pkt, powody = 0, []
    sigma = m["sigma"]
    if sigma > 0.025:
        pkt += 2
        powody.append(f"bardzo zmienny kurs (typowo ±{proc(sigma, znak=False)} dziennie)")
    elif sigma > 0.015:
        pkt += 1
        powody.append(f"zmienny kurs (typowo ±{proc(sigma, znak=False)} dziennie)")
    kap = szczeg.get("kapitalizacja")
    duza, srednia = (10e9, 2e9)
    if kap is None:
        pkt += 2
        powody.append("brak danych o wielkości spółki (zakładam, że mała)")
    elif kap < srednia:
        pkt += 2
        powody.append("mała spółka")
    elif kap < duza:
        pkt += 1
        powody.append("średnia spółka")
    if dni_do_wynikow is not None and 0 <= dni_do_wynikow <= 7:
        pkt += 1
        powody.append("wyniki w ciągu tygodnia")
    if "ZLE_WIESCI" in kody:
        pkt += 1
        powody.append("możliwe złe wiadomości")
    if "STRATY" in kody:
        pkt += 1
        powody.append("spółka ma straty")
    if m["od_szczytu"] <= GLEBOKI_SPADEK_OD_SZCZYTU:
        pkt += 1
        powody.append("kurs stracił ponad połowę od szczytu")
    poziom = "niskie" if pkt <= 1 else ("średnie" if pkt <= 3 else "wysokie")
    if not powody:
        powody.append("duża spółka, spokojny kurs")
    return poziom, powody


# --- krypto -----------------------------------------------------------------

SLOWA_NIE_KRYPTO = ("wrapped", "staked", "bridged", "restaked", "tether", "gold", "heloc", "treasury",
                    "t-bill", "liquid staking", "dollar", "euro")
_WALUTA_W_NAZWIE = re.compile(r"\b(usd|eur)|(usd|eur)\b", re.IGNORECASE)


def odrzuc_krypto(c, pomijaj=()):
    """c - metryki monety. Zwraca (powod, czy_ostrzec) albo None."""
    nazwa = (c.get("nazwa") or "").lower()
    symbol = (c.get("symbol") or "").lower()
    if c["id"] in pomijaj or symbol in pomijaj:
        return ("na Twojej liście pomijanych", False)
    if (any(sl in nazwa for sl in SLOWA_NIE_KRYPTO) or _WALUTA_W_NAZWIE.search(nazwa)
            or _WALUTA_W_NAZWIE.search(symbol)):
        return ("stablecoin / token opakowany", False)
    zakres = c.get("zakres_7d")
    if zakres is not None and zakres < 0.02 and abs(c.get("zm_30d") or 0) < 0.03:
        return ("cena stoi w miejscu (stablecoin lub token powiązany z walutą)", False)
    if (c.get("wolumen") or 0) < KRYPTO_MIN_OBROT_24H_ZL:
        return ("za mały obrót", False)
    if (c.get("zm_24h") or 0) >= KRYPTO_POMPKA_24H or (c.get("zm_7d") or 0) >= KRYPTO_POMPKA_7D:
        return (f"{proc(c.get('zm_24h'))} w 24 h, {proc(c.get('zm_7d'))} w 7 dni", True)
    return None


def sygnaly_krypto(c):
    s = []
    zm24, zm7, zm30 = c.get("zm_24h") or 0, c.get("zm_7d") or 0, c.get("zm_30d") or 0
    if zm7 <= KRYPTO_SPADEK_7D or zm24 <= KRYPTO_SPADEK_24H:
        pkt = 3 + (1 if (c.get("zm_1r") or 0) > 0 else 0)
        s.append(Sygnal(
            "SPADEK", "duży spadek", pkt,
            f"Spadek: {proc(zm24)} w 24 h, {proc(zm7)} w 7 dni, {proc(zm30)} w 30 dni.",
            "Po gwałtownych spadkach duże kryptowaluty często częściowo odbijają.",
            "W krypto spadki potrafią trwać miesiącami. −50% od tego miejsca jest możliwe.",
        ))
    elif zm7 >= KRYPTO_WZROST_7D and zm30 >= KRYPTO_WZROST_30D:
        s.append(Sygnal(
            "WYBICIE", "mocny wzrost", 3,
            f"Wzrost: {proc(zm7)} w 7 dni, {proc(zm30)} w 30 dni.",
            "Cena rośnie od kilku tygodni - w krypto trendy potrafią trwać.",
            "Kupujesz po wzroście. Odwrócenie w krypto bywa gwałtowne.",
        ))
    wx = c.get("wolumen_x")
    if wx is not None and wx >= KRYPTO_OBROT_X:
        s.append(Sygnal(
            "OBROT", "nietypowo duży obrót", 2,
            f"Obrót z 24 h jest {liczba(wx, 1)}× większy niż średnia z ostatnich dni (własne zapisy bota).",
            "Dużo większy obrót niż zwykle: rośnie zainteresowanie.",
            "Duży obrót towarzyszy też panice i wyprzedaży.",
        ))
    if c.get("trending") and s:
        s.append(Sygnal(
            "ZAINTERESOWANIE", "rosnące zainteresowanie", 1,
            "Moneta jest dziś na liście najczęściej wyszukiwanych w CoinGecko.",
            "Dużo ludzi jej teraz szuka.",
            "Moda z internetu to częsty początek pompowania ceny - tłum zwykle kupuje za późno.",
        ))
    return s


def ryzyko_krypto(c):
    powody = ["kryptowaluta: brak zysków i majątku, cena zależy głównie od nastrojów"]
    if c.get("sigma_dz"):
        powody.append(f"typowy ruch ±{proc(c['sigma_dz'], znak=False)} dziennie")
    return "wysokie", powody


def suma_punktow(sygnaly):
    return sum(s.punkty for s in sygnaly)
