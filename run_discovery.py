#!/usr/bin/env python
"""
运行目录解析器的入口脚本
"""
import sys
import os

# 添加当前目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.discovery import main

if __name__ == "__main__":
    main()
