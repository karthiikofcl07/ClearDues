@echo off
setlocal EnableExtensions
cd /d "%~dp0"
title ClearDues - Clean Windows Installation

echo ==============================================
echo ClearDues - Clean Windows Installation
echo ==============================================
echo.
where python >nul 2>nul || (echo ERROR: Install Python 3.11 or 3.12 and enable PATH.& pause & exit /b 1)
where node >nul 2>nul || (echo ERROR: Install Node.js 20 LTS and reopen VS Code.& pause & exit /b 1)
where npm >nul 2>nul || (echo ERROR: npm was not found. Reinstall Node.js 20 LTS.& pause & exit /b 1)
python --version
node --version
npm --version

echo.
echo [1/5] Removing old local virtual environment...
if exist "backend\.venv" rmdir /s /q "backend\.venv"
echo [2/5] Creating fresh Python environment...
python -m venv backend\.venv
if errorlevel 1 goto failed
"backend\.venv\Scripts\python.exe" -m ensurepip --upgrade
if errorlevel 1 goto failed
"backend\.venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto failed
echo [3/5] Installing backend packages...
"backend\.venv\Scripts\python.exe" -m pip install --no-cache-dir -r "backend\requirements.txt"
if errorlevel 1 goto failed
if not exist "backend\.env" copy "backend\.env.example" "backend\.env" >nul
if not exist "frontend\.env.local" copy "frontend\.env.local.example" "frontend\.env.local" >nul

echo [4/5] Removing old frontend packages (if present)...
if exist "frontend\node_modules" rmdir /s /q "frontend\node_modules"
echo [5/5] Installing frontend packages. This can take several minutes...
pushd frontend
call npm install --no-audit --no-fund
if errorlevel 1 (popd & goto failed)
popd

echo.
echo SUCCESS: Installation completed.
echo Start backend with start_backend_windows.bat
 echo Start frontend with start_frontend_windows.bat
pause
exit /b 0
:failed
echo.
echo INSTALLATION FAILED. Do not close this window; copy the error output.
pause
exit /b 1
