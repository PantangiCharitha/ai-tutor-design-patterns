Write-Host "Starting AI Tutor Backend..." -ForegroundColor Green
Write-Host ""

# Try to find Python
$pythonFound = $false

# Check common Python locations
$pythonPaths = @(
    "python",
    "python3",
    "py",
    "C:\Python312\python.exe",
    "C:\Python311\python.exe",
    "C:\Users\Maalika\AppData\Local\Programs\Python\Python312\python.exe"
)

foreach ($py in $pythonPaths) {
    try {
        & $py --version | Out-Null
        $pythonFound = $true
        Write-Host "Found Python: $py" -ForegroundColor Green
        break
    } catch {
        continue
    }
}

if (-not $pythonFound) {
    Write-Host "Python not found. Please install Python or add it to PATH." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "Installing dependencies..." -ForegroundColor Yellow
& $py -m pip install fastapi uvicorn pydantic sqlalchemy passlib python-jose python-multipart email-validator

Write-Host "Starting server..." -ForegroundColor Green
& $py main.py

Read-Host "Press Enter to exit"
