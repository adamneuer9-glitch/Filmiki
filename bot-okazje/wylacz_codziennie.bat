@echo off
title Bot Okazje - wylaczanie
schtasks /Delete /TN "BotOkazje" /F
echo.
echo Jesli wyzej jest napis SUKCES albo SUCCESS - bot nie bedzie sie juz sam uruchamial.
echo.
pause
