"""
Super Mario Bros 无窗口启动器
双击此文件启动游戏，不会显示命令行窗口
"""
import subprocess
import sys
import os

def main():
    """启动游戏主函数"""
    # 切换到脚本所在目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    # 获取Python解释器路径
    python_exe = sys.executable

    # 如果是pythonw.exe，需要找到python.exe
    if 'pythonw.exe' in python_exe.lower():
        python_exe = python_exe.replace('pythonw.exe', 'python.exe')

    # 启动游戏（不显示控制台窗口）
    try:
        # 优先尝试增强版
        if os.path.exists('enhanced_main.py'):
            subprocess.Popen(
                [python_exe, 'enhanced_main.py'],
                creationflags=subprocess.CREATE_NO_WINDOW,
                cwd=script_dir
            )
        # 回退到标准版
        elif os.path.exists('main.py'):
            subprocess.Popen(
                [python_exe, 'main.py'],
                creationflags=subprocess.CREATE_NO_WINDOW,
                cwd=script_dir
            )
        else:
            # 如果找不到游戏文件，显示错误对话框
            import tkinter as tk
            from tkinter import messagebox
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("错误", "找不到游戏文件！\n请确保 enhanced_main.py 或 main.py 存在。")
            root.destroy()
    except Exception as e:
        # 显示错误对话框
        try:
            import tkinter as tk
            from tkinter import messagebox
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("启动失败", f"游戏启动失败：{str(e)}")
            root.destroy()
        except:
            pass

if __name__ == '__main__':
    main()
