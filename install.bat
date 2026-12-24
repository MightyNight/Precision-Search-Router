@echo off
chcp 65001 >nul
setlocal
set "SCRIPT_DIR=%~dp0"
echo === Precision-Search-Router Installer ===
powershell -NoProfile -ExecutionPolicy Bypass -File "%SCRIPT_DIR%install.ps1" %*
if errorlevel 1 goto :fail
echo.
echo Done! Next: run "python scripts\setup_keys.py --only-free --open" for zero-leak API key setup.
pause
exit /b 0

:fail
echo.
echo [ERROR] Installation failed. Please run install.ps1 in PowerShell to inspect details.
pause
exit /b 1
