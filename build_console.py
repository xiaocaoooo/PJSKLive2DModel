#!/usr/bin/env python3
"""
PJSK Live2D 模型下载器 - 控制台版本打包脚本
生成带有控制台窗口的exe文件，便于调试和查看日志
"""

import os
import PyInstaller.__main__
import shutil


def build_console_exe():
    """构建控制台版本的exe文件"""
    print("开始构建PJSK Live2D模型下载器（控制台版本）...")
    
    # 清理之前的构建文件
    for folder in ['build', 'dist']:
        if os.path.exists(folder):
            shutil.rmtree(folder)
            print(f"清理 {folder} 文件夹")
    
    # PyInstaller参数（控制台版本）
    args = [
        'main.py',                          # 主程序文件
        '--onefile',                       # 打包为单个exe
        '--console',                       # 显示控制台窗口
        '--name=PJSKLive2DModelDownloader_Console',  # exe文件名
        '--clean',                         # 清理临时文件
        '--noconfirm',                     # 不确认覆盖
        # 包含必要的依赖
        '--hidden-import=aiohttp',
        '--hidden-import=aiohttp.client',
        '--hidden-import=tqdm',
        # 优化
        '--optimize=2',
    ]
    
    # 执行打包
    PyInstaller.__main__.run(args)
    
    print("构建完成！")
    exe_path = os.path.join('dist', 'PJSKLive2DModelDownloader_Console.exe')
    if os.path.exists(exe_path):
        print(f"生成的控制台exe文件位于: {os.path.abspath(exe_path)}")
        print(f"文件大小: {os.path.getsize(exe_path) / (1024*1024):.2f} MB")
    else:
        print("构建可能出现问题，请检查dist文件夹")


if __name__ == "__main__":
    build_console_exe()