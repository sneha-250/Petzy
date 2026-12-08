@echo off
echo ========================================
echo Starting Petzy Backend Server
echo ========================================
echo.

REM Activate virtual environment
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
    echo ✓ Virtual environment activated
) else (
    echo ✗ Virtual environment not found!
    echo Please run setup.bat first
    pause
    exit /b 1
)

echo.
echo Checking Python...
python --version
echo.

echo Checking if port 5000 is available...
netstat -ano | findstr :5000
if %errorlevel% equ 0 (
    echo WARNING: Port 5000 is already in use!
    echo Please close the application using port 5000 or use a different port
    pause
)

echo.
echo ========================================
echo Starting Flask Server...
echo ========================================
echo Server will be available at:
echo   - http://localhost:5000
echo   - http://127.0.0.1:5000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python app.py

pause
