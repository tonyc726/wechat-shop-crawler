"""
阶段二：页面爬取器 (Content Fetcher)
职责：批量抓取页面 HTML，保存到 JSONL
"""

import asyncio
from typing import List, Dict
from datetime import datetime
from playwright.async_api import async_playwright, Browser, Page
from loguru import logger
from src.config import SELECTORS, CONCURRENCY_LIMIT, PAGE_TIMEOUT, BROWSER_CONFIG, PATHS, BASE_URL
from src.utils import load_json, append_jsonl, count_jsonl_lines
import random
import time


class DocumentCrawler:
    """文档爬取器"""

    def __init__(self, url_list_path: str):
        self.urls = load_json(url_list_path)
        if not self.urls:
            raise ValueError(f"URL 列表为空或文件不存在: {url_list_path}")

        self.semaphore = asyncio.Semaphore(CONCURRENCY_LIMIT)
        self.success_count = 0
        self.fail_count = 0
        self.failed_urls = []

    async def fetch_page(self, browser: Browser, url_data: Dict) -> None:
        """
        抓取单个页面

        Args:
            browser: Playwright 浏览器实例
            url_data: URL 元数据（包含 url, title, breadcrumbs）
        """
        async with self.semaphore:
            page = await browser.new_page()

            try:
                url = url_data["url"]
                logger.info(f"📥 开始抓取: {url_data['title']}")

                # 导航到页面
                await page.goto(url, timeout=PAGE_TIMEOUT)

                # 智能等待正文加载
                await page.wait_for_selector(SELECTORS["doc_content"], timeout=PAGE_TIMEOUT)

                # 添加随机延迟（防反爬）
                await asyncio.sleep(random.uniform(1, 2))

                # 提取 HTML
                html = await page.content()

                # 组装数据
                data = {
                    "url": url,
                    "title": url_data["title"],
                    "breadcrumbs": url_data["breadcrumbs"],
                    "raw_html": html,
                    "timestamp": datetime.now().isoformat()
                }

                # 追加到 JSONL
                append_jsonl(data, PATHS["raw_data"])

                self.success_count += 1
                logger.success(f"✅ [{self.success_count}/{len(self.urls)}] 已抓取: {url_data['title']}")

            except Exception as e:
                self.fail_count += 1
                self.failed_urls.append({
                    "url": url_data["url"],
                    "title": url_data["title"],
                    "error": str(e)
                })
                logger.error(f"❌ [{self.fail_count}] 抓取失败: {url_data['title']} | {e}")

            finally:
                await page.close()

    async def run(self):
        """批量抓取"""
        logger.info(f"🚀 开始批量抓取，总计 {len(self.urls)} 个页面...")

        start_time = time.time()

        async with async_playwright() as p:
            # 启动浏览器
            browser = await p.chromium.launch(headless=True)  # 生产环境使用 headless=True

            try:
                # 创建所有任务
                tasks = [
                    self.fetch_page(browser, url_data)
                    for url_data in self.urls
                ]

                # 并发执行
                await asyncio.gather(*tasks)

            finally:
                await browser.close()

        elapsed = time.time() - start_time

        # 输出统计
        logger.info("\n" + "="*60)
        logger.info(f"📊 爬取统计:")
        logger.info(f"   总任务数: {len(self.urls)}")
        logger.info(f"   成功: {self.success_count}")
        logger.info(f"   失败: {self.fail_count}")
        logger.info(f"   成功率: {self.success_count/len(self.urls)*100:.2f}%")
        logger.info(f"   耗时: {elapsed:.2f} 秒")
        logger.info(f"   平均速度: {len(self.urls)/elapsed:.2f} 页/秒")
        logger.info("="*60 + "\n")

        # 保存失败列表
        if self.failed_urls:
            from src.utils import save_json
            save_json(self.failed_urls, PATHS["failed_urls"])
            logger.warning(f"⚠️  失败 URL 已保存到: {PATHS['failed_urls']}")


def main():
    """主函数"""
    try:
        crawler = DocumentCrawler(PATHS["url_list"])
        asyncio.run(crawler.run())

    except Exception as e:
        logger.error(f"❌ 程序执行失败: {e}")
        raise


if __name__ == "__main__":
    main()
