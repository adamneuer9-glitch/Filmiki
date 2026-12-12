@echo off
chcp 65001 >nul
cd /d "%~dp0"
rem Jeśli TikTok/Instagram nie chce pobrać, wpisz przeglądarkę, w której jesteś zalogowany: firefox, edge albo chrome
set PRZEGLADARKA=
set MEMY_COOKIES=%PRZEGLADARKA%

where python >nul 2>nul
if errorlevel 1 (
  echo Brak Pythona. Zainstaluj go z python.org ^(zaznacz "Add python.exe to PATH"^) i uruchom ten plik jeszcze raz.
  pause & exit /b
)
echo Sprawdzam / aktualizuje narzedzia (yt-dlp, ffmpeg)...
python -m pip install -q -U yt-dlp imageio-ffmpeg
python zbierz.py
pause
