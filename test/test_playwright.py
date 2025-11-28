"""
验证 Playwright 能否正常启动并导航到目标网站
"""
import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from playwright.sync_api import sync_playwright
from loguru import logger
from src.config import START_URL, SELECTORS, PAGE_TIMEOUT, BROWSER_CONFIG


def test_navigation():
    """测试页面导航"""
    logger.info("🚀 开始测试 Playwright 导航...")

    with sync_playwright() as p:
        # 启动浏览器
        browser = p.chromium.launch(**BROWSER_CONFIG)
        page = browser.new_page()

        try:
            # 导航到目标页面
            logger.info(f"正在访问: {START_URL}")
            page.goto(START_URL, timeout=PAGE_TIMEOUT)

            # 等待侧边栏加载
            logger.info(f"等待侧边栏加载: {SELECTORS['sidebar']}")
            page.wait_for_selector(SELECTORS['sidebar'], timeout=PAGE_TIMEOUT)

            # 获取页面标题
            title = page.title()
            logger.success(f"✅ 页面加载成功，标题: {title}")

            # 截图验证
            page.screenshot(path="data/logs/test_navigation.png")
            logger.info("📸 截图已保存到: data/logs/test_navigation.png")

            return True

        except Exception as e:
            logger.error(f"❌ 导航测试失败: {e}")
            return False

        finally:
            browser.close()


if __name__ == "__main__":
    success = test_navigation()
    if success:
        print("\n🎉 Playwright 导航测试通过！")
    else:
        print("\n⚠️  导航测试失败，请检查网络连接和选择器配置")
