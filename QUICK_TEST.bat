@echo off
echo ========================================
echo Quick Backend Test
echo ========================================
echo.
cd backend

echo Starting test server...
echo This will start a simple server for testing
echo.
echo 1. Server will run on http://localhost:8000
echo 2. Go to http://localhost:3003 in browser
echo 3. Click "Test Backend Connection" button
echo 4. Should show "Backend is connected!"
echo.

call ..\.venv\Scripts\activate.bat
python test_server.py

pause
