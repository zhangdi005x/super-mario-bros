@echo off
chcp 65001 >nul
echo ========================================
echo    Super Mario Bros - 超级马里奥兄弟
echo ========================================
echo.
echo 操作说明:
echo   方向键/WASD    - 移动
echo   空格/W/上      - 跳跃
echo   Shift/R        - 跑步
echo   F11            - 切换全屏
echo   ESC            - 退出/退出全屏
echo   M              - 切换音乐
echo   F5             - 重新开始
echo.
echo 正在启动游戏...
echo.
python main.py
if errorlevel 1 (
    echo.
    echo 游戏出错了！请检查错误信息。
    pause
)
