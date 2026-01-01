@echo off
echo ========================================
echo Starting Backend Server
echo ========================================
echo.

cd backend
echo Activating virtual environment...
call ..\.venv\Scripts\activate.bat

echo.
echo Starting backend server...
echo Server will run on: http://localhost:8000
echo.
echo Keep this window open!
echo.

python simple_server.py
