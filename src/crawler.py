"""
阶段二：页面爬取器 (Content Fetcher)
职责：批量抓取页面 HTML，保存到独立文件并创建索引
"""

import asyncio
from typing import List, Dict
from datetime import datetime
from playwright.async_api import async_playwright, Browser, Page
from loguru import logger
from src.config import SELECTORS, CONCURRENCY_LIMIT, PAGE_TIMEOUT, BROWSER_CONFIG, PATHS, BASE_URL
from src.utils import load_json, save_json, ensure_dir
import random
import time
import os
import hashlib


class DocumentCrawler:
    """文档爬取器"""

    def __init__(self, url_list_path: str, incremental: bool = True):
        self.urls = load_json(url_list_path)
        if not self.urls:
            raise ValueError(f"URL 列表为空或文件不存在: {url_list_path}")

        self.semaphore = asyncio.Semaphore(CONCURRENCY_LIMIT)
        self.success_count = 0
        self.fail_count = 0
        self.failed_urls = []
        self.skipped_count = 0  # 增量更新跳过的文档数
        self.incremental = incremental

        # 读取现有索引（用于增量更新）
        self.existing_index = self._load_existing_index()
        self.raw_docs_dir = PATHS["raw_docs_dir"]
        ensure_dir(self.raw_docs_dir)

        # 初始化新索引
        self.docs_index = {
            "version": "1.0",
            "total_docs": len(self.urls),
            "created_at": datetime.now().isoformat(),
            "base_url": BASE_URL,
            "incremental_mode": self.incremental,
            "updated_docs": 0,
            "skipped_docs": 0,
            "docs": [],
            "categories": {}
        }

    def _generate_doc_id(self, url: str) -> str:
        """从 URL 生成文档ID"""
        # 提取路径部分，去掉 .html 扩展名，将路径转换为ID
        path = url.replace(BASE_URL, "")
        if path.endswith(".html"):
            path = path[:-5]
        doc_id = path.replace("/", "_").replace("-", "_")
        return doc_id or "shop_index"

    def _save_doc_file(self, doc_id: str, content_hash: str, data: Dict) -> str:
        """保存单个文档到独立文件
        使用Content-Hash作为文件名，便于版本管理和缓存
        """
        # 文件名格式: {content_hash}.html.json
        # 例如: a1b2c3d4e5f67890.html.json
        file_path = os.path.join(self.raw_docs_dir, f"{content_hash}.html.json")
        save_json(data, file_path)
        return file_path

    def _load_existing_index(self) -> Dict:
        """加载现有索引（用于增量更新）"""
        index_path = PATHS["raw_index"]
        if os.path.exists(index_path) and self.incremental:
            logger.info(f"🔍 检测到现有索引，启用增量更新模式")
            return load_json(index_path)
        return {"docs": [], "categories": {}}

    def _get_existing_doc(self, doc_id: str) -> Dict:
        """获取现有文档信息"""
        for doc in self.existing_index.get("docs", []):
            if doc["id"] == doc_id:
                return doc
        return None

    def _calculate_content_hash(self, html: str) -> str:
        """计算HTML内容的哈希值"""
        # 使用MD5（更快），只取前16位用于标识
        return hashlib.md5(html.encode('utf-8')).hexdigest()[:16]

    def _update_index(self, doc_id: str, url_data: Dict, file_path: str,
                     content_length: int, content_hash: str, is_updated: bool):
        """更新文档索引"""
        doc_entry = {
            "id": doc_id,
            "file_path": file_path.replace(os.getcwd() + "/", ""),
            "filename": os.path.basename(file_path),  # ✅ 使用Content-Hash的文件名
            "url": url_data["url"],
            "title": url_data["title"],
            "breadcrumbs": url_data["breadcrumbs"],
            "depth": url_data["depth"],
            "content_length": content_length,
            "content_hash": content_hash,  # ✅ Content-Hash（文件名）
            "last_updated": datetime.now().isoformat(),
            "is_updated": is_updated
        }

        self.docs_index["docs"].append(doc_entry)

        # 统计更新/跳过数量
        if is_updated:
            self.docs_index["updated_docs"] += 1
        else:
            self.docs_index["skipped_docs"] += 1

        # 更新分类统计
        if url_data["breadcrumbs"]:
            category_key = ">".join(url_data["breadcrumbs"][:-1]) if len(url_data["breadcrumbs"]) > 1 else url_data["breadcrumbs"][0]
            if category_key not in self.docs_index["categories"]:
                self.docs_index["categories"][category_key] = {
                    "name": category_key,
                    "count": 0,
                    "docs": []
                }
            self.docs_index["categories"][category_key]["count"] += 1
            self.docs_index["categories"][category_key]["docs"].append(doc_id)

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
                doc_id = self._generate_doc_id(url)

                # 检查是否需要跳过（增量更新）
                if self.incremental:
                    existing_doc = self._get_existing_doc(doc_id)
                    if existing_doc:
                        logger.debug(f"⏭️  跳过（已存在）: {url_data['title']}")
                        # 复制现有文档到新索引
                        self._update_index(
                            doc_id, url_data,
                            existing_doc["file_path"],
                            existing_doc["content_length"],
                            existing_doc["content_hash"],
                            is_updated=False
                        )
                        self.skipped_count += 1
                        return

                logger.info(f"📥 开始抓取: {url_data['title']}")

                # 导航到页面
                await page.goto(url, timeout=PAGE_TIMEOUT)

                # 智能等待正文加载
                await page.wait_for_selector(SELECTORS["doc_content"], timeout=PAGE_TIMEOUT)

                # 添加随机延迟（防反爬）
                await asyncio.sleep(random.uniform(1, 2))

                # 提取 HTML
                html = await page.content()

                # 计算Content-Hash
                content_hash = self._calculate_content_hash(html)

                # 检查内容是否变化（增量更新）
                is_updated = True
                if self.incremental and existing_doc:
                    if content_hash == existing_doc["content_hash"]:
                        logger.info(f"✅ 内容未变化，跳过: {url_data['title']}")
                        self.skipped_count += 1
                        # 复制现有文档到新索引（标记为未更新）
                        self._update_index(
                            doc_id, url_data,
                            existing_doc["file_path"],
                            len(html),
                            content_hash,
                            is_updated=False
                        )
                        return
                    else:
                        logger.info(f"🔄 检测到变化，将更新: {url_data['title']}")

                # 组装数据
                data = {
                    "url": url,
                    "title": url_data["title"],
                    "breadcrumbs": url_data["breadcrumbs"],
                    "depth": url_data["depth"],
                    "raw_html": html,
                    "content_hash": content_hash,  # ✅ 保存Content-Hash
                    "timestamp": datetime.now().isoformat()
                }

                # 保存独立文件（使用Content-Hash作为文件名）
                file_path = self._save_doc_file(doc_id, content_hash, data)

                # 更新索引
                self._update_index(doc_id, url_data, file_path, len(html), content_hash, is_updated)

                self.success_count += 1
                status = "🔄" if is_updated else "⏭️"
                logger.success(f"{status} [{self.success_count}/{len(self.urls)}] 已处理: {url_data['title']}")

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
        logger.info(f"   ✅ 新增/更新: {self.success_count}")
        logger.info(f"   ⏭️  跳过（未变化）: {self.skipped_count}")
        logger.info(f"   ❌ 失败: {self.fail_count}")
        if self.incremental:
            total_processed = self.success_count + self.skipped_count
            logger.info(f"   📈 实际处理: {total_processed}/{len(self.urls)}")
            logger.info(f"   ⚡ 增量更新率: {self.skipped_count/total_processed*100:.2f}%")
        logger.info(f"   成功率: {(self.success_count + self.skipped_count)/len(self.urls)*100:.2f}%")
        logger.info(f"   耗时: {elapsed:.2f} 秒")
        if self.incremental:
            avg_speed = (self.success_count + self.skipped_count) / elapsed
            logger.info(f"   平均速度: {avg_speed:.2f} 页/秒")
        else:
            logger.info(f"   平均速度: {len(self.urls)/elapsed:.2f} 页/秒")
        logger.info("="*60 + "\n")

        # 保存索引文件
        index_path = os.path.join(PATHS["data_dir"], "raw", "index.json")
        save_json(self.docs_index, index_path)
        logger.info(f"📋 文档索引已保存到: {index_path}")

        # 保存失败列表
        if self.failed_urls:
            failed_path = os.path.join(PATHS["data_dir"], "raw", "failed_urls.json")
            save_json(self.failed_urls, failed_path)
            logger.warning(f"⚠️  失败 URL 已保存到: {failed_path}")


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description='微信文档爬虫')
    parser.add_argument('--full', action='store_true',
                       help='强制全量更新（忽略现有索引）')
    args = parser.parse_args()

    incremental = not args.full

    try:
        crawler = DocumentCrawler(PATHS["url_list"], incremental=incremental)
        mode_str = "增量更新" if incremental else "全量更新"
        logger.info(f"🚀 启动爬虫 ({mode_str})")
        asyncio.run(crawler.run())

    except Exception as e:
        logger.error(f"❌ 程序执行失败: {e}")
        raise


if __name__ == "__main__":
    main()
