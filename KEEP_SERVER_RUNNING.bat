@echo off
echo ========================================
echo Keep Backend Server Running
echo ========================================
echo.
echo This will start the backend and keep it running
echo.
echo IMPORTANT: 
echo - Do NOT close this window
echo - Open a NEW window for other commands
echo - Press Ctrl+C to stop the server
echo.

cd backend
call ..\.venv\Scripts\activate.bat

echo Starting stable backend server...
echo Server will run on: http://localhost:8000
echo.
python stable_server.py

echo.
echo Server stopped.
