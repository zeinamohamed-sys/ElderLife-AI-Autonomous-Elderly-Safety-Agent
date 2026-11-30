@echo off
title ElderLife-AI Launcher
cd /d "%~dp0"

echo [1/4] Starting Docker containers (Backend, Frontend, Database)...
docker compose up -d

echo [2/4] Waiting for Backend API to be ready...
timeout /t 6 /nobreak >nul
docker compose exec -T backend python -c "from app.db.database import SessionLocal; from app.db.models import Elderly; from app.api.demo import seed; db = SessionLocal(); print('Database ready!' if db.query(Elderly).first() else seed(db=db, lang='en')); db.close()"

echo [3/4] Opening Dashboard & Report in Browser...
start http://localhost:5173
start "" "fall_detection\reports\showcase.html"

echo [4/4] Starting Live Camera Fall Detection (Press 'q' in camera window to quit)...
.venv\Scripts\python.exe computer_vision\monitor.py --elderly-id 1 --device-key dev-key-1234567890 --show
pause
