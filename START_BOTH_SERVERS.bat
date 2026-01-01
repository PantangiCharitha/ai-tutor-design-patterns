@echo off
echo ========================================
echo Starting AI Tutor Application
echo ========================================
echo.

echo Step 1: Starting Backend Server...
cd backend
call ..\.venv\Scripts\activate.bat
python main.py
echo Backend should be running on http://localhost:8000
echo.

echo Step 2: Starting Frontend Server...
cd ../frontend
npm run dev
echo Frontend should be running on http://localhost:3003
echo.

echo ========================================
echo Both servers are starting!
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3003
echo ========================================
pause
