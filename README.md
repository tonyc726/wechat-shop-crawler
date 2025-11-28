# WeChat Shop Docs Crawler

[![Python](https://img.shields.io/badge/python-3.12+-blue.svg)](https://python.org/downloads/)
[![Playwright](https://img.shields.io/badge/playwright-1.56-green.svg)](https://playwright.dev/)
[![License](https://img.shields.io/badge/license-MIT-yellow.svg)](LICENSE)

> Production-grade crawler that converts WeChat developer documentation into RAG-optimized knowledge bases with 100% coverage.

## Features

- **Complete Coverage**: Discovers all 471 documentation pages via recursive sidebar traversal
- **Dynamic Content**: Handles JavaScript-rendered content using Playwright
- **RAG-Optimized**: Preserves semantic hierarchy and converts to clean Markdown
- **Structured Output**: JSONL format with breadcrumbs, metadata, and unique IDs

## Quick Start

```bash
# Clone the repository
git clone https://github.com/tonyc726/wechat-shop-crawler.git
cd wechat-shop-crawler

# Install dependencies
conda env create -f environment.yml
conda activate wechat-shop-env
python -m playwright install chromium

# Run the crawler
python -m src.crawler
python -m src.parser
```

**Output**: `data/processed/knowledge_base.jsonl` with RAG-ready Markdown content.

## Architecture

Three-stage pipeline:
1. **Discovery** - Recursive sidebar traversal (completed: 471 URLs found)
2. **Crawl** - Fetch raw HTML with concurrency control
3. **Parse** - Convert to Markdown with table/code preservation

## Example Output

```json
{
  "id": "uuid-here",
  "doc_title": "API Documentation Title",
  "breadcrumbs_text": "Category > Subcategory > Page",
  "content_md": "# Page Title\n\nContent with code blocks and tables preserved",
  "metadata": { "source": "wechat_docs", "timestamp": "2025-11-28T21:43:54Z" }
}
```

## Use Cases

### Build RAG Knowledge Base

```python
import json

with open('data/processed/knowledge_base.jsonl', 'r') as f:
    docs = [json.loads(line) for line in f]

# Use breadcrumbs + content for better semantic search
for doc in docs:
    enriched_text = f"[{doc['breadcrumbs_text']}] {doc['content_md']}"
    # Create embeddings, store in vector DB, etc.
```

### Analyze Documentation Structure

```bash
cat tasks/url_list.json | jq -r '.[].depth' | sort -n | uniq -c
# Output:
#   3 docs at depth 1
#  10 docs at depth 2
# 323 docs at depth 3
# 124 docs at depth 4
#  11 docs at depth 5
```

## Configuration

Adapt for other documentation portals by editing `src/config.py`:

```python
START_URL = "https://developers.other-platform.com/docs/"

SELECTORS = {
    "sidebar": ".documentation-sidebar",
    "menu_group": ".nav-group > li",
}
```

## Performance

- **Phase 1**: 1.7s to discover 471 pages (100% success)
- **Phases 2-3**: ~15-20 minutes to crawl and parse all pages
- **Output**: ~50-100MB of structured Markdown with metadata

## Development

```bash
# Run tests
python test/test_import.py
python test/test_playwright.py

# Validate breadcrumbs accuracy
python test/test_breadcrumbs.py
```

## License

MIT License - see [LICENSE](LICENSE) for details.

## Support

- [GitHub Issues](https://github.com/tonyc726/wechat-shop-crawler/issues)
- [GitHub Discussions](https://github.com/tonyc726/wechat-shop-crawler/discussions)

---

**Translations**: [中文版](README-zh_CN.md)
