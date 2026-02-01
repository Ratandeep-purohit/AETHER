#!/bin/bash

echo "========================================"
echo "BURNOUT-X Quick Start Script"
echo "========================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python not found. Please install Python 3.10+"
    exit 1
fi

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "[ERROR] Node.js not found. Please install Node.js 18+"
    exit 1
fi

echo "[1/6] Setting up backend..."
cd backend

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt --quiet

# Create .env if not exists
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "[WARNING] Please edit backend/.env with your configuration"
fi

# Train model if not exists
if [ ! -f "models/burnout_model_v1.0.pkl" ]; then
    echo "[2/6] Training ML model (this may take a few minutes)..."
    python train_model.py
else
    echo "[2/6] Model already exists, skipping training"
fi

echo "[3/6] Starting backend server..."
uvicorn app.main:app --reload --port 8000 &
BACKEND_PID=$!

cd ..

echo "[4/6] Setting up frontend..."
cd frontend

# Install dependencies
if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies..."
    npm install
fi

echo "[5/6] Starting frontend server..."
npm run dev &
FRONTEND_PID=$!

cd ..

echo ""
echo "========================================"
echo "[6/6] BURNOUT-X is running!"
echo "========================================"
echo ""
echo "Backend:  http://localhost:8000"
echo "API Docs: http://localhost:8000/api/docs"
echo "Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop all servers"
echo "========================================"

# Wait for Ctrl+C
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT
wait
