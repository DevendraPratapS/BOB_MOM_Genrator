@echo off
REM Windows batch script to run MoM Generator

echo ========================================
echo MoM Generator - Startup Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.9 or higher
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH
    echo Please install Node.js 18 or higher
    pause
    exit /b 1
)

echo [1/5] Checking environment...

REM Check if .env exists
if not exist "backend\.env" (
    echo WARNING: backend\.env file not found
    echo Creating from .env.example...
    copy .env.example backend\.env
    echo.
    echo IMPORTANT: Please edit backend\.env and add your OPENAI_API_KEY
    echo Press any key to open .env file in notepad...
    pause
    notepad backend\.env
)

echo [2/5] Setting up backend...

REM Check if virtual environment exists
if not exist "backend\venv" (
    echo Creating Python virtual environment...
    cd backend
    python -m venv venv
    cd ..
)

REM Activate virtual environment and install dependencies
echo Installing backend dependencies...
cd backend
call venv\Scripts\activate
pip install -r requirements.txt >nul 2>&1
cd ..

echo [3/5] Setting up frontend...

REM Check if node_modules exists
if not exist "frontend\node_modules" (
    echo Installing frontend dependencies...
    cd frontend
    call npm install
    cd ..
)

echo [4/5] Starting services...
echo.

REM Start backend in new window
echo Starting backend server on http://localhost:8000
start "MoM Generator - Backend" cmd /k "cd backend && venv\Scripts\activate && python main.py"

REM Wait a bit for backend to start
timeout /t 3 /nobreak >nul

REM Start frontend in new window
echo Starting frontend server on http://localhost:3000
start "MoM Generator - Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo [5/5] Services started!
echo.
echo ========================================
echo Backend:  http://localhost:8000
echo Frontend: http://localhost:3000
echo API Docs: http://localhost:8000/docs
echo ========================================
echo.
echo Press any key to open the application in your browser...
pause >nul

REM Open browser
start http://localhost:3000

echo.
echo Application is running!
echo Close the terminal windows to stop the servers.
echo.
pause

@REM Made with Bob
