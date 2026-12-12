@echo off
chcp 65001 >nul
cd /d "%~dp0"
set "PY=python"
if exist "%~dp0..\.venv\Scripts\python.exe" set "PY=%~dp0..\.venv\Scripts\python.exe"
"%PY%" setup_scope.py || (pause & exit /b 1)
echo 브라우저에서 http://127.0.0.1:8765 를 여세요. 끄려면 이 창을 닫으세요.
"%PY%" work\serve_philadelphia_screening.py
