@echo off
cd /d "%~dp0"
chcp 65001 >nul 2>&1
echo ========================================
echo   BotWindown - Build Single .exe
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python khong tim thay. Cai Python 3.10+ tu python.org
    pause
    exit /b 1
)

REM Create venv if not exists
if not exist ".venv" (
    echo [1/4] Tao virtual environment...
    python -m venv .venv
)

echo [2/4] Cai dat dependencies...
call .venv\Scripts\activate.bat
pip install -q PySide6 pyinstaller

echo [3/4] Build file .exe...
pyinstaller --clean --noconfirm botwindown_onefile.spec

if exist "dist\BotWindown.exe" (
    echo.
    echo ========================================
    echo   THANH CONG!
    echo   File: dist\BotWindown.exe
    echo ========================================
    echo.
    echo Gui file BotWindown.exe cho nguoi khac,
    echo ho chi can double-click de chay!
) else (
    echo.
    echo [ERROR] Build that bai!
)

pause
