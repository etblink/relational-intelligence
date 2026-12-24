@echo off
setlocal
cd /d "%~dp0"
if not exist trials.json (
  echo Extract the entire ZIP first.
  pause
  exit /b 1
)
where py >nul 2>nul
if errorlevel 1 (
  python pilot.py
) else (
  py -3 pilot.py
)
if errorlevel 1 (
  echo Run not complete. Check the message above.
  pause
  exit /b 1
)
echo Finished. Look inside RI-LM-002-output for RI-LM-002-review.zip.
pause
