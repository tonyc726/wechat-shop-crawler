"""
调试 Playwright 导航问题
"""
import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from playwright.sync_api import sync_playwright
from loguru import logger
from src.config import START_URL, PAGE_TIMEOUT

START_URL = "https://developers.weixin.qq.com/doc/store/shop/"


def debug_page_structure():
    """调试页面结构，找到正确的选择器"""
    logger.info("🚀 开始调试页面结构...")

    with sync_playwright() as p:
        # 启动浏览器
        browser = p.chromium.launch(headless=False, slow_mo=100)
        page = browser.new_page()

        try:
            # 导航到目标页面
            logger.info(f"正在访问: {START_URL}")
            page.goto(START_URL, timeout=PAGE_TIMEOUT)

            # 等待页面加载
            logger.info("等待 10 秒让页面完全加载...")
            page.wait_for_timeout(10000)

            # 获取页面标题
            title = page.title()
            logger.info(f"✅ 页面标题: {title}")

            # 尝试不同的侧边栏选择器
            selectors_to_try = [
                ".doc-sidebar",
                ".sidebar",
                "[class*='sidebar']",
                "[class*='menu']",
                "nav",
                "[role='navigation']",
                "aside"
            ]

            logger.info("尝试查找侧边栏元素...")
            found_selectors = []

            for selector in selectors_to_try:
                try:
                    elements = page.query_selector_all(selector)
                    if elements:
                        count = len(elements)
                        logger.info(f"✅ 找到选择器 '{selector}': {count} 个元素")
                        found_selectors.append((selector, count))

                        # 获取第一个元素的 HTML 片段（截取前 200 字符）
                        if count > 0:
                            html = elements[0].inner_html()[:200]
                            logger.info(f"  HTML 预览: {html}...")
                except Exception as e:
                    logger.debug(f"❌ 选择器 '{selector}' 失败: {e}")

            # 保存页面截图
            screenshot_path = "data/logs/debug_page.png"
            page.screenshot(path=screenshot_path, full_page=True)
            logger.info(f"📸 完整页面截图已保存到: {screenshot_path}")

            # 获取页面所有 class
            logger.info("\n📋 页面中的所有 class:")
            classes = page.evaluate("""() => {
                const elements = document.querySelectorAll('*[class]');
                const classSet = new Set();
                elements.forEach(el => {
                    if (el.className && typeof el.className === 'string') {
                        el.className.split(/\s+/).forEach(c => classSet.add(c));
                    }
                });
                return Array.from(classSet).slice(0, 50); // 只显示前 50 个
            }""")
            for cls in sorted(classes):
                logger.info(f"  - {cls}")

            return found_selectors

        except Exception as e:
            logger.error(f"❌ 调试失败: {e}")
            import traceback
            traceback.print_exc()
            return []

        finally:
            browser.close()


if __name__ == "__main__":
    import sys
    logger.remove()  # 移除默认 handler
    logger.add(sys.stderr, level="DEBUG")

    found = debug_page_structure()

    print("\n" + "="*60)
    print("调试结果:")
    for selector, count in found:
        print(f"  ✅ {selector}: {count} 个元素")
    print("="*60 + "\n")

    if not found:
        print("⚠️  未找到任何侧边栏元素，请检查网站结构")
