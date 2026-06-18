@echo off
chcp 65001 >nul
echo ========================================
echo    Super Mario Bros - 增强版
echo ========================================
echo.
echo 操作说明:
echo   方向键/WASD    - 移动
echo   空格/W/上      - 跳跃
echo   Shift/R        - 跑步
echo   P              - 暂停
echo   F11            - 切换全屏
echo   ESC            - 退出/退出全屏
echo   M              - 切换音乐
echo   F5             - 重新开始
echo.
echo 新功能:
echo   - 标题画面动画
echo   - 选关界面
echo   - 暂停功能
echo   - 存档系统
echo   - 分数飘字
echo   - 粒子效果
echo.
echo 正在启动游戏...
echo.
python enhanced_main.py
if errorlevel 1 (
    echo.
    echo 游戏出错了！尝试启动普通版...
    python main.py
)
pause
