#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
跨平台字体转换器测试脚本
测试在不同平台上的兼容性
"""

import os
import sys
import platform
import subprocess
from pathlib import Path

def print_banner():
    """打印横幅"""
    print("=" * 60)
    print("🧪 跨平台字体转换器测试")
    print("=" * 60)

def get_platform_info():
    """获取平台信息"""
    system = platform.system()
    release = platform.release()
    machine = platform.machine()
    python_version = sys.version
    
    print(f"🖥️  操作系统: {system} {release}")
    print(f"🏗️  架构: {machine}")
    print(f"🐍 Python版本: {python_version.split()[0]}")
    print(f"📁 当前目录: {os.getcwd()}")
    print("-" * 40)
    
    return system, release, machine

def test_python_environment():
    """测试Python环境"""
    print("🐍 测试Python环境...")
    
    # 检查Python版本
    if sys.version_info < (3, 6):
        print("❌ Python版本过低，需要3.6+")
        return False
    
    print("✅ Python版本检查通过")
    
    # 检查虚拟环境
    venv_dir = Path("font_converter_env")
    if venv_dir.exists():
        print("✅ 虚拟环境存在")
        
        # 检查激活脚本
        if platform.system() == "Windows":
            activate_script = venv_dir / "Scripts" / "activate.bat"
        else:
            activate_script = venv_dir / "bin" / "activate"
        
        if activate_script.exists():
            print("✅ 激活脚本存在")
        else:
            print("❌ 激活脚本不存在")
            return False
    else:
        print("⚠️  虚拟环境不存在")
        return False
    
    return True

def test_dependencies():
    """测试依赖"""
    print("\n📦 测试Python依赖...")
    
    try:
        import fontTools
        print("✅ fonttools已安装")
    except ImportError:
        print("❌ fonttools未安装")
        return False
    
    return True

def test_woff2_tools():
    """测试WOFF2工具"""
    print("\n🔧 测试WOFF2工具...")
    
    system = platform.system()
    tools_found = []
    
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
                    tools_found.append(tool)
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
                    tools_found.append(tool)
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
                    tools_found.append(tool)
            except:
                continue
    
    if tools_found:
        print(f"✅ 找到WOFF2工具: {', '.join(tools_found)}")
        return True
    else:
        print("❌ 未找到WOFF2工具")
        return False

def test_scripts():
    """测试脚本文件"""
    print("\n📝 测试脚本文件...")
    
    required_files = [
        "font_converter.py",
        "start_converter.py",
        "requirements.txt",
    ]
    
    system = platform.system()
    if system == "Windows":
        required_files.append("start_converter.bat")
    else:
        required_files.append("start_converter.sh")
    
    missing_files = []
    for file in required_files:
        if Path(file).exists():
            print(f"✅ {file}")
        else:
            print(f"❌ {file}")
            missing_files.append(file)
    
    if missing_files:
        print(f"⚠️  缺少文件: {', '.join(missing_files)}")
        return False
    
    return True

def test_font_converter():
    """测试字体转换器"""
    print("\n🚀 测试字体转换器...")
    
    try:
        # 测试帮助信息
        result = subprocess.run(
            [sys.executable, "font_converter.py", "-h"],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            print("✅ 字体转换器运行正常")
            return True
        else:
            print(f"❌ 字体转换器运行失败: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("❌ 字体转换器运行超时")
        return False
    except Exception as e:
        print(f"❌ 字体转换器测试异常: {e}")
        return False

def test_launch_scripts():
    """测试启动脚本"""
    print("\n🎯 测试启动脚本...")
    
    system = platform.system()
    
    if system == "Windows":
        # 测试批处理文件
        if Path("start_converter.bat").exists():
            print("✅ Windows批处理文件存在")
            return True
        else:
            print("❌ Windows批处理文件不存在")
            return False
    else:
        # 测试Shell脚本
        if Path("start_converter.sh").exists():
            print("✅ Unix Shell脚本存在")
            # 检查执行权限
            if os.access("start_converter.sh", os.X_OK):
                print("✅ Shell脚本有执行权限")
                return True
            else:
                print("❌ Shell脚本缺少执行权限")
                return False
        else:
            print("❌ Unix Shell脚本不存在")
            return False

def run_platform_tests():
    """运行平台特定测试"""
    print("\n🔍 运行平台特定测试...")
    
    system = platform.system()
    
    if system == "Windows":
        print("🪟 Windows平台测试:")
        # 测试编码支持
        try:
            "🚀".encode('cp65001')
            print("✅ UTF-8编码支持")
        except:
            print("❌ UTF-8编码不支持")
            
    elif system == "Darwin":
        print("🍎 macOS平台测试:")
        # 测试Homebrew
        try:
            result = subprocess.run(["brew", "--version"], capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                print("✅ Homebrew可用")
            else:
                print("❌ Homebrew不可用")
        except:
            print("❌ Homebrew不可用")
            
    else:  # Linux
        print("🐧 Linux平台测试:")
        # 测试包管理器
        package_managers = ["apt-get", "yum", "dnf", "pacman"]
        for pm in package_managers:
            try:
                result = subprocess.run([pm, "--version"], capture_output=True, text=True, timeout=5)
                if result.returncode == 0:
                    print(f"✅ {pm}可用")
                    break
            except:
                continue
        else:
            print("❌ 未找到可用的包管理器")

def main():
    """主测试函数"""
    print_banner()
    
    # 获取平台信息
    system, release, machine = get_platform_info()
    
    # 运行测试
    tests = [
        ("Python环境", test_python_environment),
        ("Python依赖", test_dependencies),
        ("WOFF2工具", test_woff2_tools),
        ("脚本文件", test_scripts),
        ("字体转换器", test_font_converter),
        ("启动脚本", test_launch_scripts),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {test_name}测试异常: {e}")
    
    # 运行平台特定测试
    run_platform_tests()
    
    # 输出测试结果
    print("\n" + "=" * 60)
    print("📊 测试结果汇总:")
    print(f"✅ 通过: {passed}/{total}")
    print(f"❌ 失败: {total - passed}/{total}")
    print("=" * 60)
    
    if passed == total:
        print("\n🎉 所有测试通过！字体转换器可以正常使用。")
        print("\n📖 使用方法:")
        if system == "Windows":
            print("   start_converter.bat <输入路径>")
            print("   或")
            print("   python start_converter.py <输入路径>")
        else:
            print("   ./start_converter.sh <输入路径>")
            print("   或")
            print("   python start_converter.py <输入路径>")
    else:
        print(f"\n⚠️  有 {total - passed} 个测试失败，请检查配置。")
        
        if system == "Windows":
            print("\n💡 Windows用户建议:")
            print("   1. 确保Python已添加到PATH")
            print("   2. 以管理员身份运行命令提示符")
            print("   3. 运行: python install.py")
        elif system == "Darwin":
            print("\n💡 macOS用户建议:")
            print("   1. 安装Homebrew: /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"")
            print("   2. 安装WOFF2: brew install woff2")
            print("   3. 运行: python install.py")
        else:
            print("\n💡 Linux用户建议:")
            print("   1. 使用包管理器安装WOFF2")
            print("   2. 确保有sudo权限")
            print("   3. 运行: python install.py")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n用户中断测试")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
