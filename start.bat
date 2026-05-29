@echo off
chcp 65001 >nul 2>&1
title CyberWatch

echo.
echo  ==========================================
echo   CyberWatch - Start
echo  ==========================================
echo.

set "ROOT=%~dp0"

:: Check Python
echo  [1/5] Check Python ...
where python >nul 2>&1
if errorlevel 1 (
    echo  [ERROR] Python not found
    goto :fail
)
echo  [OK] Python found

:: Create venv if needed
echo  [2/5] Check venv ...
if not exist "%ROOT%backend\venv\Scripts\python.exe" (
    echo  [INFO] Creating venv ...
    python -m venv "%ROOT%backend\venv"
    if errorlevel 1 (
        echo  [ERROR] Failed to create venv
        goto :fail
    )
)
echo  [OK] venv ready

:: Install backend deps if needed
echo  [3/5] Check backend deps ...
if not exist "%ROOT%backend\.deps_ok" (
    echo  [INFO] Installing backend deps ...
    "%ROOT%backend\venv\Scripts\pip.exe" install -r "%ROOT%backend\requirements.txt" --prefer-binary
    if errorlevel 1 (
        echo  [ERROR] pip install failed
        goto :fail
    )
    echo ok > "%ROOT%backend\.deps_ok"
)
echo  [OK] Backend deps ready

:: Check Node.js
echo  [4/5] Check Node.js ...
where node >nul 2>&1
if errorlevel 1 (
    echo  [ERROR] Node.js not found
    goto :fail
)

:: Install frontend deps if needed
if not exist "%ROOT%frontend\node_modules" (
    echo  [INFO] Installing frontend deps ...
    pushd "%ROOT%frontend"
    call npm install
    popd
    if errorlevel 1 (
        echo  [ERROR] npm install failed
        goto :fail
    )
)
echo  [OK] Frontend ready

:: Start backend in new window
echo  [5/5] Starting services ...

start "CyberWatch-Backend" /D "%ROOT%backend" "%ROOT%backend\venv\Scripts\python.exe" main.py

:: Start frontend in new window
start "CyberWatch-Frontend" /D "%ROOT%frontend" cmd /k "npm run dev"

echo.
echo  ==========================================
echo   All services started!
echo.
echo   Backend API : http://localhost:8000
echo   API Docs    : http://localhost:8000/docs
echo   Frontend    : http://localhost:5173
echo.
echo   Close this window, services keep running
echo   Run stop.bat to stop all services
echo  ==========================================
echo.
pause
exit /b 0

:fail
echo.
echo  [FAILED] Startup aborted. See errors above.
pause
exit /b 1
