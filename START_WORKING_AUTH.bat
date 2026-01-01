@echo off
echo ========================================
echo Starting AI Tutor Backend (Working Version)
echo ========================================
echo.

cd backend
echo Activating virtual environment...
call ..\.venv\Scripts\activate.bat

echo Starting simple auth backend...
echo Server will start on http://localhost:8000
echo.
python simple_auth_backend.py

pause
