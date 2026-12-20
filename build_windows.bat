@echo off
setlocal
cd /d "%~dp0"

echo.
echo  ==========================================================
echo      HashSignCheck v1.0.0 - Windows Build Launcher
echo  ==========================================================
echo.

where python >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Python was not found. Install Python 3.10+ and add it to PATH.
    pause
    exit /b 1
)

python -m pip install --upgrade pip
if errorlevel 1 goto :failed
python -m pip install -r requirements-build.txt
if errorlevel 1 goto :failed

if not exist assets\hashsigncheck.ico (
    python -m PyInstaller --clean --noconfirm --onefile --windowed --name HashSignCheck src\hashsigncheck.py
) else (
    python -m PyInstaller --clean --noconfirm --onefile --windowed --name HashSignCheck --icon assets\hashsigncheck.ico src\hashsigncheck.py
)
if errorlevel 1 goto :failed

echo.
echo [SUCCESS] Your executable is ready: dist\HashSignCheck.exe
echo.
pause
exit /b 0

:failed
echo.
echo [ERROR] Build failed. Review the messages above.
echo.
pause
exit /b 1
