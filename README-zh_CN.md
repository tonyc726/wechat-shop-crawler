# 微信小店文档爬虫

[![Python](https://img.shields.io/badge/python-3.12+-blue.svg)](https://python.org/downloads/)
[![Playwright](https://img.shields.io/badge/playwright-1.56-green.svg)](https://playwright.dev/)
[![License](https://img.shields.io/badge/license-MIT-yellow.svg)](LICENSE)

> 企业级爬虫系统，将微信官方开发者文档转换为面向 RAG 优化的知识库，实现 100% 覆盖率。

## 特性

- **完整覆盖**：通过递归侧边栏遍历发现全部 471 个文档页面
- **动态内容**：使用 Playwright 处理 JavaScript 渲染内容
- **RAG 优化**：保留语义层级并转换为干净的 Markdown
- **结构化输出**：JSONL 格式，包含面包屑导航、元数据和唯一 ID

## 快速开始

```bash
# 克隆仓库
git clone https://github.com/tonyc726/wechat-shop-crawler.git
cd wechat-shop-crawler

# 安装依赖
conda env create -f environment.yml
conda activate wechat-shop-env
python -m playwright install chromium

# 运行爬虫
python -m src.crawler
python -m src.parser
```

**输出**：`data/processed/knowledge_base.jsonl` 包含 RAG 就绪的 Markdown 内容。

## 架构

三阶段流水线：
1. **发现** - 递归侧边栏遍历（已完成：发现 471 个 URL）
2. **抓取** - 使用并发控制获取原始 HTML
3. **解析** - 转换为 Markdown，保留表格和代码块

## 输出示例

```json
{
  "id": "uuid-here",
  "doc_title": "API 文档标题",
  "breadcrumbs_text": "分类 > 子分类 > 页面",
  "content_md": "# 页面标题\n\n内容，保留代码块和表格",
  "metadata": { "source": "wechat_docs", "timestamp": "2025-11-28T21:43:54Z" }
}
```

## 使用场景

### 构建 RAG 知识库

```python
import json

with open('data/processed/knowledge_base.jsonl', 'r') as f:
    docs = [json.loads(line) for line in f]

# 结合面包屑和内容以获得更好的语义搜索
for doc in docs:
    enriched_text = f"[{doc['breadcrumbs_text']}] {doc['content_md']}"
    # 创建嵌入向量，存储到向量数据库等
```

### 分析文档结构

```bash
cat tasks/url_list.json | jq -r '.[].depth' | sort -n | uniq -c
# 输出：
#   3 个深度为 1 的文档
#  10 个深度为 2 的文档
# 323 个深度为 3 的文档
# 124 个深度为 4 的文档
#  11 个深度为 5 的文档
```

## 配置

通过编辑 `src/config.py` 可适配其他文档门户：

```python
START_URL = "https://developers.other-platform.com/docs/"

SELECTORS = {
    "sidebar": ".documentation-sidebar",
    "menu_group": ".nav-group > li",
}
```

## 性能

- **阶段一**：1.7 秒发现 471 个页面（100% 成功率）
- **阶段二-三**：约 15-20 分钟抓取和解析所有页面
- **输出**：约 50-100MB 结构化 Markdown 和元数据

## 开发

```bash
# 运行测试
python test/test_import.py
python test/test_playwright.py

# 验证面包屑准确率
python test/test_breadcrumbs.py
```

## 许可证

MIT 许可证 - 查看 [LICENSE](LICENSE) 了解详情。

## 支持

- [GitHub Issues](https://github.com/tonyc726/wechat-shop-crawler/issues)
- [GitHub Discussions](https://github.com/tonyc726/wechat-shop-crawler/discussions)

---

**Translations**: [English Version](README.md)
