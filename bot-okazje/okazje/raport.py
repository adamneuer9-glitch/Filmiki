"""Układanie wiadomości: nagłówek, pomysły (jako 'embed' Discorda), stopka."""
import re
from datetime import timedelta

from . import baza
from .discord import LIMIT_OPISU, LIMIT_TRESCI
from .fmt import cena, dzien, dzien_krotko, dni, odmiana, proc, zl

KOLOR = {"niskie": 0x2ECC71, "średnie": 0xF1C40F, "wysokie": 0xE74C3C}
NAZWA_RYNKU = {"USA": "akcje USA", "PL": "akcje PL", "KRYPTO": "kryptowaluty"}
ILU = {"USA": "akcji USA", "PL": "akcji PL", "KRYPTO": "kryptowalut"}
_LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")

PULAPKI = [
    "Mała, nieznana kryptowaluta. Tysiące z nich spadają do zera. Bot celowo patrzy tylko na największe.",
    "Akcje groszowe (po kilka groszy lub centów). Łatwo nimi manipulować, trudno je potem sprzedać. Bot je odrzuca.",
    "\"Pewniak\" z internetu, grupy na Telegramie czy od znajomego. Jeśli ktoś Cię namawia, zwykle sam chce sprzedać drożej.",
    "Pompowanie ceny: +30% w kilka dni bez wyraźnego powodu. Kto kupuje na końcu, zostaje ze stratą. Nie goń ceny.",
    "Pośpiech (\"okazja tylko dziś\"). Dobra spółka jutro też będzie dobra. Presja czasu to znak ostrzegawczy.",
    "Wszystko w jedno. Jedna pozycja nie powinna być większa niż kwota z ustawień - nawet gdy pomysł wygląda świetnie.",
    "Dokupowanie do straty, żeby \"obniżyć średnią\". Tak mała strata robi się duża.",
    "Dźwignia, kontrakty CFD, \"x10\". Tam można stracić więcej i szybciej niż na zwykłym zakupie akcji.",
    "Obietnica stałego zysku (\"2% dziennie\", \"gwarantowane\"). Tak wyglądają oszustwa, nie inwestycje.",
    "Prowizje przy małych kwotach. Przy 300 zł opłata 10 zł to 3,3% w jedną stronę - sprawdź cennik swojego brokera.",
]


def _punkty(linie):
    return "\n".join(f"• {l}" for l in linie)


def _tnij(tekst, limit):
    return tekst if len(tekst) <= limit else tekst[: limit - 1].rstrip() + "…"


def opis_pomyslu(p, stawka, daty_sprawdzen, z_naglowkami=True):
    cz = [f"**Co to jest:** {p['co_to']}",
          "**Sygnał:** " + " + ".join(s.nazwa for s in p["sygnaly"] if s.punkty > 0)]
    uwagi = [s.nazwa for s in p["sygnaly"] if s.punkty <= 0]
    if uwagi:
        cz.append("**Uwaga:** " + " · ".join(uwagi))
    cz += ["",
           "📊 **FAKTY (liczby ze źródeł)**",
           _punkty(p["fakty"]),
           "",
           "💭 **PRZYPUSZCZENIA BOTA (nie fakty)**"]
    if p["dlaczego"]:
        cz += ["Może urosnąć:", _punkty(p["dlaczego"])]
    cz += ["Może pójść źle:", _punkty(p["co_zle"]),
           "",
           f"⚠️ **Ryzyko {p['ryzyko'].upper()}**" + (" (jak na pojedynczą akcję - stracić nadal można)" if p["ryzyko"] == "niskie" else "")
           + ": " + "; ".join(p["ryzyko_powody"])]
    if z_naglowkami and p["naglowki"]:
        cz += ["📰 " + " · ".join(f"[{_tnij(n['tytul'], 80).replace('[', '(').replace(']', ')')}]({n['link']})"
                                 for n in p["naglowki"])]
    cz += ["🔗 Źródła liczb: " + " · ".join(f"[{et}]({url})" for et, url in p["zrodla"]),
           f"🧾 Na papierze: {zl(stawka)} po {cena(p['cena'], p['waluta'])} → sprawdzę "
           + ", ".join(dzien_krotko(d) for d in daty_sprawdzen)]
    return "\n".join(cz)


def embed_pomyslu(nr, p, stawka):
    daty = [p["data_danych"] + timedelta(days=h) for h in baza.HORYZONTY]
    opis = opis_pomyslu(p, stawka, daty)
    if len(opis) > LIMIT_OPISU:   # nagłówki mają długie linki - w razie czego rezygnujemy z nich
        opis = opis_pomyslu(p, stawka, daty, z_naglowkami=False)
    etykieta = p["symbol"] if p["rynek"] != "KRYPTO" else "krypto"
    return {
        "title": _tnij(f"{nr}. {p['nazwa']} [{etykieta}] · ryzyko: {p['ryzyko'].upper()}", 250),
        "description": _tnij(opis, LIMIT_OPISU),
        "color": KOLOR.get(p["ryzyko"], 0x95A5A6),
    }


