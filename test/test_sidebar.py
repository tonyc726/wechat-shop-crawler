"""
获取侧边栏的详细结构
"""
import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from playwright.sync_api import sync_playwright
from loguru import logger
from src.config import START_URL, PAGE_TIMEOUT


def extract_sidebar_structure():
    """提取侧边栏结构"""
    logger.info("🚀 开始提取侧边栏结构...")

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

            # 获取侧边栏结构
            sidebar_html = page.evaluate("""() => {
                const sidebar = document.querySelector('aside.sidebar');
                if (!sidebar) return 'Sidebar not found';

                // 获取所有导航项
                const navItems = [];
                const items = sidebar.querySelectorAll('li');
                items.forEach((item, index) => {
                    const text = item.innerText.trim();
                    const href = item.querySelector('a')?.href || '';
                    const classes = item.className;

                    navItems.push({
                        index,
                        text,
                        href,
                        classes
                    });
                });

                return JSON.stringify(navItems.slice(0, 20), null, 2); // 只显示前 20 项
            }""")

            logger.info(f"侧边栏结构:\n{sidebar_html}")

            # 获取 TreeNavigation 的详细结构
            tree_structure = page.evaluate("""() => {
                const treeNav = document.querySelector('.TreeNavigation');
                if (!treeNav) return 'TreeNavigation not found';

                return treeNav.outerHTML.substring(0, 2000); // 获取前 2000 字符
            }""")

            logger.info(f"\nTreeNavigation 结构:\n{tree_structure}")

            # 保存页面截图
            screenshot_path = "data/logs/sidebar_structure.png"
            page.screenshot(path=screenshot_path, full_page=True)
            logger.info(f"\n📸 完整页面截图已保存到: {screenshot_path}")

            return True

        except Exception as e:
            logger.error(f"❌ 提取失败: {e}")
            import traceback
            traceback.print_exc()
            return False

        finally:
            browser.close()


if __name__ == "__main__":
    import sys
    logger.remove()
    logger.add(sys.stderr, level="INFO")

    extract_sidebar_structure()
