#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字体转换器测试脚本
用于测试和验证字体转换功能
"""

import os
import tempfile
import shutil
from pathlib import Path
from font_converter import FontConverter

def create_test_fonts():
    """创建测试用的字体文件（模拟）"""
    test_dir = Path("test_fonts")
    test_dir.mkdir(exist_ok=True)
    
    # 创建一些测试文件（实际使用时需要真实的字体文件）
    test_files = [
        "test1.ttf",
        "test2.otf", 
        "test3.TTF",
        "test4.OTF"
    ]
    
    for filename in test_files:
        file_path = test_dir / filename
        with open(file_path, 'w') as f:
            f.write(f"模拟字体文件: {filename}")
    
    return test_dir

def test_font_finder():
    """测试字体文件查找功能"""
    print("测试字体文件查找功能...")
    
    test_dir = create_test_fonts()
    converter = FontConverter()
    
    # 测试目录查找
    font_files = converter.find_font_files(str(test_dir))
    print(f"找到 {len(font_files)} 个字体文件:")
    for font_file in font_files:
        print(f"  - {font_file}")
    
    # 测试单个文件查找
    single_font = converter.find_font_files(str(test_dir / "test1.ttf"))
    print(f"单个文件查找结果: {len(single_font)} 个文件")
    
    # 清理测试文件
    shutil.rmtree(test_dir)
    print("字体文件查找测试完成\n")

def test_converter_initialization():
    """测试转换器初始化"""
    print("测试转换器初始化...")
    
    # 测试默认参数
    converter1 = FontConverter()
    print(f"默认线程数: {converter1.max_workers}")
    print(f"默认输出目录: {converter1.output_dir}")
    
    # 测试自定义参数
    converter2 = FontConverter(max_workers=8, output_dir="/custom/output")
    print(f"自定义线程数: {converter2.max_workers}")
    print(f"自定义输出目录: {converter2.output_dir}")
    
    print("转换器初始化测试完成\n")

def test_supported_extensions():
    """测试支持的扩展名"""
    print("测试支持的扩展名...")
    
    converter = FontConverter()
    print(f"支持的扩展名: {converter.supported_extensions}")
    
    # 测试扩展名匹配
    test_files = [
        "font.ttf",
        "font.TTF", 
        "font.otf",
        "font.OTF",
        "font.woff",
        "font.woff2"
    ]
    
    for filename in test_files:
        ext = Path(filename).suffix.lower()
        is_supported = ext in converter.supported_extensions
        print(f"  {filename}: {'✓' if is_supported else '✗'}")
    
    print("扩展名测试完成\n")

def main():
    """主测试函数"""
    print("=" * 50)
    print("字体转换器测试开始")
    print("=" * 50)
    
    try:
        test_converter_initialization()
        test_supported_extensions()
        test_font_finder()
        
        print("=" * 50)
        print("所有测试完成!")
        print("=" * 50)
        
        print("\n注意: 这是功能测试，不包含实际的字体转换")
        print("要测试实际转换功能，请准备真实的字体文件")
        
    except Exception as e:
        print(f"测试过程中发生错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
