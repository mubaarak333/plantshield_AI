@echo off
echo ========================================
echo PlantShield AI - Complete Restart
echo ========================================
echo.

echo Step 1: Stopping all servers...
echo Killing processes on port 5000 and 3000...

for /f "tokens=5" %%a in ('netstat -aon ^| findstr :5000') do taskkill /F /PID %%a 2>nul
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :3000') do taskkill /F /PID %%a 2>nul

timeout /t 2 /nobreak > nul

echo.
echo Step 2: Cleaning database...
cd backend
del gridmind.db 2>nul
python init_db.py

echo.
echo Step 3: Starting fresh servers...
start "PlantShield Backend" cmd /k "python app.py"

timeout /t 3 /nobreak > nul

cd ..\frontend
start "PlantShield Frontend" cmd /k "npm start"

cd ..

echo.
echo ========================================
echo Servers Restarted!
echo ========================================
echo.
echo Backend:  http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo Wait 10 seconds, then try registering with:
echo Email: newuser@plantshield.com
echo Password: test123
echo.
pause
