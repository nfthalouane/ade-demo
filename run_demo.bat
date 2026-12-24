@echo off
chcp 65001 >nul
cd /d "%~dp0"
set "PY=py -3"
%PY% --version >nul 2>&1 || set "PY=python"
%PY% --version >nul 2>&1 || (echo Python 3.11 or newer is required: https://www.python.org/downloads/ & pause & exit /b 1)
if not exist ".venv\Scripts\python.exe" %PY% -m venv .venv
if not exist ".venv\installed.ok" (
  echo First run: installing libraries. Internet is needed only this time...
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt || (echo Installation failed. & pause & exit /b 1)
  echo ok> ".venv\installed.ok"
)
set ADE_DEMO=1
".venv\Scripts\python.exe" -m streamlit run app.py --server.address 127.0.0.1
pause
