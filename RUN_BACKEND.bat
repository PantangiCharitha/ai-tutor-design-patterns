@echo off
echo ========================================
echo Starting AI Tutor Backend Server
echo ========================================
echo.

cd backend

echo Activating virtual environment...
call ..\.venv\Scripts\activate.bat

echo.
echo Starting authentication server...
echo Server will run on: http://localhost:8000
echo.
echo Press Ctrl+C to stop the server
echo.

python working_auth_server.py
