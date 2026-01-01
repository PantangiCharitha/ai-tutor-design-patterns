@echo off
echo ========================================
echo AI Tutor Authentication Server
echo ========================================
echo.
echo This will start the backend server
echo for signin and signup functionality
echo.
cd backend

echo Activating virtual environment...
call ..\.venv\Scripts\activate.bat

echo Starting authentication server...
echo.
echo 1. Server will start on http://localhost:8000
echo 2. Open browser and go to http://localhost:3003
echo 3. Test signup with: test@example.com / TestPass123
echo.
python working_auth_server.py

pause
