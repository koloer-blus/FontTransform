#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
跨平台字体转换器安装脚本
自动检测平台并安装所需依赖
"""

import os
import sys
import platform
import subprocess
from pathlib import Path

def get_platform_info():
    """获取平台信息"""
    system = platform.system()
    machine = platform.machine()
    return system, machine

def print_banner():
    """打印横幅"""
    print("=" * 60)
    print("🚀 跨平台字体转换器安装程序")
    print("支持 Windows, macOS, Linux")
    print("=" * 60)

def check_python():
    """检查Python环境"""
    print("🐍 检查Python环境...")
    print(f"   Python版本: {sys.version}")
    print(f"   操作系统: {platform.system()} {platform.release()}")
    print(f"   架构: {platform.machine()}")
    
    if sys.version_info < (3, 6):
        print("❌ 错误: 需要Python 3.6或更高版本")
        return False
    
    print("✅ Python环境检查通过")
    return True

def create_virtual_env():
    """创建虚拟环境"""
    print("\n🔧 创建虚拟环境...")
    
    venv_dir = Path("font_converter_env")
    if venv_dir.exists():
        print("✅ 虚拟环境已存在")
        return True
    
    try:
        subprocess.check_call([sys.executable, "-m", "venv", str(venv_dir)])
        print("✅ 虚拟环境创建成功")
        return True
    except subprocess.CalledProcessError:
        print("❌ 虚拟环境创建失败")
        return False

def get_activate_script():
    """获取激活脚本路径"""
    system = platform.system()
    venv_dir = Path("font_converter_env")
    
    if system == "Windows":
        return venv_dir / "Scripts" / "activate.bat"
    else:
        return venv_dir / "bin" / "activate"

def install_dependencies():
    """安装依赖"""
    print("\n📦 安装Python依赖...")
    
    system = platform.system()
    venv_dir = Path("font_converter_env")
    
    if system == "Windows":
        pip_path = venv_dir / "Scripts" / "pip.exe"
        python_path = venv_dir / "Scripts" / "python.exe"
    else:
        pip_path = venv_dir / "bin" / "pip"
        python_path = venv_dir / "bin" / "python"
    
    if not pip_path.exists():
        print("❌ 错误: 虚拟环境未正确创建")
        return False
    
    try:
        # 升级pip
        subprocess.check_call([str(pip_path), "install", "--upgrade", "pip"])
        
        # 安装依赖
        subprocess.check_call([str(pip_path), "install", "-r", "requirements.txt"])
        
        print("✅ Python依赖安装成功")
        return True
    except subprocess.CalledProcessError:
        print("❌ Python依赖安装失败")
        return False

def install_woff2_tools():
    """安装WOFF2工具"""
    print("\n🔧 安装WOFF2工具...")
    
    system = platform.system()
    
    if system == "Windows":
        print("💡 Windows用户请手动安装WOFF2工具:")
        print("   方法1: 使用Chocolatey")
        print("     choco install woff2")
        print("   方法2: 使用Scoop")
        print("     scoop install woff2")
        print("   方法3: 手动下载")
        print("     https://github.com/google/woff2/releases")
        print("     解压到系统PATH目录")
        
    elif system == "Darwin":  # macOS
        print("🍎 macOS用户使用Homebrew安装:")
        try:
            subprocess.check_call(["brew", "install", "woff2"])
            print("✅ WOFF2安装成功")
        except subprocess.CalledProcessError:
            print("❌ Homebrew安装失败")
            print("   请手动运行: brew install woff2")
            
    else:  # Linux
        print("🐧 Linux用户使用包管理器安装:")
        try:
            # 检测包管理器
            if subprocess.run(["apt-get", "--version"], capture_output=True).returncode == 0:
                subprocess.check_call(["sudo", "apt-get", "install", "-y", "woff2"])
            elif subprocess.run(["yum", "--version"], capture_output=True).returncode == 0:
                subprocess.check_call(["sudo", "yum", "install", "-y", "woff2"])
            elif subprocess.run(["dnf", "--version"], capture_output=True).returncode == 0:
                subprocess.check_call(["sudo", "dnf", "install", "-y", "woff2"])
            elif subprocess.run(["pacman", "--version"], capture_output=True).returncode == 0:
                subprocess.check_call(["sudo", "pacman", "-S", "woff2"])
            else:
                print("❌ 未找到支持的包管理器")
                return False
            print("✅ WOFF2安装成功")
        except subprocess.CalledProcessError:
            print("❌ 包管理器安装失败")
            return False
    
    return True

def create_launch_scripts():
    """创建启动脚本"""
    print("\n📝 创建启动脚本...")
    
    system = platform.system()
    
    if system == "Windows":
        # Windows批处理文件
        bat_content = '''@echo off
chcp 65001 >nul
title 字体转换器

echo 🚀 字体转换器启动中...
call font_converter_env\\Scripts\\activate.bat
python font_converter.py %*
pause
'''
        with open("run_converter.bat", "w", encoding="utf-8") as f:
            f.write(bat_content)
        print("✅ 创建 run_converter.bat")
        
    else:
        # Unix系统Shell脚本
        sh_content = '''#!/bin/bash
echo "🚀 字体转换器启动中..."
source font_converter_env/bin/activate
python font_converter.py "$@"
'''
        with open("run_converter.sh", "w", encoding="utf-8") as f:
            f.write(sh_content)
        
        # 设置执行权限
        os.chmod("run_converter.sh", 0o755)
        print("✅ 创建 run_converter.sh")

def show_usage():
    """显示使用方法"""
    print("\n🎉 安装完成！")
    print("\n📖 使用方法:")
    
    system = platform.system()
    if system == "Windows":
        print("   run_converter.bat <输入路径> [选项]")
        print("   或")
        print("   python start_converter.py <输入路径> [选项]")
    else:
        print("   ./run_converter.sh <输入路径> [选项]")
        print("   或")
        print("   python start_converter.py <输入路径> [选项]")
    
    print("\n🔧 选项:")
    print("   -o <输出目录>    指定输出目录")
    print("   -t <线程数>      指定工作线程数")
    print("   -v               显示详细日志")
    print("\n📝 示例:")
    print("   转换目录中的所有字体:")
    if system == "Windows":
        print("   run_converter.bat .\\fonts\\")
    else:
        print("   ./run_converter.sh ./fonts/")

def main():
    """主函数"""
    print_banner()
    
    # 检查Python环境
    if not check_python():
        return 1
    
    # 创建虚拟环境
    if not create_virtual_env():
        return 1
    
    # 安装依赖
    if not install_dependencies():
        return 1
    
    # 安装WOFF2工具
    install_woff2_tools()
    
    # 创建启动脚本
    create_launch_scripts()
    
    # 显示使用方法
    show_usage()
    
    return 0

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\n用户中断安装")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n安装过程中发生错误: {e}")
        sys.exit(1)
