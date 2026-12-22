@echo off
setlocal
pushd "%~dp0"
set PYTHONUTF8=1
python run_hr.py --notebook
if errorlevel 1 pause
popd
