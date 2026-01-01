@echo off
echo ========================================
echo Quick Start Authentication Server
echo ========================================
echo.

cd backend
call ..\.venv\Scripts\activate.bat
python working_auth_server.py

pause
