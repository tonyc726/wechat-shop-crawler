"""验证所有依赖是否正确安装"""
import sys
import os

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_imports():
    try:
        from playwright.sync_api import sync_playwright
        from bs4 import BeautifulSoup
        from loguru import logger
        from markdownify import markdownify
        import asyncio
        import uuid

        print("✅ 所有依赖导入成功")
        return True
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        return False


def test_local_modules():
    """测试本地模块导入"""
    try:
        from src.config import START_URL, SELECTORS, PATHS
        from src.utils import logger, save_json, load_json, append_jsonl
        print("✅ 所有本地模块导入成功")
        return True
    except ImportError as e:
        print(f"❌ 本地模块导入失败: {e}")
        return False


if __name__ == "__main__":
    print("="*60)
    print("开始验证模块导入...")
    print("="*60)

    # 测试外部依赖
    print("\n1. 测试外部依赖:")
    deps_ok = test_imports()

    # 测试本地模块
    print("\n2. 测试本地模块:")
    local_ok = test_local_modules()

    print("\n" + "="*60)
    if deps_ok and local_ok:
        print("✅ 所有模块导入验证通过！")
    else:
        print("❌ 部分模块导入失败，请检查环境配置")
    print("="*60)
