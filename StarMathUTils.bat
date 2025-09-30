@echo off
cd %~dp0src
call ..\.venv\Scripts\activate  # 激活虚拟环境
python mian.py
pause
