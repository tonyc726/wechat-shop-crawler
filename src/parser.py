"""
阶段三：数据清洗器 (ETL Pipeline)
职责：将 HTML 清洗并转换为 RAG 友好的 Markdown 格式
"""

from typing import Dict, List
from bs4 import BeautifulSoup
from markdownify import markdownify as md
from loguru import logger
from src.config import PATHS
from src.utils import read_jsonl, append_jsonl
import uuid
from datetime import datetime


class DocumentParser:
    """文档解析器"""

    def __init__(self):
        self.success_count = 0
        self.fail_count = 0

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

    def process_document(self, raw_data: Dict) -> Dict:
        """
        处理单个文档

        Args:
            raw_data: 原始文档数据

        Returns:
            清洗后的文档数据
        """
        try:
            # 清洗 HTML
            clean_html = self._clean_html(raw_data["raw_html"])

            # 转换为 Markdown
            markdown = self._convert_to_markdown(clean_html)

            # 构建面包屑文本
            breadcrumbs_text = self._build_breadcrumbs_text(raw_data["breadcrumbs"])

            # 构建增强的文档内容（包含上下文）
            enhanced_content = f"# {raw_data['title']}\n\n"
            enhanced_content += f"**文档路径**: {breadcrumbs_text}\n\n"
            enhanced_content += "---\n\n"
            enhanced_content += markdown

            # 组装最终数据
            processed_data = {
                "id": str(uuid.uuid4()),
                "url": raw_data["url"],
                "doc_title": raw_data["title"],
                "breadcrumbs_text": breadcrumbs_text,
                "content_md": enhanced_content,
                "metadata": {
                    "version": "1.0",
                    "timestamp": datetime.now().isoformat(),
                    "source": "wechat_docs",
                    "content_length": len(enhanced_content),
                    "is_api_doc": "API" in raw_data["title"] or "接口" in raw_data["title"]
                }
            }

            self.success_count += 1
            logger.success(f"✅ [{self.success_count}] 已处理: {raw_data['title']}")

            return processed_data

        except Exception as e:
            self.fail_count += 1
            logger.error(f"❌ [{self.fail_count}] 处理失败: {raw_data.get('title', 'Unknown')} | {e}")
            return None

    def run(self):
        """主处理流程"""
        logger.info("🚀 开始数据清洗流程...")

        # 读取原始数据
        raw_docs = read_jsonl(PATHS["raw_data"])
        if not raw_docs:
            logger.error(f"❌ 原始数据文件不存在或为空: {PATHS['raw_data']}")
            return

        logger.info(f"📥 加载了 {len(raw_docs)} 个原始文档")

        # 处理每个文档
        for raw_data in raw_docs:
            processed = self.process_document(raw_data)
            if processed:
                append_jsonl(processed, PATHS["processed_data"])

        # 输出统计
        logger.info("\n" + "="*60)
        logger.info(f"📊 清洗统计:")
        logger.info(f"   总文档数: {len(raw_docs)}")
        logger.info(f"   成功: {self.success_count}")
        logger.info(f"   失败: {self.fail_count}")
        logger.info(f"   成功率: {self.success_count/len(raw_docs)*100:.2f}%")
        logger.info(f"   输出文件: {PATHS['processed_data']}")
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
