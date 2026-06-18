@echo off
chcp 65001 >nul
cd /d "%~dp0"

REM 使用 pythonw.exe 启动，不显示命令行窗口
start "" pythonw.exe enhanced_main.py 2>nul
if errorlevel 1 (
    start "" pythonw.exe main.py 2>nul
)
