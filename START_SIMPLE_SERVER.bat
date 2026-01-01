@echo off
echo Starting Simple Backend Server...
cd backend
call ..\.venv\Scripts\activate.bat
python simple_server.py
pause