def naglowek(dzis, dzien_nr, cfg, przejrzane, ile):
    w = [f"📋 **Okazje do sprawdzenia · {dzien(dzis)}**"]
    if dzien_nr <= cfg.papier_dni:
        w.append(f"🧪 **TRYB PAPIEROWY: dzień {dzien_nr} z {cfg.papier_dni}.** Nie inwestuj jeszcze prawdziwych pieniędzy.")
    else:
        pozycji = int(cfg.max_lacznie // cfg.kwota) if cfg.kwota else 0
        w.append(f"✅ Miesiąc papierowy minął (dzień {dzien_nr}). Zanim użyjesz prawdziwych pieniędzy, obejrzyj bilans niżej. "
                 f"Twój limit: {zl(cfg.kwota)} na pozycję, {zl(cfg.max_lacznie)} łącznie (najwyżej {pozycji} pozycji naraz).")
    if przejrzane:
        w.append("Przejrzałem: " + ", ".join(f"{n} {ILU[r]}" for r, n in przejrzane.items()) + f" → **pomysłów: {ile}**.")
    if ile == 0:
        w.append("Dziś nic nie spełniło progów. Nie naciągam - brak pomysłu to też informacja.")
    elif ile < 3:
        w.append("Dziś mniej niż 3 - słabszych sygnałów nie dopycham na siłę.")
    w.append("To pomysły do sprawdzenia, nie porady. Bot niczego nie kupuje - decyzja jest Twoja.")
    return "\n".join(w)


def _wiersz_wyniku(w):
    p, h = w["pomysl"], w["horyzont"]
    nazwa = p["nazwa"] or p["symbol"]
    if w.get("brak"):
        return f"❔ {nazwa} (pomysł z {dzien_krotko(p['data_danych'])}, po {h} dniach): brak notowań - być może zdjęta z giełdy."
    znak = "🟢" if w["wynik_pln"] > 0 else "🔴"   # zielone = zarobek w zł po kosztach
    ind = f", rynek w tym czasie {proc(w['zwrot_indeksu'])}" if w["zwrot_indeksu"] is not None else ""
    return (f"{znak} {nazwa} (pomysł z {dzien_krotko(p['data_danych'])}, po {h} dniach): **{proc(w['zwrot'])}**{ind}"
            f" → na papierze {zl(w['wynik_pln'], znak=True)}")


def linie_bilansu(bil, koszt_proc):
    if not bil:
        return []
    linie = []
    najwiecej = 0
    for h, b in bil.items():
        if not b["n"]:
            linie.append(f"• po {h} dniach: brak notowań ({b['brak']})")
            continue
        najwiecej = max(najwiecej, b["n"])
        tekst = (f"• po {h} dniach: {odmiana(b['n'], 'pomysł', 'pomysły', 'pomysłów')}, na plusie {b['plus']}, "
                 f"średnio {proc(b['sr'])}")
        if b["sr_ind"] is not None and b["n_ind"]:
            tekst += f" (rynek: {proc(b['sr_ind'])}; lepsze od rynku: {b['lepsze']} z {b['n_ind']})"
        tekst += f", razem na papierze {zl(b['zl'], znak=True)}"
        if b["brak"]:
            tekst += f"; bez notowań: {b['brak']}"
        linie.append(tekst)
    linie.append(f"\"Na plusie\" i kwoty w zł: po kursie walut i po założonych kosztach {str(koszt_proc).replace('.', ',')}% "
                 "(kupno+sprzedaż). \"Rynek\": S&P 500 / WIG20 / Bitcoin w tym samym czasie.")
    if najwiecej < 30:
        linie.append("Mało pomysłów - to jeszcze niczego nie dowodzi (ani dobrze, ani źle).")
    return linie


def stopka(dzis, pompki, nowe_wyniki, bil, bledy, uwagi, koszt_proc):
    cz = []
    if pompki:
        lista = ", ".join(f"{naz} ({ile})" for naz, ile in pompki[:6])
        cz.append("⚠️ **Pominięte jako możliwe pompowanie ceny - nie goń:** " + lista + "."
                  + (f" I {len(pompki) - 6} innych." if len(pompki) > 6 else ""))
    if nowe_wyniki:
        linie = [_wiersz_wyniku(w) for w in nowe_wyniki[:15]]
        if len(nowe_wyniki) > 15:
            linie.append(f"…i {len(nowe_wyniki) - 15} więcej (pełna lista: 5_wyniki.bat).")
        cz.append("📈 **Sprawdzone dziś stare pomysły:**\n" + "\n".join(linie))
    lb = linie_bilansu(bil, koszt_proc)
    if lb:
        cz.append("🧮 **Bilans bota (wszystkie sprawdzone pomysły):**\n" + "\n".join(lb))
    if uwagi:
        cz.append("ℹ️ " + "\nℹ️ ".join(uwagi))
    if bledy:
        cz.append("❗ **Problemy dziś:**\n" + _punkty(bledy))
    cz.append("🚧 **Pułapka dnia:** " + PULAPKI[dzis.toordinal() % len(PULAPKI)])
    return [_tnij(c, LIMIT_TRESCI) for c in cz]


def _bez_linkow(tekst):
    """[tytuł](adres) -> 'tytuł' (długie adresy Google News) albo 'tytuł: adres'."""
    return _LINK.sub(lambda m: m.group(1) if "news.google.com" in m.group(2) else f"{m.group(1)}: {m.group(2)}", tekst)


def jako_tekst(raport):
    """Ten sam raport do pliku i na ekran."""
    cz = [raport["naglowek"], ""]
    for e in raport["pomysly"]:
        cz += ["=" * 70, e["title"], "-" * 70, _bez_linkow(e["description"]), ""]
    cz.append("=" * 70)
    cz += ["\n\n".join(raport["stopka"])]
    return "\n".join(cz) + "\n"
