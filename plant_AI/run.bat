@echo off
echo ========================================
echo GridMind AI - Starting Application
echo ========================================
echo.

echo [1/2] Starting Backend Server...
cd backend
start "GridMind Backend" cmd /c "run_backend.bat"
cd ..

echo Waiting for backend to initialize...
timeout /t 3 /nobreak > nul

echo.
echo [2/2] Starting Frontend Server...
cd frontend
start "GridMind Frontend" cmd /c "run_frontend.bat"
cd ..

echo.
echo ========================================
echo Servers Starting!
echo ========================================
echo.
echo Backend:  http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo Two windows have opened:
echo 1. Backend Server (Flask)
echo 2. Frontend Server (React)
echo.
echo Wait 10-15 seconds for servers to start
echo Then open: http://localhost:3000
echo.
echo To stop: Close both server windows
echo.
pause
