@echo off
echo ========================================
echo Petzy Backend Setup Script
echo ========================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo [1/5] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)
echo ✓ Virtual environment created
echo.

echo [2/5] Activating virtual environment...
call venv\Scripts\activate
echo ✓ Virtual environment activated
echo.

echo [3/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo ✓ Dependencies installed
echo.

echo [4/5] Creating .env file...
if not exist ".env" (
    copy .env.example .env
    echo ✓ .env file created
) else (
    echo ✓ .env file already exists
)
echo.

echo [5/5] Checking MongoDB connection...
echo Make sure MongoDB is running before proceeding!
echo.
choice /C YN /M "Is MongoDB running"
if errorlevel 2 (
    echo.
    echo Please start MongoDB and run this script again
    echo Or run: python seed_data.py manually after starting MongoDB
    pause
    exit /b 0
)

echo.
echo Seeding database with sample data...
python seed_data.py
if errorlevel 1 (
    echo WARNING: Database seeding failed
    echo Make sure MongoDB is running and try again
) else (
    echo ✓ Database seeded successfully
)
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the server, run: start.bat
echo Or manually: python app.py
echo.
echo Test credentials:
echo   Admin: admin@petzy.com / 12345
echo   User:  sneha@gmail.com / password123
echo.
pause
