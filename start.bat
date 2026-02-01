@echo off
echo ========================================
echo BURNOUT-X Quick Start Script
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python 3.10+
    pause
    exit /b 1
)

REM Check Node.js
node --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Node.js not found. Please install Node.js 18+
    pause
    exit /b 1
)

echo [1/6] Setting up backend...
cd backend

REM Create virtual environment
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate

REM Install dependencies
echo Installing Python dependencies...
pip install -r requirements.txt --quiet

REM Create .env if not exists
if not exist .env (
    echo Creating .env file...
    copy .env.example .env
    echo [WARNING] Please edit backend\.env with your configuration
)

REM Train model if not exists
if not exist models\burnout_model_v1.0.pkl (
    echo [2/6] Training ML model (this may take a few minutes)...
    python train_model.py
) else (
    echo [2/6] Model already exists, skipping training
)

echo [3/6] Starting backend server...
start "BURNOUT-X Backend" cmd /k "cd /d %CD% && venv\Scripts\activate && uvicorn app.main:app --reload --port 8000"

cd ..

echo [4/6] Setting up frontend...
cd frontend

REM Install dependencies
if not exist node_modules (
    echo Installing Node.js dependencies...
    call npm install
)

echo [5/6] Starting frontend server...
start "BURNOUT-X Frontend" cmd /k "cd /d %CD% && npm run dev"

cd ..

echo.
echo ========================================
echo [6/6] BURNOUT-X is starting!
echo ========================================
echo.
echo Backend:  http://localhost:8000
echo API Docs: http://localhost:8000/api/docs
echo Frontend: http://localhost:3000
echo.
echo Press Ctrl+C in each window to stop servers
echo ========================================
pause
