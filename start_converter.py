#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
跨平台字体转换器启动脚本
支持Windows、macOS、Linux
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

def check_python():
    """检查Python环境"""
    print(f"🐍 Python版本: {sys.version}")
    print(f"🖥️  操作系统: {platform.system()} {platform.release()}")
    print(f"🏗️  架构: {platform.machine()}")
    print("=" * 50)

def check_dependencies():
    """检查依赖"""
    print("📦 检查依赖...")
    
    try:
        import fontTools
        print("✅ fonttools已安装")
    except ImportError:
        print("❌ fonttools未安装，正在安装...")
        install_dependency("fonttools")
    
    print("✅ 依赖检查完成\n")

def install_dependency(package):
    """安装依赖包"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ {package}安装成功")
    except subprocess.CalledProcessError:
        print(f"❌ {package}安装失败")
        return False
    return True

def find_woff2_tools():
    """查找WOFF2工具"""
    system = platform.system()
    tools = []
    
    if system == "Windows":
        # Windows平台
        windows_tools = [
            "woff2_compress.exe",
            "woff2_compress",
        ]
        for tool in windows_tools:
            try:
                result = subprocess.run(
                    ["where", tool], 
                    capture_output=True, 
                    text=True, 
                    timeout=5
                )
                if result.returncode == 0:
                    tools.append(tool)
            except:
                continue
                
    elif system == "Darwin":  # macOS
        # macOS平台
        mac_tools = [
            "woff2_compress",
            "/usr/local/bin/woff2_compress",
            "/opt/homebrew/bin/woff2_compress",
        ]
        for tool in mac_tools:
            try:
                result = subprocess.run(
                    ["which", tool], 
                    capture_output=True, 
                    text=True, 
                    timeout=5
                )
                if result.returncode == 0:
                    tools.append(tool)
            except:
                continue
                
    else:  # Linux
        # Linux平台
        linux_tools = [
            "woff2_compress",
            "/usr/bin/woff2_compress",
            "/usr/local/bin/woff2_compress",
        ]
        for tool in linux_tools:
            try:
                result = subprocess.run(
                    ["which", tool], 
                    capture_output=True, 
                    text=True, 
                    timeout=5
                )
                if result.returncode == 0:
                    tools.append(tool)
            except:
                continue
    
    return tools

def install_woff2():
    """安装WOFF2工具"""
    system = platform.system()
    print(f"🔧 检测到{system}系统，尝试安装WOFF2工具...")
    
    if system == "Windows":
        print("💡 Windows用户请手动安装WOFF2工具:")
        print("   1. 下载: https://github.com/google/woff2/releases")
        print("   2. 解压到系统PATH目录")
        print("   3. 或使用Chocolatey: choco install woff2")
        print("   4. 或使用Scoop: scoop install woff2")
        
    elif system == "Darwin":  # macOS
        print("🍎 macOS用户使用Homebrew安装:")
        try:
            subprocess.check_call(["brew", "install", "woff2"])
            print("✅ WOFF2安装成功")
        except subprocess.CalledProcessError:
            print("❌ Homebrew安装失败，请手动安装")
            print("   手动安装: brew install woff2")
            
    else:  # Linux
        print("🐧 Linux用户使用包管理器安装:")
        try:
            # 尝试不同的包管理器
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
            print("❌ 包管理器安装失败，请手动安装")
            return False
    
    return True

def show_usage():
    """显示使用方法"""
    print("📖 使用方法:")
    print("   python start_converter.py <输入路径> [选项]")
    print("")
    print("🔧 选项:")
    print("   -o <输出目录>    指定输出目录")
    print("   -t <线程数>      指定工作线程数")
    print("   -v               显示详细日志")
    print("")
    print("📝 示例:")
    print("   python start_converter.py ./fonts/              # 转换当前目录下的fonts文件夹")
    print("   python start_converter.py ./fonts/ -o ./output/ # 指定输出目录")
    print("   python start_converter.py ./fonts/ -t 8         # 使用8个线程")
    print("")

def main():
    """主函数"""
    print("🚀 跨平台字体转换器启动中...")
    print("=" * 50)
    
    # 检查Python环境
    check_python()
    
    # 检查依赖
    check_dependencies()
    
    # 检查WOFF2工具
    woff2_tools = find_woff2_tools()
    if woff2_tools:
        print(f"✅ 找到WOFF2工具: {', '.join(woff2_tools)}")
    else:
        print("⚠️  未找到WOFF2工具")
        install_woff2()
        # 重新检查
        woff2_tools = find_woff2_tools()
        if woff2_tools:
            print(f"✅ 安装后找到WOFF2工具: {', '.join(woff2_tools)}")
        else:
            print("⚠️  仍无法找到WOFF2工具，将使用备用转换方法")
    
    print("✅ 环境准备完成")
    print("")
    
    # 显示使用说明
    show_usage()
    
    # 检查参数
    if len(sys.argv) < 2:
        print("请提供输入路径，或使用 -h 查看帮助")
        return
    
    # 检查主脚本是否存在
    script_dir = Path(__file__).parent
    main_script = script_dir / "font_converter.py"
    
    if not main_script.exists():
        print(f"❌ 错误: 找不到主脚本 {main_script}")
        return
    
    # 运行转换器
    print("🚀 启动字体转换器...")
    try:
        # 构建命令
        cmd = [sys.executable, str(main_script)] + sys.argv[1:]
        subprocess.run(cmd)
    except KeyboardInterrupt:
        print("\n用户中断")
    except Exception as e:
        print(f"运行失败: {e}")

if __name__ == "__main__":
    main()
