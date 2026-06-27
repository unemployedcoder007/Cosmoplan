@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul && (
  py start_orbit30_local_server.py
  goto :end
)
where python >nul 2>nul && (
  python start_orbit30_local_server.py
  goto :end
)
echo.
echo Python was not found on this computer.
echo Install Python from python.org, then run this file again.
pause
:end
