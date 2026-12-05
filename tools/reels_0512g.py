#!/usr/bin/env python3
"""05.12: @vint3dziaarzz, 7 krótkich rolek z jednej głosówki właściciela (pocięta na g1..g11).
Tło: nagrania ekranu właściciela (blokada, portfel, metki JPG, strona główna). Koniec: „link w bio”.
Usage: reels_0512g.py g1 g2 g3 g6 g9 g10 g11"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import reels_2811v as V
import reels_glos as G
import reels_pro as RP

D = "/home/user/Filmiki/rolki/0512g"
for m in (G, RP):
    m.D = D
V.D = D
RP.OUTD = D
Y, WH = V.YEL, (245, 245, 245)
BIO = ("CAŁY PORADNIK", "W BIO")
BAN = ("blokada.mp4", 0.3, 5.6, 1, 0)
METKA = ("jpg.mp4", 3.6, 9.4, 1, 0)

G.JOBS.update(
    g1=dict(voice="g1", out="", blur=G.BLOK_BLUR, segs=[BAN, BAN, BAN, BAN],
            hooks=[(0, "DOSTAŁEŚ BANA?", "NIE PISZ NA SZYBKO"), (8.6, *BIO)],
            stickers=[(3.0, 4.0, "PIERWSZA WIADOMOŚĆ DECYDUJE", 1000, 46, Y), (4.1, 5.3, "KRÓTKO I SPOKOJNIE", 1000, 64, WH),
                      (5.4, 8.5, "DOWODY: METKI, PARAGONY", 1000, 52, Y)],
            cta=(9.4, "bio", None)),
    g2=dict(voice="g2", out="", blur=G.BLOK_BLUR, segs=[BAN, ("blokada.mp4", 9.0, 12.0, 1, 0), BAN, BAN],
            hooks=[(0, "ODRZUCILI ODWOŁANIE?", "TO NIE KONIEC")], end_bio=BIO,
            stickers=[(2.0, 4.2, "NAPISZ DRUGI RAZ, INACZEJ", 1000, 50, WH), (4.3, 6.5, "ART. 20 i 21 DSA", 1000, 76, Y),
                      (6.6, 99, "CZŁOWIEK, NIE AUTOMAT", 1000, 60, WH)]),
    g3=dict(voice="g3", out="", blur=G.BLOK_BLUR, segs=[("blokada.mp4", 17.0, 30.0, 1, 0)],
            hooks=[(0, "BAN I KASA", "UWIĘZIONA W PORTFELU?")], end_bio=BIO,
            stickers=[(3.8, 5.1, "ZAŻĄDAJ WYPŁATY NA PIŚMIE", 1000, 50, WH), (6.4, 99, "SKARGA: VVTAT (LITWA)", 1000, 68, Y)]),
    g6=dict(voice="g6", out="", segs=[("home1.mp4", 0.3, 4.4, 1, 0)] * 5,   # home1 5.2–6.7 s pomijamy: wiersz „Ekspozycja” z cudzym loginem
            hooks=[(0, "NOWE KONTO", "NA VINTED?")], end_bio=BIO,
            stickers=[(2.0, 6.6, "1. TYDZIEŃ: TANIE, UŻYWANE", 1000, 50, Y), (6.7, 12.4, "DROGIE: PO KILKU TRANSAKCJACH", 1000, 46, WH),
                      (12.5, 99, "MNIEJSZA SZANSA NA BANA", 1000, 60, Y)]),
    g9=dict(voice="g9", out="", segs=[METKA, METKA, METKA],
            hooks=[(0, "„SPRAWDZAMY", "OGŁOSZENIE”?"), (5.9, *BIO)],
            stickers=[(1.9, 2.6, "NIE USUWAJ!", 1000, 80, Y), (2.7, 4.0, "1. METKA PRZY KARKU", 1000, 60, WH),
                      (4.1, 4.9, "2. METKA ZE SKŁADEM", 1000, 60, WH), (5.0, 5.9, "3. DOWÓD ZAKUPU", 1000, 60, WH)],
            cta=(6.6, "bio", None)),
    g10=dict(voice="g10", out="", segs=[("home1.mp4", 0.3, 2.9, 1, 0), METKA, METKA],
             hooks=[(0, "MASZ ORYGINAŁ", "A VINTED USUWA?"), (4.4, *BIO)],
             stickers=[(2.6, 4.3, "SPRAWDŹ ZDJĘCIA", 1000, 72, Y)],
             cta=(8.3, "bio", None)),
    g11=dict(voice="g11", out="", segs=[METKA, METKA],
             hooks=[(0, "ORYGINAŁ?", "SPRAWDŹ W 30 SEKUND")], end_bio=BIO,
             stickers=[(1.6, 2.9, "1. METKA PRZY KARKU", 1000, 60, Y), (3.0, 4.4, "2. WASH TAG", 1000, 72, WH),
                       (4.5, 5.7, "3. RÓWNE SZWY", 1000, 72, Y), (5.8, 99, "4. ZERO DZIUREK PO IGLE", 1000, 52, WH)]),
)
ST = dict(g1=("red", "G1_ban_nie_pisz_na_szybko"), g2=("red", "G2_odrzucone_odwolanie"), g3=("red", "G3_kasa_w_portfelu"),
          g6=("green", "G6_nowe_konto_pierwszy_tydzien"), g9=("yellow", "G9_sprawdzamy_ogloszenie"),
          g10=("yellow", "G10_oryginal_usuniety"), g11=("blue", "G11_oryginal_30_sekund"))
for k, (acc, out) in ST.items():
    RP.STYLE[k] = dict(acc=acc, layout="full", zoom=0.045, trans="red" if acc == "red" else "flash", cap="chunk",
                       shake=10 if acc == "red" else 0, out=f"{out}.mp4")

if __name__ == "__main__":
    for n in sys.argv[1:]:
        RP.make(n)
