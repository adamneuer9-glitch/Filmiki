"""Baza SQLite: zapisane pomysły, ich wyniki po 7/30/90 dniach, własna historia obrotu krypto."""
import csv
import sqlite3
from datetime import date, datetime, timedelta, timezone

HORYZONTY = (7, 30, 90)
BRAK_DANYCH_PO_DNIACH = 15   # tyle dni po terminie czekamy na cenę, potem zapisujemy "brak danych"

SCHEMAT = """
CREATE TABLE IF NOT EXISTS pomysly (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    utworzono TEXT NOT NULL,          -- chwila zapisu (UTC, ISO)
    data_danych TEXT NOT NULL,        -- dzień, z którego jest cena wejścia
    rynek TEXT NOT NULL,              -- USA / PL / KRYPTO
    symbol TEXT NOT NULL,
    nazwa TEXT,
    sygnaly TEXT,                     -- kody sygnałów po przecinku
    punkty INTEGER,
    ryzyko TEXT,
    cena_wejscia REAL NOT NULL,
    waluta TEXT,
    kurs_pln REAL,                    -- ile zł za 1 jednostkę waluty w dniu wejścia
    indeks_symbol TEXT,
    indeks_wejscie REAL,
    stawka_pln REAL,
    tryb TEXT                         -- 'papier' albo 'po_papierze' (bot i tak nic nie kupuje)
);
CREATE TABLE IF NOT EXISTS wyniki (
    pomysl_id INTEGER NOT NULL REFERENCES pomysly(id),
    horyzont INTEGER NOT NULL,        -- 7 / 30 / 90
    sprawdzono TEXT NOT NULL,
    data_ceny TEXT,
    cena REAL,                        -- NULL = brak danych (np. spółka zdjęta z giełdy)
    zwrot REAL,                       -- w walucie instrumentu, ułamek
    zwrot_indeksu REAL,
    wynik_pln REAL,                   -- na stawce, po kursie walut i założonych kosztach
    PRIMARY KEY (pomysl_id, horyzont)
);
CREATE TABLE IF NOT EXISTS krypto_dziennie (
    dzien TEXT NOT NULL, coin_id TEXT NOT NULL, wolumen REAL, cena REAL,
    PRIMARY KEY (dzien, coin_id)
);
CREATE TABLE IF NOT EXISTS meta (klucz TEXT PRIMARY KEY, wartosc TEXT);
"""


def otworz(sciezka, w_pamieci=False):
    """w_pamieci=True: kopia bazy w pamięci (tryb 'na sucho' - nic nie zostaje zapisane)."""
    if w_pamieci:
        db = sqlite3.connect(":memory:")
        if sciezka:
            try:
                zrodlo = sqlite3.connect(f"file:{sciezka}?mode=ro", uri=True)
                zrodlo.backup(db)
                zrodlo.close()
            except sqlite3.Error:
                pass
    else:
        db = sqlite3.connect(sciezka)
    db.row_factory = sqlite3.Row
    db.executescript(SCHEMAT)
    db.commit()
    return db


def meta(db, klucz, domyslna=None):
    w = db.execute("SELECT wartosc FROM meta WHERE klucz=?", (klucz,)).fetchone()
    return w["wartosc"] if w else domyslna


def ustaw_meta(db, klucz, wartosc):
    db.execute("INSERT INTO meta(klucz, wartosc) VALUES(?,?) ON CONFLICT(klucz) DO UPDATE SET wartosc=excluded.wartosc",
               (klucz, str(wartosc)))
    db.commit()


def dzien_startu(db, dzis):
    s = meta(db, "start")
    if not s:
        ustaw_meta(db, "start", dzis.isoformat())
        return dzis
    return date.fromisoformat(s)


def niedawno_podsuniete(db, dzis, dni):
    od = (dzis - timedelta(days=dni)).isoformat()
    return {(r["rynek"], r["symbol"]) for r in
            db.execute("SELECT rynek, symbol FROM pomysly WHERE substr(utworzono,1,10) > ?", (od,))}


def zapisz_pomysl(db, p, stawka, tryb, teraz_utc):
    cur = db.execute(
        "INSERT INTO pomysly(utworzono, data_danych, rynek, symbol, nazwa, sygnaly, punkty, ryzyko, cena_wejscia, waluta,"
        " kurs_pln, indeks_symbol, indeks_wejscie, stawka_pln, tryb) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        (teraz_utc.isoformat(timespec="seconds"), p["data_danych"].isoformat(), p["rynek"], p["symbol"], p["nazwa"],
         ",".join(s.kod for s in p["sygnaly"]), p["punkty"], p["ryzyko"], p["cena"], p["waluta"], p.get("kurs_pln"),
         p.get("indeks_symbol"), p.get("indeks_cena"), stawka, tryb))
    db.commit()
    return cur.lastrowid


def do_sprawdzenia(db, dzis):
    """Pary (pomysł, horyzont), dla których minął termin i nie ma jeszcze wyniku."""
    wynik = []
    for r in db.execute("SELECT * FROM pomysly ORDER BY id"):
        d0 = date.fromisoformat(r["data_danych"])
        zrobione = {w["horyzont"] for w in db.execute("SELECT horyzont FROM wyniki WHERE pomysl_id=?", (r["id"],))}
        for h in HORYZONTY:
            if h not in zrobione and d0 + timedelta(days=h) <= dzis:
                wynik.append((dict(r), h))
    return wynik


