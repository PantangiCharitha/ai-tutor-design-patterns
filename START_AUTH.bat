@echo off
echo ========================================
echo AI Tutor Backend Setup
echo ========================================
echo.

echo Step 1: Navigate to backend directory...
cd backend

echo Step 2: Install dependencies...
python -m pip install fastapi uvicorn pydantic sqlalchemy passlib python-jose python-multipart email-validator

echo.
echo Step 3: Start backend server...
echo Server will start on http://localhost:8000
echo.
python main.py

pause
