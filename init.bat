@echo off
setlocal

rem 设置字符编码为 utf-8
set PYTHONIOENCODING=utf-8

rem 安装依赖
pip install psutil
pip install Pillow
pip install pyyaml
pip install pyautogui
pip install conf

rem 暂停，以便查看输出
pause

endlocal
