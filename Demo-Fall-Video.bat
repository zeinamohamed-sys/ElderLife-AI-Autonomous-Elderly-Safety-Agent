@echo off
title ElderLife-AI Full Demo (Video Mode)
cd /d "%~dp0"

echo [1/4] Starting Docker containers (Backend, Frontend, Database)...
docker compose up -d

echo [2/4] Waiting for Backend API to be ready...
timeout /t 5 /nobreak >nul
docker compose exec -T backend python -c "from app.db.database import SessionLocal; from app.db.models import Elderly; from app.api.demo import seed; db = SessionLocal(); print('Database ready!' if db.query(Elderly).first() else seed(db=db, lang='en')); db.close()"

echo [3/4] Opening Dashboard in Browser...
start http://localhost:5173

echo [4/4] Running Fall Detection on Recorded Video...
for %%F in (*.mp4) do (
    echo Loaded Video: %%F
    .venv\Scripts\python.exe computer_vision\monitor.py --elderly-id 1 --source "%%F" --device-key dev-key-1234567890 --show
    goto :done
)
echo [ERROR] No .mp4 video file found in the project folder!
:done
pause
