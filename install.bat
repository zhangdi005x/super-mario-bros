@echo off
chcp 65001 >nul
echo ========================================
echo   Super Mario Bros - 安装桌面快捷方式
echo ========================================
echo.

REM 检查 pythonw.exe 是否可用
where pythonw.exe >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未找到 pythonw.exe，请确保已安装 Python 并添加到 PATH 环境变量。
    echo.
    pause
    exit /b 1
)

REM 运行 VBS 脚本创建快捷方式
cscript //nologo "%~dp0create_shortcut.vbs"
if %errorlevel% neq 0 (
    echo.
    echo [错误] 创建快捷方式失败！
    pause
    exit /b 1
)

echo.
echo 安装完成！你现在可以双击桌面上的 "Super Mario Bros" 图标启动游戏。
echo.
pause
