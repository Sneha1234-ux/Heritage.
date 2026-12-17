@echo off
cd /d "%~dp0"

start "" cmd /c "python manage.py runserver"

:WAIT
powershell -NoProfile -Command "try { $r = Invoke-WebRequest -Uri 'http://127.0.0.1:8000/' -UseBasicParsing -TimeoutSec 1; exit 0 } catch { exit 1 }"

if errorlevel 1 (
    timeout /t 1 /nobreak >nul
    goto WAIT
)

start "" http://127.0.0.1:8000/
exit