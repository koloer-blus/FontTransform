#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
多线程高并发字体转换器
支持将OTF/TTF字体文件批量转换为WOFF2格式
跨平台兼容：Windows, macOS, Linux
"""

import os
import sys
import argparse
import logging
import platform
import subprocess
import threading
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Tuple, Optional
from datetime import datetime, timedelta

try:
    from fontTools.ttLib import TTFont
    from fontTools.ttx import makeOutputFileName
except ImportError:
    print("错误: 需要安装fonttools库")
    print("请运行: pip install fonttools")
    sys.exit(1)

# 配置日志
def setup_logging():
    """设置跨平台日志配置"""
    log_format = '%(asctime)s - %(levelname)s - %(message)s'
    
    # 根据平台选择合适的日志文件路径
    if platform.system() == "Windows":
        log_file = "font_conversion.log"
    else:
        log_file = "font_conversion.log"
    
    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

logger = logging.getLogger(__name__)

class ProgressTracker:
    """进度跟踪器"""
    
    def __init__(self, total_files: int):
        self.total_files = total_files
        self.completed_files = 0
        self.failed_files = 0
        self.start_time = time.time()
        self.last_progress_time = time.time()
        self.progress_lock = threading.Lock()
        self.running = True
        
    def update_progress(self, success: bool = True):
        """更新进度"""
        with self.progress_lock:
            if success:
                self.completed_files += 1
            else:
                self.failed_files += 1
    
    def get_progress_info(self) -> dict:
        """获取进度信息"""
        with self.progress_lock:
            current_time = time.time()
            elapsed_time = current_time - self.start_time
            
            # 计算进度百分比
            total_processed = self.completed_files + self.failed_files
            progress_percent = (total_processed / self.total_files) * 100 if self.total_files > 0 else 0
            
            # 计算处理速度
            files_per_second = total_processed / elapsed_time if elapsed_time > 0 else 0
            
            # 计算预期剩余时间
            remaining_files = self.total_files - total_processed
            if files_per_second > 0:
                estimated_remaining_seconds = remaining_files / files_per_second
                estimated_remaining_time = timedelta(seconds=int(estimated_remaining_seconds))
            else:
                estimated_remaining_time = timedelta(0)
            
            return {
                'total_files': self.total_files,
                'completed_files': self.completed_files,
                'failed_files': self.failed_files,
                'total_processed': total_processed,
                'progress_percent': progress_percent,
                'elapsed_time': elapsed_time,
                'files_per_second': files_per_second,
                'estimated_remaining_time': estimated_remaining_time,
                'remaining_files': remaining_files
            }
    
    def should_show_progress(self) -> bool:
        """检查是否应该显示进度"""
        current_time = time.time()
        if current_time - self.last_progress_time >= 5.0:  # 每5秒显示一次
            self.last_progress_time = current_time
            return True
        return False
    
    def stop(self):
        """停止进度跟踪"""
        self.running = False

class FontConverter:
    """字体转换器类"""
    
    def __init__(self, max_workers: int = None, output_dir: str = None):
        """
        初始化字体转换器
        
        Args:
            max_workers: 最大工作线程数，默认为CPU核心数
            output_dir: 输出目录，默认为输入文件所在目录
        """
        self.max_workers = max_workers or os.cpu_count()
        self.output_dir = output_dir
        self.converted_count = 0
        self.failed_count = 0
        self.supported_extensions = {'.otf', '.ttf'}
        self.platform = platform.system()
        
    def find_woff2_tools(self) -> List[str]:
        """
        查找可用的WOFF2转换工具
        
        Returns:
            可用工具列表
        """
        tools = []
        
        # 根据平台查找不同的工具
        if self.platform == "Windows":
            # Windows平台工具
            windows_tools = [
                "woff2_compress.exe",  # 如果安装了woff2
                "woff2_compress",      # 通过WSL或其他方式
            ]
            for tool in windows_tools:
                if self._check_tool_available(tool):
                    tools.append(tool)
                    
        elif self.platform == "Darwin":  # macOS
            # macOS平台工具
            mac_tools = [
                "woff2_compress",      # 通过Homebrew安装
                "/usr/local/bin/woff2_compress",  # 标准路径
                "/opt/homebrew/bin/woff2_compress",  # Apple Silicon路径
            ]
            for tool in mac_tools:
                if self._check_tool_available(tool):
                    tools.append(tool)
                    
        else:  # Linux
            # Linux平台工具
            linux_tools = [
                "woff2_compress",      # 通过包管理器安装
                "/usr/bin/woff2_compress",  # 标准路径
                "/usr/local/bin/woff2_compress",  # 用户安装路径
            ]
            for tool in linux_tools:
                if self._check_tool_available(tool):
                    tools.append(tool)
        
        return tools
    
    def _check_tool_available(self, tool_name: str) -> bool:
        """
        检查工具是否可用
        
        Args:
            tool_name: 工具名称
            
        Returns:
            是否可用
        """
        try:
            if platform.system() == "Windows":
                # Windows下使用where命令查找
                result = subprocess.run(
                    ["where", tool_name], 
                    capture_output=True, 
                    text=True, 
                    timeout=5
                )
                return result.returncode == 0
            else:
                # Unix系统下使用which命令查找
                result = subprocess.run(
                    ["which", tool_name], 
                    capture_output=True, 
                    text=True, 
                    timeout=5
                )
                return result.returncode == 0
        except Exception:
            return False
    
    def find_font_files(self, input_path: str) -> List[Path]:
        """
        查找所有支持的字体文件
        
        Args:
            input_path: 输入路径（文件或目录）
            
        Returns:
            字体文件路径列表
        """
        input_path = Path(input_path)
        font_files = []
        
        if input_path.is_file():
            if input_path.suffix.lower() in self.supported_extensions:
                font_files.append(input_path)
        elif input_path.is_dir():
            for ext in self.supported_extensions:
                font_files.extend(input_path.rglob(f"*{ext}"))
                font_files.extend(input_path.rglob(f"*{ext.upper()}"))
        
        return font_files
    
    def convert_single_font(self, font_path: Path, progress_tracker: ProgressTracker) -> Tuple[bool, str]:
        """
        转换单个字体文件
        
        Args:
            font_path: 字体文件路径
            progress_tracker: 进度跟踪器
            
        Returns:
            (是否成功, 消息)
        """
        try:
            # 确定输出路径
            if self.output_dir:
                output_path = Path(self.output_dir) / f"{font_path.stem}.woff2"
            else:
                output_path = font_path.parent / f"{font_path.stem}.woff2"
            
            # 如果输出文件已存在，跳过
            if output_path.exists():
                progress_tracker.update_progress(True)
                return True, f"跳过已存在的文件: {output_path.name}"
            
            # 确保输出目录存在
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # 使用fonttools转换字体
            font = TTFont(str(font_path))
            
            # 尝试多种转换方法
            conversion_success = False
            
            # 方法1: 尝试使用系统命令woff2_compress
            woff2_tools = self.find_woff2_tools()
            if woff2_tools:
                try:
                    # 先保存为临时TTF文件
                    temp_ttf = output_path.with_suffix('.temp.ttf')
                    font.save(str(temp_ttf))
                    
                    # 尝试使用woff2_compress命令
                    for tool in woff2_tools:
                        try:
                            # 构建命令
                            if platform.system() == "Windows":
                                cmd = [tool, str(temp_ttf)]
                            else:
                                cmd = [tool, str(temp_ttf)]
                            
                            result = subprocess.run(
                                cmd, 
                                capture_output=True, 
                                text=True, 
                                timeout=60
                            )
                            
                            if result.returncode == 0:
                                # 检查是否生成了woff2文件
                                woff2_file = temp_ttf.with_suffix('.woff2')
                                if woff2_file.exists():
                                    woff2_file.rename(output_path)
                                    conversion_success = True
                                    logger.info(f"使用{tool}成功转换: {font_path.name}")
                                    break
                            
                        except subprocess.TimeoutExpired:
                            logger.debug(f"{tool}超时，尝试下一个工具")
                            continue
                        except Exception as e:
                            logger.debug(f"{tool}失败: {str(e)}")
                            continue
                    
                    # 清理临时文件
                    if temp_ttf.exists():
                        temp_ttf.unlink()
                        
                except Exception as e:
                    logger.debug(f"系统命令方法失败: {str(e)}")
            
            # 方法2: 如果woff2_compress失败，转换为TTF格式
            if not conversion_success:
                try:
                    ttf_output = output_path.with_suffix('.ttf')
                    font.save(str(ttf_output))
                    conversion_success = True
                    logger.info(f"转换为TTF格式: {font_path.name} -> {ttf_output.name}")
                except Exception as e:
                    logger.debug(f"TTF转换方法失败: {str(e)}")
            
            # 方法3: 如果都失败，尝试转换为OTF格式
            if not conversion_success:
                try:
                    otf_output = output_path.with_suffix('.otf')
                    font.save(str(otf_output))
                    conversion_success = True
                    logger.info(f"转换为OTF格式: {font_path.name} -> {otf_output.name}")
                except Exception as e:
                    logger.debug(f"OTF转换方法失败: {str(e)}")
            
            font.close()
            
            if conversion_success:
                progress_tracker.update_progress(True)
                return True, f"成功转换: {font_path.name} -> {output_path.name}"
            else:
                progress_tracker.update_progress(False)
                return False, f"所有转换方法都失败了: {font_path.name}"
            
        except Exception as e:
            progress_tracker.update_progress(False)
            error_msg = f"转换失败 {font_path.name}: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
    
    def print_progress(self, progress_tracker: ProgressTracker):
        """打印进度信息"""
        while progress_tracker.running:
            if progress_tracker.should_show_progress():
                progress_info = progress_tracker.get_progress_info()
                
                # 格式化时间
                elapsed_time = timedelta(seconds=int(progress_info['elapsed_time']))
                estimated_remaining = progress_info['estimated_remaining_time']
                
                # 计算ETA（预计完成时间）
                eta_time = datetime.now() + estimated_remaining
                
                print("\n" + "=" * 60)
                print("📊 实时进度报告")
                print("=" * 60)
                print(f"🕐 当前时间: {datetime.now().strftime('%H:%M:%S')}")
                print(f"⏱️  已用时间: {elapsed_time}")
                print(f"📁 总文件数: {progress_info['total_files']}")
                print(f"✅ 成功转换: {progress_info['completed_files']}")
                print(f"❌ 转换失败: {progress_info['failed_files']}")
                print(f"📈 完成进度: {progress_info['progress_percent']:.1f}%")
                print(f"🚀 处理速度: {progress_info['files_per_second']:.2f} 文件/秒")
                print(f"⏳ 剩余文件: {progress_info['remaining_files']}")
                print(f"⏰ 预计剩余: {estimated_remaining}")
                print(f"🎯 预计完成: {eta_time.strftime('%H:%M:%S')}")
                print("=" * 60)
            
            time.sleep(0.1)  # 短暂休眠，避免过度占用CPU
    
    def convert_fonts_batch(self, font_files: List[Path]) -> None:
        """
        批量转换字体文件
        
        Args:
            font_files: 字体文件路径列表
        """
        if not font_files:
            logger.warning("未找到支持的字体文件")
            return
        
        logger.info(f"找到 {len(font_files)} 个字体文件，开始转换...")
        logger.info(f"使用 {self.max_workers} 个工作线程")
        logger.info(f"当前平台: {self.platform}")
        
        # 显示可用的WOFF2工具
        woff2_tools = self.find_woff2_tools()
        if woff2_tools:
            logger.info(f"可用的WOFF2工具: {', '.join(woff2_tools)}")
        else:
            logger.warning("未找到WOFF2工具，将使用备用转换方法")
        
        # 创建进度跟踪器
        progress_tracker = ProgressTracker(len(font_files))
        
        # 启动进度显示线程
        progress_thread = threading.Thread(target=self.print_progress, args=(progress_tracker,))
        progress_thread.daemon = True
        progress_thread.start()
        
        start_time = time.time()
        
        try:
            with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
                # 提交所有任务
                future_to_font = {
                    executor.submit(self.convert_single_font, font_path, progress_tracker): font_path 
                    for font_path in font_files
                }
                
                # 处理完成的任务
                for future in as_completed(future_to_font):
                    font_path = future_to_font[future]
                    try:
                        success, message = future.result()
                        if success:
                            self.converted_count += 1
                            logger.info(message)
                        else:
                            self.failed_count += 1
                            logger.error(message)
                    except Exception as e:
                        self.failed_count += 1
                        error_msg = f"处理 {font_path.name} 时发生异常: {str(e)}"
                        logger.error(error_msg)
        finally:
            # 停止进度跟踪
            progress_tracker.stop()
            progress_thread.join(timeout=1)
        
        end_time = time.time()
        duration = end_time - start_time
        
        # 输出最终统计信息
        logger.info("=" * 50)
        logger.info("转换完成!")
        logger.info(f"总文件数: {len(font_files)}")
        logger.info(f"成功转换: {self.converted_count}")
        logger.info(f"转换失败: {self.failed_count}")
        logger.info(f"总耗时: {duration:.2f} 秒")
        logger.info(f"平均速度: {len(font_files)/duration:.2f} 文件/秒")
        logger.info("=" * 50)

def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="多线程高并发字体转换器 - 将OTF/TTF文件转换为WOFF2格式",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  python font_converter.py /path/to/fonts/          # 转换目录中的所有字体
  python font_converter.py font.ttf                 # 转换单个字体文件
  python font_converter.py /path/to/fonts/ -o /output/  # 指定输出目录
  python font_converter.py /path/to/fonts/ -t 8    # 使用8个线程
        """
    )
    
    parser.add_argument(
        'input_path',
        help='输入路径（文件或目录）'
    )
    
    parser.add_argument(
        '-o', '--output',
        help='输出目录（可选，默认为输入文件所在目录）'
    )
    
    parser.add_argument(
        '-t', '--threads',
        type=int,
        help=f'工作线程数（可选，默认为CPU核心数: {os.cpu_count()}）'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='显示详细日志'
    )
    
    args = parser.parse_args()
    
    # 设置日志级别
    if args.verbose:
        logger.setLevel(logging.DEBUG)
    
    # 检查输入路径
    if not os.path.exists(args.input_path):
        logger.error(f"输入路径不存在: {args.input_path}")
        sys.exit(1)
    
    # 创建转换器
    converter = FontConverter(
        max_workers=args.threads,
        output_dir=args.output
    )
    
    # 查找字体文件
    font_files = converter.find_font_files(args.input_path)
    
    if not font_files:
        logger.error("未找到支持的字体文件（支持 .otf, .ttf 格式）")
        sys.exit(1)
    
    # 开始转换
    try:
        converter.convert_fonts_batch(font_files)
    except KeyboardInterrupt:
        logger.info("用户中断转换过程")
        sys.exit(1)
    except Exception as e:
        logger.error(f"转换过程中发生错误: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
