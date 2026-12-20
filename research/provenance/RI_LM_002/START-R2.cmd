@echo off
setlocal
cd /d "%~dp0"
if not exist "study\run_r2.py" (
  echo Extract the entire RI-LM-002-R2 ZIP to a new folder first.
  pause
  exit /b 1
)
where py >nul 2>nul
if errorlevel 1 (
  python -E -s -B "study\run_r2.py"
) else (
  py -3 -E -s -B "study\run_r2.py"
)
if errorlevel 1 (
  echo R2 did not complete. Check the message above.
  pause
  exit /b 1
)
echo Finished. Keep private.jsonl on this computer.
pause
