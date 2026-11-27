@echo off
title Credit Tracker Backend Engine
rem Run from this script's own folder, wherever it was copied or cloned to
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
  where python >nul 2>nul
  if errorlevel 1 (
    echo  [!] Python is not installed. Get Python 3.10+ from https://www.python.org/downloads/
    echo      and tick "Add python.exe to PATH" during setup, then run this file again.
    pause
    exit /b 1
  )
  echo First run: creating a private Python environment and installing packages...
  python -m venv .venv || ( echo [!] Could not create the environment. & pause & exit /b 1 )
  ".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -q -r requirements.txt || ( echo [!] Package install failed - check your internet connection. & pause & exit /b 1 )
)

echo Starting the Production Tracker System...
echo Please wait, loading backend and opening your browser. The connection with Excel is active as long as this window is open!
".venv\Scripts\python.exe" app.py
pause
