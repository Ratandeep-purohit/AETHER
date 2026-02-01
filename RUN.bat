@echo off
setlocal
echo.
echo ========================================
echo   BURNOUT-X - Simple Startup
echo ========================================
echo.

echo [Step 1/4] Checking environment configurations...
cd backend
if exist .env goto env_exists
echo Creating .env file...
(
echo SECRET_KEY=dev-secret-key-change-in-production
echo DATABASE_URL=sqlite:///./burnout.db
echo CORS_ORIGINS=http://localhost:3000,http://localhost:5173
echo MODEL_PATH=./models/burnout_model_v1.0.pkl
echo SCALER_PATH=./models/scaler_v1.0.pkl
) > .env
echo Created .env file.
goto :train_model

:env_exists
echo .env file already exists.

:train_model
echo.
echo [Step 2/4] Training ML model...
if exist models\burnout_model_v1.0.pkl goto model_exists
echo Training model now...
python train_model.py
goto :start_backend

:model_exists
echo Model already trained.

:start_backend
echo.
echo [Step 3/4] Starting backend server...
echo Backend URL: http://localhost:8000
echo Docs URL:    http://localhost:8000/api/docs
echo.
start "BURNOUT-X Backend" cmd /k "python -m uvicorn app.main:app --reload --port 8000"

echo Waiting for backend to initialize...
timeout /t 5 /nobreak > nul

cd ..\frontend
echo.
echo [Step 4/4] Starting frontend...
echo Frontend URL: http://localhost:3000
echo.

if exist node_modules goto start_frontend
echo Installing frontend dependencies...
call npm install

:start_frontend
start "BURNOUT-X Frontend" cmd /k "npm run dev"

echo.
echo ========================================
echo   BURNOUT-X is live!
echo ========================================
echo backend:  http://localhost:8000
echo frontend: http://localhost:3000
echo.
