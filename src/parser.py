"""
阶段三：数据清洗器 (ETL Pipeline)
职责：将独立HTML文件清洗并转换为RAG友好的Markdown格式
"""

from typing import Dict, List
from bs4 import BeautifulSoup
from markdownify import markdownify as md
from loguru import logger
from src.config import PATHS
from src.utils import load_json, save_json, ensure_dir
import uuid
from datetime import datetime
import os
from pathlib import Path


class DocumentParser:
    """文档解析器"""

    def __init__(self):
        self.success_count = 0
        self.fail_count = 0
        self.docs_index = {
            "version": "1.0",
            "total_docs": 0,
            "created_at": datetime.now().isoformat(),
            "base_url": "",
            "processed_docs": [],
            "categories": {}
        }
        self.processed_docs_dir = PATHS["processed_docs_dir"]
        ensure_dir(self.processed_docs_dir)

    def _clean_html(self, html: str) -> str:
        """
        清洗 HTML，移除噪声标签

        Args:
            html: 原始 HTML 字符串

        Returns:
            清洗后的 HTML 字符串
        """
        soup = BeautifulSoup(html, 'html.parser')

        # 移除噪声标签
        for tag in soup(['script', 'style', 'footer', 'nav', 'aside', 'header']):
            tag.decompose()

        # 移除特定 class 或 id 的元素
        for selector in ['.ad', '.sidebar', '.comment', '.related']:
            for elem in soup.select(selector):
                elem.decompose()

        return str(soup)

    def _extract_table(self, table) -> str:
        """
        将 HTML 表格转换为 Markdown 表格

        Args:
            table: BeautifulSoup 的 table 标签

        Returns:
            Markdown 格式的表格字符串
        """
        # 获取表头
        headers = []
        header_row = table.find('thead')
        if header_row:
            for th in header_row.find_all(['th', 'td']):
                headers.append(th.get_text(strip=True))
        else:
            # 如果没有 thead，使用第一行作为表头
            first_row = table.find('tr')
            if first_row:
                for th in first_row.find_all(['th', 'td']):
                    headers.append(th.get_text(strip=True))

        if not headers:
            return ""

        # 构建 Markdown 表格
        markdown_lines = []
        markdown_lines.append("| " + " | ".join(headers) + " |")
        markdown_lines.append("| " + " | ".join(["---"] * len(headers)) + " |")

        # 处理数据行
        rows = table.find_all('tr')[1:]  # 跳过表头
        for row in rows:
            cells = [td.get_text(strip=True) for td in row.find_all(['td', 'th'])]
            if cells:
                # 补齐单元格数量
                while len(cells) < len(headers):
                    cells.append("")
                markdown_lines.append("| " + " | ".join(cells[:len(headers)]) + " |")

        return "\n".join(markdown_lines)

    def _convert_to_markdown(self, html: str) -> str:
        """
        将 HTML 转换为 Markdown

        Args:
            html: 清洗后的 HTML

        Returns:
            Markdown 文本
        """
        soup = BeautifulSoup(html, 'html.parser')

        # 处理表格
        for table in soup.find_all('table'):
            table_markdown = self._extract_table(table)
            table.replace_with(f"\n{table_markdown}\n")

        # 处理代码块
        for code in soup.find_all('code'):
            parent = code.parent
            if parent and parent.name == 'pre':
                # 保留代码块的格式
                lang = code.get('class', [''])[0] if code.get('class') else ''
                code_text = code.get_text()
                parent.replace_with(f"\n```{lang}\n{code_text}\n```\n")

        # 转换为 Markdown
        markdown = md(str(soup), heading_style="ATX")

        return markdown

    def _build_breadcrumbs_text(self, breadcrumbs: List[str]) -> str:
        """
        构建面包屑文本

        Args:
            breadcrumbs: 面包屑列表

        Returns:
            格式化的面包屑文本
        """
        return " > ".join(breadcrumbs)

    def _generate_doc_id(self, url: str, title: str) -> str:
        """生成文档ID"""
        from src.config import BASE_URL
        path = url.replace(BASE_URL, "")
        if path.endswith(".html"):
            path = path[:-5]
        doc_id = path.replace("/", "_").replace("-", "_")
        return doc_id or "shop_index"

    def _update_index(self, doc_id: str, raw_doc: Dict, processed_data: Dict):
        """更新处理后索引"""
        # ✅ 使用Content-Hash作为文件名，与crawler保持一致
        content_hash = raw_doc.get("content_hash", doc_id)
        doc_entry = {
            "id": doc_id,
            "filename": f"{content_hash}.html.md",
            "raw_doc_id": raw_doc.get("id", ""),
            "url": raw_doc["url"],
            "title": raw_doc["title"],
            "breadcrumbs": raw_doc["breadcrumbs"],
            "breadcrumbs_text": processed_data["breadcrumbs_text"],
            "depth": raw_doc["depth"],
            "content_length": len(processed_data["content_md"]),
            "content_hash": content_hash,
            "last_processed": datetime.now().isoformat(),
        }

        self.docs_index["processed_docs"].append(doc_entry)

        # 更新分类统计
        if raw_doc["breadcrumbs"]:
            category_key = ">".join(raw_doc["breadcrumbs"][:-1]) if len(raw_doc["breadcrumbs"]) > 1 else raw_doc["breadcrumbs"][0]
            if category_key not in self.docs_index["categories"]:
                self.docs_index["categories"][category_key] = {
                    "name": category_key,
                    "count": 0,
                    "docs": []
                }
            self.docs_index["categories"][category_key]["count"] += 1
            self.docs_index["categories"][category_key]["docs"].append(doc_id)

    def process_document(self, raw_doc: Dict) -> bool:
        """
        处理单个文档

        Args:
            raw_doc: 原始文档数据（从独立文件中读取）

        Returns:
            是否处理成功
        """
        try:
            # 生成文档ID
            doc_id = self._generate_doc_id(raw_doc["url"], raw_doc["title"])

            # 清洗 HTML
            clean_html = self._clean_html(raw_doc["raw_html"])

            # 转换为 Markdown
            markdown = self._convert_to_markdown(clean_html)

            # 构建面包屑文本
            breadcrumbs_text = self._build_breadcrumbs_text(raw_doc["breadcrumbs"])

            # 构建增强的文档内容（包含上下文）
            enhanced_content = f"# {raw_doc['title']}\n\n"
            enhanced_content += f"> {raw_doc['url']}\n\n"  # ✅ 添加原文URL引用
            enhanced_content += f"**文档路径**: {breadcrumbs_text}\n\n"
            enhanced_content += "---\n\n"
            enhanced_content += markdown

            # ✅ 使用Content-Hash作为文件名，与crawler保持一致
            content_hash = raw_doc.get("content_hash", doc_id)

            # 组装最终数据
            processed_data = {
                "id": str(uuid.uuid4()),
                "url": raw_doc["url"],
                "doc_title": raw_doc["title"],
                "breadcrumbs_text": breadcrumbs_text,
                "content_md": enhanced_content,
                "metadata": {
                    "version": "1.0",
                    "timestamp": datetime.now().isoformat(),
                    "source": "wechat_docs",
                    "content_length": len(enhanced_content),
                    "is_api_doc": "API" in raw_doc["title"] or "接口" in raw_doc["title"],
                    "content_hash": content_hash  # ✅ 保存content-hash到metadata
                }
            }

            # 保存独立Markdown文件（使用Content-Hash作为文件名）
            markdown_file = os.path.join(self.processed_docs_dir, f"{content_hash}.html.md")
            with open(markdown_file, 'w', encoding='utf-8') as f:
                f.write(enhanced_content)

            # 更新索引
            self._update_index(doc_id, raw_doc, processed_data)

            self.success_count += 1
            logger.success(f"✅ [{self.success_count}] 已处理: {raw_doc['title']}")

            return True

        except Exception as e:
            self.fail_count += 1
            logger.error(f"❌ [{self.fail_count}] 处理失败: {raw_doc.get('title', 'Unknown')} | {e}")
            return False

    def _load_raw_docs(self) -> List[Dict]:
        """加载原始文档（从独立文件中）"""
        # 读取索引文件
        index_path = PATHS["raw_index"]
        raw_index = load_json(index_path)

        if not raw_index:
            logger.error(f"❌ 原始数据索引不存在或为空: {index_path}")
            return []

        # 加载所有原始文档
        raw_docs = []
        for doc_entry in raw_index["docs"]:
            file_path = doc_entry["file_path"]
            if Path(file_path).exists():
                raw_doc = load_json(file_path)
                if raw_doc:
                    raw_docs.append(raw_doc)

        logger.info(f"📥 从索引中加载了 {len(raw_docs)} 个原始文档")
        return raw_docs

    def run(self):
        """主处理流程"""
        logger.info("🚀 开始数据清洗流程...")

        # 加载原始数据
        raw_docs = self._load_raw_docs()
        if not raw_docs:
            logger.error("❌ 没有找到可处理的原始文档")
            return

        self.docs_index["total_docs"] = len(raw_docs)
        self.docs_index["base_url"] = "https://developers.weixin.qq.com/doc/store/shop/"

        # 处理每个文档
        for raw_doc in raw_docs:
            self.process_document(raw_doc)

        # 保存处理后索引
        index_path = PATHS["processed_index"]
        save_json(self.docs_index, index_path)
        logger.info(f"📋 处理后索引已保存到: {index_path}")

        # 输出统计
        logger.info("\n" + "="*60)
        logger.info(f"📊 清洗统计:")
        logger.info(f"   总文档数: {len(raw_docs)}")
        logger.info(f"   ✅ 成功: {self.success_count}")
        logger.info(f"   ❌ 失败: {self.fail_count}")
        logger.info(f"   成功率: {self.success_count/len(raw_docs)*100:.2f}%")
        logger.info(f"   📁 输出目录: {self.processed_docs_dir}")
        logger.info(f"   📋 索引文件: {index_path}")
        logger.info("="*60 + "\n")


def main():
    """主函数"""
    try:
        parser = DocumentParser()
        parser.run()

    except Exception as e:
        logger.error(f"❌ 程序执行失败: {e}")
        raise


if __name__ == "__main__":
    main()
