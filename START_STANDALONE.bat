@echo off
echo ========================================
echo Starting Standalone Backend Server
echo ========================================
echo.
echo This server works without virtual environment!
echo.

cd backend
echo Starting standalone server...
echo Server will run on: http://localhost:8000
echo.
echo Keep this window open!
echo.

python standalone_server.py

echo.
echo Server stopped.
