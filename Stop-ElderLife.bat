@echo off
title Stopping ElderLife-AI...
cd /d "%~dp0"
taskkill /IM "python.exe" /F >nul 2>&1
docker compose stop
taskkill /IM "Docker Desktop.exe" /F >nul 2>&1
wsl --shutdown
echo All ElderLife-AI services stopped cleanly!
timeout /t 3 /nobreak >nul
