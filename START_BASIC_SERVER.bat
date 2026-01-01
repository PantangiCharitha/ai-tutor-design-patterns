@echo off
echo ========================================
echo Starting Basic HTTP Server
echo ========================================
echo.
echo This uses only built-in Python - no dependencies!
echo.

cd backend
echo Starting basic server...
echo Server will run on: http://localhost:8000
echo.
echo Keep this window open!
echo.

python basic_server.py

echo.
echo Server stopped.
