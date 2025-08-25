#!/usr/bin/env python3
"""
PJSK Live2D 模型下载器 - 打包脚本
用于将Python应用打包为单个exe文件
"""

import os
import sys
import PyInstaller.__main__
import shutil


def build_exe():
    """构建单个exe文件"""
    print("开始构建PJSK Live2D模型下载器...")
    
    # 清理之前的构建文件
    for folder in ['build', 'dist']:
        if os.path.exists(folder):
            shutil.rmtree(folder)
            print(f"清理 {folder} 文件夹")
    
    # PyInstaller参数
    args = [
        'main.py',                          # 主程序文件
        '--onefile',                       # 打包为单个exe
        '--console',                       # 显示控制台窗口（解决input问题）
        '--name=PJSKLive2DModelDownloader',  # exe文件名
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
    exe_path = os.path.join('dist', 'PJSKLive2DModelDownloader.exe')
    if os.path.exists(exe_path):
        print(f"生成的exe文件位于: {os.path.abspath(exe_path)}")
        print(f"文件大小: {os.path.getsize(exe_path) / (1024*1024):.2f} MB")
    else:
        print("构建可能出现问题，请检查dist文件夹")


if __name__ == "__main__":
    build_exe()