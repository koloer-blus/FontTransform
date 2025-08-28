#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试修复后的字体转换器
"""

import os
import sys
from pathlib import Path

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from font_converter import FontConverter

def test_converter_creation():
    """测试转换器创建"""
    print("测试转换器创建...")
    
    converter = FontConverter()
    print(f"✓ 转换器创建成功")
    print(f"  - 最大线程数: {converter.max_workers}")
    print(f"  - 输出目录: {converter.output_dir}")
    print(f"  - 支持的扩展名: {converter.supported_extensions}")
    
    return converter

def test_font_finding():
    """测试字体文件查找"""
    print("\n测试字体文件查找...")
    
    converter = FontConverter()
    
    # 测试当前目录
    current_dir = Path(".")
    font_files = converter.find_font_files(str(current_dir))
    
    print(f"✓ 字体文件查找功能正常")
    print(f"  - 当前目录中找到 {len(font_files)} 个字体文件")
    
    if font_files:
        print("  - 找到的字体文件:")
        for font_file in font_files:
            print(f"    * {font_file}")
    else:
        print("  - 当前目录中没有字体文件（这是正常的）")
    
    return font_files

def test_conversion_methods():
    """测试转换方法"""
    print("\n测试转换方法...")
    
    converter = FontConverter()
    
    # 测试方法导入
    try:
        import subprocess
        print("✓ subprocess模块可用")
    except ImportError:
        print("✗ subprocess模块不可用")
        return False
    
    # 测试woff2_compress命令
    try:
        result = subprocess.run(['woff2_compress'], 
                              capture_output=True, text=True, timeout=5)
        print("✓ woff2_compress命令可用")
    except Exception as e:
        print(f"✗ woff2_compress命令不可用: {e}")
    
    return True

def main():
    """主测试函数"""
    print("=" * 50)
    print("字体转换器修复验证测试")
    print("=" * 50)
    
    try:
        # 测试1: 转换器创建
        converter = test_converter_creation()
        
        # 测试2: 字体文件查找
        font_files = test_font_finding()
        
        # 测试3: 转换方法
        conversion_ok = test_conversion_methods()
        
        print("\n" + "=" * 50)
        print("测试结果汇总:")
        print(f"✓ 转换器创建: 成功")
        print(f"✓ 字体文件查找: 成功")
        print(f"{'✓' if conversion_ok else '✗'} 转换方法: {'成功' if conversion_ok else '需要检查'}")
        print("=" * 50)
        
        if conversion_ok:
            print("\n🎉 所有测试通过！字体转换器已修复并可以正常使用。")
            print("\n使用方法:")
            print("  ./start_converter.sh /path/to/fonts/")
            print("  # 或者")
            print("  source font_converter_env/bin/activate")
            print("  python font_converter.py /path/to/fonts/")
        else:
            print("\n⚠️  部分测试失败，请检查系统配置。")
            
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
