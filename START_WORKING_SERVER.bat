@echo off
echo ========================================
echo Starting WORKING Backend Server
echo ========================================
echo.
echo This server has enhanced logging and debugging!
echo Port: 8001 (different from old server)
echo.

cd backend
echo Starting working server...
echo Server will run on: http://localhost:8001
echo.
echo Keep this window open!
echo.

python working_server.py

echo.
echo Server stopped.
