@echo off
setlocal
cd /d "%~dp0"
if not exist "backend\.venv\Scripts\python.exe" (echo Run setup_windows.bat first.& pause& exit /b 1)
if not exist "backend\.env" copy "backend\.env.example" "backend\.env" >nul
"backend\.venv\Scripts\python.exe" -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000 --app-dir backend
pause
