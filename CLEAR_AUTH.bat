@echo off
echo ========================================
echo Clear Authentication State
echo ========================================
echo.
echo This will clear stored authentication data
echo so you can see the signin/signup pages again.
echo.

echo Clearing localStorage data...
echo You need to do this in your browser:
echo.
echo 1. Press F12 to open Developer Tools
echo 2. Go to Console tab
echo 3. Type and run: localStorage.clear()
echo 4. Refresh the page
echo.
echo OR:
echo 1. Press F12
echo 2. Go to Application tab
echo 3. Local Storage → http://localhost:3002
echo 4. Clear all data
echo.
echo After clearing, refresh the page to see signin/signup!
pause
