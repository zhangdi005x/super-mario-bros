' 在当前目录创建 Super Mario Bros 快捷方式
Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

' 获取当前脚本所在目录
Dim scriptDir
scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)

' 创建快捷方式到当前目录
Set shortcut = WshShell.CreateShortcut(scriptDir & "\Super Mario Bros.lnk")
shortcut.TargetPath = "pythonw.exe"
shortcut.Arguments = """" & scriptDir & "\enhanced_main.py"""
shortcut.WorkingDirectory = scriptDir
shortcut.IconLocation = "shell32.dll,13"  ' 游戏手柄图标
shortcut.Description = "Super Mario Bros - 超级马里奥兄弟"
shortcut.Save

WScript.Echo "快捷方式创建成功！" & vbCrLf & vbCrLf & _
             "位置: " & scriptDir & "\Super Mario Bros.lnk"
