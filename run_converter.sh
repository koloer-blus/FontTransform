#!/bin/bash

# 字体转换器快速启动脚本

echo "🚀 字体转换器启动中..."
echo "================================"

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到Python3，请先安装Python"
    exit 1
fi

# 检查依赖是否安装
echo "📦 检查依赖..."
if ! python3 -c "import fontTools" 2>/dev/null; then
    echo "⚠️  警告: fonttools未安装，正在安装..."
    pip3 install fonttools
fi

if ! python3 -c "import woff2" 2>/dev/null; then
    echo "⚠️  警告: woff2未安装，正在安装..."
    pip3 install woff2
fi

echo "✅ 依赖检查完成"
echo ""

# 显示使用说明
echo "📖 使用方法:"
echo "   $0 <输入路径> [选项]"
echo ""
echo "🔧 选项:"
echo "   -o <输出目录>    指定输出目录"
echo "   -t <线程数>      指定工作线程数"
echo "   -v               显示详细日志"
echo ""
echo "📝 示例:"
echo "   $0 ./fonts/              # 转换当前目录下的fonts文件夹"
echo "   $0 ./fonts/ -o ./output/ # 指定输出目录"
echo "   $0 ./fonts/ -t 8         # 使用8个线程"
echo ""

# 如果没有参数，显示帮助
if [ $# -eq 0 ]; then
    echo "请提供输入路径，或使用 -h 查看帮助"
    exit 1
fi

# 运行转换器
echo "🚀 启动字体转换器..."
python3 font_converter.py "$@"
