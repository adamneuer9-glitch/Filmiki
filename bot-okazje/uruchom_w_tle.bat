@echo off
rem Ten plik uruchamia Harmonogram zadan Windows. Nie pyta o nic i sam sie zamyka.
cd /d "%~dp0"
if not exist "logi" mkdir "logi"
if not exist ".venv\Scripts\python.exe" exit /b 1
".venv\Scripts\python.exe" bot.py >> "logi\harmonogram.log" 2>&1
exit /b %errorlevel%
