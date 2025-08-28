#!/bin/bash

# 字体转换器启动脚本（自动激活虚拟环境）

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$SCRIPT_DIR/font_converter_env"

echo "🚀 字体转换器启动中..."
echo "================================"

# 检查虚拟环境是否存在
if [ ! -d "$VENV_DIR" ]; then
    echo "❌ 错误: 虚拟环境不存在，正在创建..."
    python3 -m venv "$VENV_DIR"
    
    echo "📦 安装依赖..."
    source "$VENV_DIR/bin/activate"
    pip install -r "$SCRIPT_DIR/requirements.txt"
else
    echo "✅ 虚拟环境已存在"
fi

# 激活虚拟环境
echo "🔧 激活虚拟环境..."
source "$VENV_DIR/bin/activate"

# 检查依赖是否安装
echo "📦 检查依赖..."
if ! python -c "import fontTools" 2>/dev/null; then
    echo "⚠️  警告: fonttools未安装，正在安装..."
    pip install -r "$SCRIPT_DIR/requirements.txt"
fi

echo "✅ 环境准备完成"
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
python "$SCRIPT_DIR/font_converter.py" "$@"
