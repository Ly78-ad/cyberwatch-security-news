@echo off
chcp 65001 >nul 2>&1
title CyberWatch - Stop

echo.
echo  Stopping CyberWatch services ...

for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":8000" ^| findstr "LISTENING"') do (
    taskkill /F /PID %%a >nul 2>&1
)

for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":5173" ^| findstr "LISTENING"') do (
    taskkill /F /PID %%a >nul 2>&1
)

:: Clean up temp launch scripts
if exist "%~dp0_start_backend.bat" del "%~dp0_start_backend.bat"
if exist "%~dp0_start_frontend.bat" del "%~dp0_start_frontend.bat"

echo  [OK] All services stopped
timeout /t 2 /nobreak >nul
