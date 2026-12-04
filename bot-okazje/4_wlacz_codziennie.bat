@echo off
setlocal
cd /d "%~dp0"
title Bot Okazje - codzienne uruchamianie
if not exist ".venv\Scripts\python.exe" goto brak
echo.
echo  Bot bedzie sie uruchamial sam, raz dziennie.
echo  Najlepiej rano, przed 9:00 - po zamknieciu gieldy w USA, przed otwarciem w Warszawie.
echo.
set "GODZ=07:30"
set /p "GODZ=O ktorej godzinie? Wpisz np. 07:30 i nacisnij Enter. Sam Enter = 07:30: "
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0harmonogram.ps1" -Godzina "%GODZ%"
if errorlevel 1 goto blad
echo.
pause
exit /b 0

:brak
echo [BLAD] Najpierw uruchom plik 1_instaluj.bat
echo.
pause
exit /b 1

:blad
echo.
echo [BLAD] Nie udalo sie ustawic harmonogramu.
echo Mozesz ustawic go recznie - instrukcja jest w pliku CZYTAJ_MNIE.txt, punkt "Harmonogram recznie".
echo.
pause
exit /b 1
