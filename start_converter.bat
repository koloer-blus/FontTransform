@echo off
chcp 65001 >nul
title 字体转换器 - Windows版本

echo 🚀 字体转换器启动中...
echo ================================

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 错误: 未找到Python，请先安装Python
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM 检查虚拟环境是否存在
if exist "font_converter_env\Scripts\activate.bat" (
    echo ✅ 虚拟环境已存在
    call font_converter_env\Scripts\activate.bat
) else (
    echo ⚠️  虚拟环境不存在，正在创建...
    python -m venv font_converter_env
    call font_converter_env\Scripts\activate.bat
    
    echo 📦 安装依赖...
    pip install -r requirements.txt
)

REM 检查依赖是否安装
echo 📦 检查依赖...
python -c "import fontTools" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  警告: fonttools未安装，正在安装...
    pip install -r requirements.txt
)

echo ✅ 环境准备完成
echo.

REM 显示使用说明
echo 📖 使用方法:
echo    %0 ^<输入路径^> [选项]
echo.
echo 🔧 选项:
echo    -o ^<输出目录^>    指定输出目录
echo    -t ^<线程数^>      指定工作线程数
echo    -v               显示详细日志
echo.
echo 📝 示例:
echo    %0 .\fonts\              # 转换当前目录下的fonts文件夹
echo    %0 .\fonts\ -o .\output\ # 指定输出目录
echo    %0 .\fonts\ -t 8         # 使用8个线程
echo.

REM 如果没有参数，显示帮助
if "%~1"=="" (
    echo 请提供输入路径，或使用 -h 查看帮助
    pause
    exit /b 1
)

REM 运行转换器
echo 🚀 启动字体转换器...
python font_converter.py %*

pause
