"""Pakuje bota do BotOkazje.zip (bez testowych śmieci). Użycie: python zrob_zip.py [plik_wyjsciowy.zip]"""
import os
import sys
import zipfile

TU = os.path.dirname(os.path.abspath(__file__))
POMIN_KATALOGI = {".venv", "__pycache__", "logi", "raporty", ".git"}
POMIN_PLIKI = {"pomysly.db", "wyniki.csv", ".gitignore", ".gitattributes", "zrob_zip.py"}


def main():
    cel = sys.argv[1] if len(sys.argv) > 1 else os.path.join(TU, "BotOkazje.zip")
    ile = 0
    with zipfile.ZipFile(cel, "w", zipfile.ZIP_DEFLATED) as z:
        for korzen, katalogi, pliki in os.walk(TU):
            katalogi[:] = sorted(k for k in katalogi if k not in POMIN_KATALOGI)
            for p in sorted(pliki):
                if p in POMIN_PLIKI or p.endswith((".zip", ".pyc")):
                    continue
                pelna = os.path.join(korzen, p)
                z.write(pelna, os.path.join("BotOkazje", os.path.relpath(pelna, TU)))
                ile += 1
    print(f"{cel}: {ile} plików, {os.path.getsize(cel) // 1024} KB")


if __name__ == "__main__":
    main()
