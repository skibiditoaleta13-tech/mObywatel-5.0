@echo off
cd /d "%~dp0"
python start_prototype.py
if errorlevel 1 pause
