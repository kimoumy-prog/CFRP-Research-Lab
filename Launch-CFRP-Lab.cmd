@echo off
setlocal
cd /d "%~dp0"
title CFRP Research Lab
echo Preparing local research laboratory. Keep this window open.
if not exist ".venv\Scripts\python.exe" goto setup
if not exist "web\dist\index.html" goto setup
".venv\Scripts\python.exe" -m src.launch_lab
if errorlevel 1 pause
exit /b
:setup
echo Local installation incomplete. See README.md for setup.
pause
exit /b 1
