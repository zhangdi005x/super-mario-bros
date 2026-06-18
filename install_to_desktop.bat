@echo off
chcp 65001 >nul
echo.
echo ========================================
echo    Super Mario Bros - 安装到桌面
echo ========================================
echo.

cd /d "%~dp0"

echo 正在创建桌面快捷方式...

REM 使用 PowerShell 创建快捷方式到桌面
powershell -Command ^
    "$ws = New-Object -ComObject WScript.Shell; ^
     $desktop = [Environment]::GetFolderPath('Desktop'); ^
     $s = $ws.CreateShortcut($desktop + '\Super Mario Bros.lnk'); ^
     $s.TargetPath = 'pythonw.exe'; ^
     $s.Arguments = '\""%~dp0enhanced_main.py\"\"'; ^
     $s.WorkingDirectory = '%~dp0'; ^
     $s.IconLocation = 'shell32.dll,13'; ^
     $s.Description = 'Super Mario Bros'; ^
     $s.Save()"

if exist "%USERPROFILE%\Desktop\Super Mario Bros.lnk" (
    echo.
    echo ✅ 桌面快捷方式创建成功！
    echo.
    echo 位置: %USERPROFILE%\Desktop\Super Mario Bros.lnk
    echo.
    echo 现在可以双击桌面图标启动游戏了！
) else (
    echo.
    echo ❌ 创建失败，尝试备用方法...
    echo.

    REM 备用方法：复制启动器到桌面
    copy "%~dp0launch.pyw" "%USERPROFILE%\Desktop\Super Mario Bros.pyw" >nul 2>&1
    if exist "%USERPROFILE%\Desktop\Super Mario Bros.pyw" (
        echo ✅ 已将启动器复制到桌面！
        echo 位置: %USERPROFILE%\Desktop\Super Mario Bros.pyw
    ) else (
        echo ❌ 创建失败，请手动运行 launch.pyw
    )
)

echo.
pause