def zapisz_wynik(db, pomysl_id, horyzont, dzis, data_ceny, cena, zwrot, zwrot_indeksu, wynik_pln):
    db.execute("INSERT OR REPLACE INTO wyniki VALUES(?,?,?,?,?,?,?,?)",
               (pomysl_id, horyzont, dzis.isoformat(), data_ceny.isoformat() if data_ceny else None,
                cena, zwrot, zwrot_indeksu, wynik_pln))
    db.commit()


def zapisz_krypto_dzien(db, dzis, monety):
    db.executemany("INSERT OR REPLACE INTO krypto_dziennie VALUES(?,?,?,?)",
                   [(dzis.isoformat(), m["id"], m.get("total_volume"), m.get("current_price")) for m in monety])
    db.commit()


def sredni_wolumen_krypto(db, dzis, min_dni, okno=20):
    """{coin_id: średni wolumen z własnych zapisów} - tylko dla monet z co najmniej min_dni zapisów."""
    od = (dzis - timedelta(days=okno + 5)).isoformat()
    wiersze = db.execute(
        "SELECT coin_id, AVG(wolumen) AS sr, COUNT(*) AS n FROM krypto_dziennie"
        " WHERE dzien >= ? AND dzien < ? AND wolumen > 0 GROUP BY coin_id", (od, dzis.isoformat()))
    return {r["coin_id"]: r["sr"] for r in wiersze if r["n"] >= min_dni}


def bilans(db):
    """Podsumowanie po horyzontach. 'plus' = na plusie w zł po kosztach; 'lepsze' = lepsze od rynku."""
    wynik = {}
    for h in HORYZONTY:
        r = db.execute(
            "SELECT COUNT(*) AS n, SUM(wynik_pln > 0) AS plus, AVG(zwrot) AS sr, AVG(zwrot_indeksu) AS sr_ind,"
            " SUM(wynik_pln) AS zl, SUM(zwrot > zwrot_indeksu) AS lepsze, COUNT(zwrot_indeksu) AS n_ind"
            " FROM wyniki WHERE horyzont=? AND cena IS NOT NULL", (h,)).fetchone()
        brak = db.execute("SELECT COUNT(*) AS n FROM wyniki WHERE horyzont=? AND cena IS NULL", (h,)).fetchone()["n"]
        if r["n"] or brak:
            wynik[h] = {"n": r["n"], "plus": r["plus"] or 0, "sr": r["sr"], "sr_ind": r["sr_ind"], "zl": r["zl"] or 0.0,
                        "lepsze": r["lepsze"] or 0, "n_ind": r["n_ind"] or 0, "brak": brak}
    return wynik


def bilans_wg_sygnalu(db, horyzont):
    wiersze = db.execute(
        "SELECT p.sygnaly, w.zwrot, w.zwrot_indeksu FROM wyniki w JOIN pomysly p ON p.id=w.pomysl_id"
        " WHERE w.horyzont=? AND w.cena IS NOT NULL", (horyzont,)).fetchall()
    zb = {}
    for r in wiersze:
        for kod in (r["sygnaly"] or "").split(","):
            if kod:
                zb.setdefault(kod, []).append((r["zwrot"], r["zwrot_indeksu"]))
    return {k: {"n": len(v), "sr": sum(x[0] for x in v) / len(v),
                "sr_ind": sum((x[1] or 0) for x in v) / len(v)} for k, v in zb.items()}


def eksport_csv(db, sciezka):
    """Plik do Excela (polski Excel: średnik i przecinek dziesiętny)."""
    def pl(x, m=2):
        return "" if x is None else f"{x:.{m}f}".replace(".", ",")

    naglowek = ["id", "data", "rynek", "symbol", "nazwa", "sygnaly", "punkty", "ryzyko", "cena_wejscia", "waluta", "stawka_zl"]
    for h in HORYZONTY:
        naglowek += [f"zwrot_{h}d_%", f"indeks_{h}d_%", f"wynik_{h}d_zl"]
    with open(sciezka, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(naglowek)
        for p in db.execute("SELECT * FROM pomysly ORDER BY id"):
            wiersz = [p["id"], p["data_danych"], p["rynek"], p["symbol"], p["nazwa"], p["sygnaly"], p["punkty"], p["ryzyko"],
                      pl(p["cena_wejscia"], 4), p["waluta"], pl(p["stawka_pln"], 0)]
            wyn = {r["horyzont"]: r for r in db.execute("SELECT * FROM wyniki WHERE pomysl_id=?", (p["id"],))}
            for h in HORYZONTY:
                r = wyn.get(h)
                if r is None:
                    wiersz += ["", "", ""]
                elif r["cena"] is None:
                    wiersz += ["brak danych", "", ""]
                else:
                    wiersz += [pl(r["zwrot"] * 100), pl(None if r["zwrot_indeksu"] is None else r["zwrot_indeksu"] * 100),
                               pl(r["wynik_pln"])]
            w.writerow(wiersz)
