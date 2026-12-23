@echo off
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    where py >nul 2>nul
    if errorlevel 1 (
        python -m venv .venv
    ) else (
        py -3 -m venv .venv
    )
    if errorlevel 1 goto setup_error
)

".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto setup_error

".venv\Scripts\python.exe" -m flask --app vue.pages run --debug
goto end

:setup_error
echo.
echo Impossible de preparer ou de lancer l'application.
echo Verifiez que Python 3 est installe et que requirements.txt est accessible.
pause
exit /b 1

:end
endlocal
