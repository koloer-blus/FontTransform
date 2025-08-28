# 🚀 跨平台字体转换器

一个高性能的Python脚本，用于将OTF和TTF字体文件批量转换为WOFF2格式。支持Windows、macOS和Linux三大平台。

## 🌍 跨平台支持

> **使用前请先解压 `font_converter_env.zip`, 解压到同名文件目录即可**

- **Windows**: 支持Windows 10/11，自动检测Python环境
- **macOS**: 支持Intel和Apple Silicon芯片，自动安装依赖
- **Linux**: 支持主流发行版（Ubuntu、CentOS、Fedora等）

## ✨ 特性

- 🚀 **多线程处理**: 支持多线程并发转换，充分利用CPU资源
- 📁 **批量处理**: 支持单个文件或整个目录的批量转换
- 🎯 **智能跳过**: 自动跳过已存在的输出文件，避免重复转换
- 📊 **详细日志**: 提供转换进度和统计信息
- 🔧 **灵活配置**: 可自定义线程数和输出目录
- 💾 **格式支持**: 支持OTF和TTF格式转换为WOFF2
- 🌍 **跨平台**: 自动适配不同操作系统的特性

## 📋 系统要求

- **Python**: 3.6 或更高版本
- **内存**: 建议至少2GB可用内存
- **磁盘空间**: 足够的空间存储转换后的文件

## 🚀 快速开始

### 方法1: 自动安装（推荐）

```bash
# 运行安装脚本
python install.py
```

安装脚本会自动：
- 检测操作系统
- 创建Python虚拟环境
- 安装所需依赖
- 创建平台特定的启动脚本

### 方法2: 手动安装

```bash
# 1. 创建虚拟环境
python -m venv font_converter_env

# 2. 激活虚拟环境
# Windows:
font_converter_env\Scripts\activate
# macOS/Linux:
source font_converter_env/bin/activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 安装WOFF2工具（根据平台）
# macOS:
brew install woff2
# Ubuntu/Debian:
sudo apt-get install woff2
# CentOS/RHEL:
sudo yum install woff2
```

## 📖 使用方法

### Windows用户

```cmd
# 使用批处理文件
run_converter.bat C:\fonts\

# 或使用Python脚本
python start_converter.py C:\fonts\

# 指定输出目录和线程数
python start_converter.py C:\fonts\ -o C:\output\ -t 8
```

### macOS/Linux用户

```bash
# 使用Shell脚本
./run_converter.sh /path/to/fonts/

# 或使用Python脚本
python start_converter.py /path/to/fonts/

# 指定输出目录和线程数
python start_converter.py /path/to/fonts/ -o /output/ -t 16
```

### 通用Python命令

```bash
# 转换目录中的所有字体
python font_converter.py /path/to/fonts/

# 转换单个字体文件
python font_converter.py font.ttf

# 指定输出目录
python font_converter.py /path/to/fonts/ -o /output/directory/

# 使用指定数量的线程
python font_converter.py /path/to/fonts/ -t 8

# 显示详细日志
python font_converter.py /path/to/fonts/ -v
```

## 🔧 命令行参数

- `input_path`: 输入路径（必需）- 可以是文件或目录
- `-o, --output`: 输出目录（可选）- 默认为输入文件所在目录
- `-t, --threads`: 工作线程数（可选）- 默认为CPU核心数
- `-v, --verbose`: 显示详细日志（可选）

## 🔄 转换策略

字体转换器使用以下策略，按优先级排序：

1. **WOFF2格式** (首选): 使用系统 `woff2_compress` 命令
2. **TTF格式**: 如果WOFF2转换失败，转换为TTF格式
3. **OTF格式**: 如果TTF转换也失败，转换为OTF格式

这样可以确保即使某些格式转换失败，也能得到可用的字体文件。

## 📁 文件结构

```
font-converter/
├── font_converter.py      # 主转换脚本
├── start_converter.py     # 跨平台启动脚本
├── install.py            # 自动安装脚本
├── requirements.txt      # Python依赖
├── run_converter.bat    # Windows启动脚本
├── run_converter.sh     # Unix启动脚本
├── README.md            # 说明文档
└── 使用说明.md          # 中文使用说明
```

## 🐛 故障排除

### 常见问题

1. **Python未安装**
   - 下载地址: https://www.python.org/downloads/
   - 确保勾选"Add Python to PATH"

2. **权限问题**
   - Windows: 以管理员身份运行
   - macOS/Linux: 使用sudo或检查文件权限

3. **WOFF2工具未安装**
   - Windows: 使用Chocolatey或Scoop安装
   - macOS: 使用Homebrew安装
   - Linux: 使用包管理器安装

4. **虚拟环境问题**
   - 删除 `font_converter_env` 目录
   - 重新运行 `python install.py`

### 平台特定问题

#### Windows
- 确保使用PowerShell或命令提示符
- 如果遇到编码问题，使用 `chcp 65001` 设置UTF-8

#### macOS
- 如果遇到权限问题，使用 `sudo` 运行安装命令
- Apple Silicon用户确保使用正确的Homebrew路径

#### Linux
- 确保有sudo权限
- 不同发行版使用不同的包管理器

## 📊 性能说明

- **默认线程数**: 自动使用CPU核心数
- **内存使用**: 逐个处理文件，内存占用低
- **转换速度**: 取决于字体文件大小和CPU性能
- **并发处理**: 充分利用多核CPU，显著提高转换效率

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License

## 📞 支持

如果遇到问题，请：
1. 查看日志文件 `font_conversion.log`
2. 检查系统要求
3. 提交Issue描述问题
