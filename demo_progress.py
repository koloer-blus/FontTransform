#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字体转换器进度显示演示脚本
展示实时进度报告功能
"""

import time
import threading
from datetime import datetime, timedelta

class DemoProgressTracker:
    """演示进度跟踪器"""
    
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

def print_progress(progress_tracker: DemoProgressTracker):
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

def simulate_conversion(progress_tracker: DemoProgressTracker):
    """模拟字体转换过程"""
    print("🚀 开始模拟字体转换...")
    print("📊 每5秒会显示一次进度报告")
    print("⏳ 模拟转换过程，请稍候...")
    
    # 模拟转换过程
    for i in range(20):  # 模拟20个文件
        time.sleep(1)  # 模拟转换时间
        
        # 随机成功或失败
        import random
        success = random.random() > 0.1  # 90%成功率
        
        progress_tracker.update_progress(success)
        
        if not success:
            print(f"❌ 文件 {i+1} 转换失败")
        else:
            print(f"✅ 文件 {i+1} 转换成功")
    
    print("🎉 模拟转换完成！")

def main():
    """主函数"""
    print("🧪 字体转换器进度显示演示")
    print("=" * 50)
    
    # 创建进度跟踪器（模拟100个文件）
    total_files = 100
    progress_tracker = DemoProgressTracker(total_files)
    
    # 启动进度显示线程
    progress_thread = threading.Thread(target=print_progress, args=(progress_tracker,))
    progress_thread.daemon = True
    progress_thread.start()
    
    try:
        # 模拟转换过程
        simulate_conversion(progress_tracker)
        
        # 等待进度显示完成
        time.sleep(6)  # 确保最后一次进度显示
        
    finally:
        # 停止进度跟踪
        progress_tracker.stop()
        progress_thread.join(timeout=1)
    
    print("\n🎯 演示完成！")
    print("💡 在实际使用中，进度报告会每5秒自动更新")
    print("📖 使用方法: python font_converter.py <输入路径>")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n用户中断演示")
    except Exception as e:
        print(f"\n\n演示过程中发生错误: {e}")
