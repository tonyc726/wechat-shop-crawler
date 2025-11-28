"""
阶段一：目录解析器 (Discovery Engine)
职责：递归展开微信文档左侧目录树，提取所有文档 URL
"""

from typing import List, Dict, Any
from playwright.sync_api import sync_playwright, Page, Locator
from loguru import logger
from src.config import START_URL, SELECTORS, PAGE_TIMEOUT, BROWSER_CONFIG, PATHS
from src.utils import save_json
import time


class DocumentDiscovery:
    """文档发现器"""

    def __init__(self):
        self.urls: List[Dict[str, Any]] = []

    def _get_full_url(self, href: str) -> str:
        """
        构建完整 URL

        Args:
            href: 相对或绝对链接

        Returns:
            完整 URL 字符串
        """
        if href.startswith("http"):
            return href
        elif href.startswith("/"):
            return f"https://developers.weixin.qq.com{href}"
        else:
            return f"{START_URL.rstrip('/')}/{href}"

    def _recursive_traverse(self, locator: Locator, current_path: List[str]) -> None:
        """
        递归遍历目录树并构建 Breadcrumbs

        Args:
            locator: 当前层的 Locator 对象
            current_path: 当前路径（面包屑）
        """
        count = locator.count()
        logger.debug(f"遍历层级: {' > '.join(current_path) if current_path else 'ROOT'} | 节点数: {count}")

        for i in range(count):
            item = locator.nth(i)

            # 检查是否有 NavigationLevel（可折叠的文件夹）
            nav_level_locator = item.locator(".NavigationLevel")
            if nav_level_locator.count() > 0:
                # 这是一个可折叠的文件夹
                # 只匹配当前 li 内的第一个 NavigationLevel__parent
                folder_title_locator = item.locator(".NavigationLevel__parent").first
                if folder_title_locator.count() > 0:
                    folder_title = folder_title_locator.inner_text().strip()
                    new_path = current_path + [folder_title]
                    logger.debug(f"  发现文件夹: {folder_title}")

                    # 检查是否折叠，如果是则点击展开
                    is_closed = item.locator(SELECTORS["is_closed"])
                    if is_closed.count() > 0:
                        expand_button = item.locator(SELECTORS["expand_button"]).first
                        if expand_button.count() > 0:
                            try:
                                expand_button.click(timeout=100)
                                time.sleep(0.2)  # 等待展开动画
                                logger.debug(f"    ✓ 已展开: {folder_title}")
                            except Exception as e:
                                logger.warning(f"    ✗ 展开失败: {folder_title} | {e}")

                    # 递归子菜单
                    # 只获取当前 NavigationLevel 下的直接子级 li
                    sub_items_locator = nav_level_locator.locator("> ul > li")
                    if sub_items_locator.count() > 0:
                        self._recursive_traverse(sub_items_locator, new_path)
            else:
                # 检查是否有直接的导航链接（叶子节点）
                link_locator = item.locator(SELECTORS["nav_link"])
                if link_locator.count() > 0:
                    for j in range(link_locator.count()):
                        link = link_locator.nth(j)
                        href = link.get_attribute("href")
                        title = link.inner_text().strip()

                        if href and title:
                            full_url = self._get_full_url(href)

                            # 检查 URL 是否已存在（去重）
                            if any(u['url'] == full_url for u in self.urls):
                                logger.debug(f"  ⏭️  跳过重复 URL: {full_url}")
                                continue

                            final_breadcrumbs = current_path + [title]

                            self.urls.append({
                                "url": full_url,
                                "title": title,
                                "breadcrumbs": final_breadcrumbs,
                                "depth": len(final_breadcrumbs)
                            })

                            logger.success(f"  ✓ 发现文档: {' > '.join(final_breadcrumbs)}")
                            logger.debug(f"    URL: {full_url}")

    def discover(self) -> List[Dict]:
        """主入口：发现所有文档 URL"""
        logger.info("🚀 开始解析文档目录树...")

        with sync_playwright() as p:
            browser = p.chromium.launch(**BROWSER_CONFIG)
            page = browser.new_page()

            try:
                # 导航到首页
                logger.info(f"正在访问: {START_URL}")
                page.goto(START_URL, timeout=PAGE_TIMEOUT)

                # 等待侧边栏加载
                page.wait_for_selector(SELECTORS["sidebar"], timeout=PAGE_TIMEOUT)
                logger.success("✅ 侧边栏加载完成")

                # 定位顶层菜单容器
                # 使用更精确的选择器，只获取直接子级
                menu_container = page.locator(".TreeNavigation > .NavigationLevel > ul > li")
                if menu_container.count() == 0:
                    logger.error("❌ 未找到顶层菜单容器")
                    return []

                logger.info(f"✅ 找到 {menu_container.count()} 个顶层菜单项")

                # 递归遍历整个目录树
                self._recursive_traverse(menu_container, [])

                # 保存截图用于验证
                page.screenshot(path="data/logs/discovery_result.png")
                logger.info("📸 目录树截图已保存")

            except Exception as e:
                logger.error(f"❌ 发现过程失败: {e}")
                raise

            finally:
                browser.close()

        logger.info(f"✅ 发现总计 {len(self.urls)} 个文档页面")
        return self.urls

    def save_results(self):
        """保存结果到文件"""
        if not self.urls:
            logger.warning("⚠️  没有发现任何 URL，跳过保存")
            return

        save_json(self.urls, PATHS["url_list"])
        logger.success(f"✅ URL 列表已保存到: {PATHS['url_list']}")


def main():
    """主函数"""
    discovery = DocumentDiscovery()

    try:
        # 执行发现
        urls = discovery.discover()

        # 保存结果
        discovery.save_results()

        # 输出统计
        print("\n" + "="*60)
        print(f"📊 发现统计:")
        print(f"   总文档数: {len(urls)}")
        print(f"   最大层级深度: {max(u['depth'] for u in urls) if urls else 0}")
        print(f"   输出文件: {PATHS['url_list']}")
        print("="*60 + "\n")

    except Exception as e:
        logger.error(f"❌ 程序执行失败: {e}")
        raise


if __name__ == "__main__":
    main()
