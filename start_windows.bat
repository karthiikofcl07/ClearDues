@echo off
setlocal
cd /d "%~dp0"
if not exist "backend\.venv\Scripts\python.exe" (
  echo Backend libraries are not installed. Run setup_windows.bat first.
  pause
  exit /b 1
)
if not exist "frontend\node_modules" (
  echo Frontend libraries are not installed. Run setup_windows.bat first.
  pause
  exit /b 1
)
if not exist "backend\.env" copy "backend\.env.example" "backend\.env" >nul
if not exist "frontend\.env.local" copy "frontend\.env.local.example" "frontend\.env.local" >nul
start "ClearDues API" cmd /k "cd /d ""%~dp0backend"" && .venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000"
timeout /t 3 /nobreak >nul
start "ClearDues Frontend" cmd /k "cd /d ""%~dp0frontend"" && npm run dev"
timeout /t 5 /nobreak >nul
start "" http://localhost:3000/login
echo ClearDues is starting.
echo Frontend: http://localhost:3000
echo Backend:  http://localhost:8000
echo API docs: http://localhost:8000/docs
