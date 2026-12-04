@echo off
setlocal
cd /d "%~dp0"
title Bot Okazje - instalacja
echo.
echo  Bot Okazje - instalacja. Potrwa kilka minut, potrzebny internet.
echo.
set "PY="
py -3 --version >nul 2>&1 && set "PY=py -3"
if not defined PY python --version >nul 2>&1 && set "PY=python"
if not defined PY goto brak_pythona

echo Znaleziony Python:
%PY% --version
%PY% -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)"
if errorlevel 1 goto stary_python
echo.
if exist ".venv\Scripts\python.exe" goto biblioteki
echo Tworze osobny folder na biblioteki...
%PY% -m venv .venv
if errorlevel 1 goto blad

:biblioteki
echo Pobieram biblioteki...
".venv\Scripts\python.exe" -m pip install --upgrade pip >nul 2>&1
".venv\Scripts\python.exe" -m pip install --upgrade -r requirements.txt
if errorlevel 1 goto blad
echo.
echo [OK] Zainstalowane.
echo Teraz: wklej adres webhooka do pliku ustawienia.ini, a potem uruchom 2_test.bat
echo.
pause
exit /b 0

:brak_pythona
echo [BLAD] Nie znalazlem Pythona na tym komputerze.
echo.
echo  1. Wejdz na https://www.python.org/downloads/ i pobierz Pythona.
echo  2. W instalatorze ZAZNACZ na dole pole "Add python.exe to PATH".
echo  3. Po instalacji uruchom ten plik jeszcze raz.
echo.
pause
exit /b 1

:stary_python
echo.
echo [BLAD] Ten Python jest za stary. Potrzebny jest 3.10 lub nowszy.
echo Pobierz nowego z https://www.python.org/downloads/ i uruchom ten plik jeszcze raz.
echo.
pause
exit /b 1

:blad
echo.
echo [BLAD] Instalacja sie nie udala. Sprawdz internet i sprobuj jeszcze raz.
echo Jesli dalej nie dziala, zrob zdjecie tego okna.
echo.
pause
exit /b 1
