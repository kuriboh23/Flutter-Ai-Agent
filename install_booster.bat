@echo off
setlocal enabledelayedexpansion

echo ==========================================
echo     🚀 Booster Installer (Agent Mode)
echo ==========================================

REM ----- Config Vars -----
set APP_NAME=flutter_agent
set SPEC_FILE=booster.spec
set SOURCE_SCRIPT=main.py
set INSTALL_TARGET=C:\Booster
set DIST_FOLDER=dist\booster

echo ✅ [Step 1] Compiling Booster with PyInstaller...
pyinstaller !SPEC_FILE! --noconfirm --clean

if %errorlevel% NEQ 0 (
    echo ❌ PyInstaller failed. Check your Python environment.
    pause
    exit /b 1
)

echo ✅ [Step 2] Creating install folder...
mkdir !INSTALL_TARGET! 2>NUL

echo ✅ [Step 3] Copying executable...
xcopy /E /Y /I !DIST_FOLDER! !INSTALL_TARGET!\

echo ✅ [Step 4] Checking PATH...
for /f "tokens=2*" %%a in ('reg query "HKCU\Environment" /v PATH 2^>NUL') do set CURRENT_PATH=%%b
echo !CURRENT_PATH! | find /I "!INSTALL_TARGET!" >nul
if not !errorlevel!==0 (
    echo ✅ [Step 5] Adding !INSTALL_TARGET! to PATH...
    setx PATH "!CURRENT_PATH!;!INSTALL_TARGET!"
) else (
    echo 🔁 [PATH already contains this folder]
)

echo 🧠 Booster Agent CLI is now installed!
echo ▶ Run it anytime with: flutter_agent
echo ==========================================
pause