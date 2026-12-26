@echo off
title AI Chatbot
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo First run: creating the Python environment...
    python -m venv .venv
    if errorlevel 1 goto nopython
)

".venv\Scripts\python.exe" -c "import streamlit, dotenv; from google import genai" >nul 2>&1
if errorlevel 1 (
    echo Installing packages, this can take a few minutes...
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt
    if errorlevel 1 goto failed
)

echo Starting the chatbot. Keep this window open while you use it.
".venv\Scripts\python.exe" -m streamlit run app.py --server.showEmailPrompt=false
if errorlevel 1 goto failed
exit /b 0

:nopython
echo Python was not found. Install it from https://www.python.org and tick "Add Python to PATH".
pause
exit /b 1

:failed
echo Something went wrong. See the message above.
pause
exit /b 1
