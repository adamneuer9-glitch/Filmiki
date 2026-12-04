@echo off
cd /d "%~dp0"
title Bot Okazje
if not exist ".venv\Scripts\python.exe" goto brak
".venv\Scripts\python.exe" bot.py --na-sucho
echo.
pause
exit /b 0

:brak
echo [BLAD] Najpierw uruchom plik 1_instaluj.bat
echo.
pause
exit /b 1
