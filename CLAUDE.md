# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 🎯 Project Overview

**WeChat Shop Docs Crawler** - A data engineering project for building RAG-compatible knowledge bases from WeChat's developer documentation.

This is **NOT a simple web scraper** but a specialized ETL pipeline designed to convert unstructured web documentation into structured, context-rich Markdown data for LLM (RAG) consumption.

### Current Status
- ✅ **Phase 1 (Discovery)**: COMPLETED - 471 unique documentation URLs discovered
- ⏳ **Phase 2 (Crawl)**: Ready to run - fetch raw HTML from all discovered pages
- ⏳ **Phase 3 (Parse)**: Ready to run - convert HTML to RAG-friendly Markdown
- 📍 **Current State**: `tasks/url_list.json` contains 471 discovered documents with complete breadcrumbs

---

## 🏗️ Architecture

### Three-Stage Decoupled Architecture

```
Phase 1: Discovery ────▶ Phase 2: Crawl ────▶ Phase 3: Parse
     │                      │                      │
tasks/url_list.json  ▶  data/raw/docs.jsonl  ▶  data/processed/knowledge_base.jsonl
```

**Data Flow**:
1. **Discovery** (src/discovery.py) - Recursively traverse sidebar tree, extract URLs with breadcrumbs
2. **Crawl** (src/crawler.py) - Fetch raw HTML from all discovered URLs using Playwright
3. **Parse** (src/parser.py) - Clean HTML, convert to Markdown, preserve tables/code blocks

**✅ Key Features**

1. **Content-Hash Based Naming**
   - Phase 2: `{content-hash}.html.json` (e.g., `a1b2c3d4.html.json`)
   - Phase 3: `{content-hash}.html.md` (e.g., `a1b2c3d4.html.md`)
   - ✅ **文件名完全一致**，基于相同content-hash，便于追踪和关联

2. **RAG-Optimized Markdown Format**
   - ✅ **URL引用**: 每个文档在标题下显示完整URL原文链接
   - ✅ **面包屑导航**: 提供层级路径上下文
   - ✅ **清晰分隔符**: 使用 `---` 分隔元数据与正文

### Core Modules

| Module | Purpose | Status |
|--------|---------|--------|
| `src/config.py` | Centralized configuration (URLs, selectors, paths) | ✅ Complete |
| `src/utils.py` | Utilities (logging, file I/O) | ✅ Complete |
| `src/discovery.py` | Sidebar traversal & URL extraction | ✅ Complete |
| `src/crawler.py` | Batch HTML fetching with async concurrency | 🛠️ Ready |
| `src/parser.py` | HTML→Markdown conversion | 🛠️ Ready |

---

## 🛠️ Development Setup

### Environment Prerequisites
- **Python**: 3.12.12 (via Conda environment `wechat-shop-env`)
- **Browser**: Chromium (via Playwright)

### Quick Setup

```bash
# 1. Activate environment
conda activate wechat-shop-env

# 2. Verify Playwright browser is installed
python -m playwright install chromium

# 3. Test imports
python test/test_import.py
```

### Key Dependencies
```yaml
- playwright==1.56.0     # Browser automation
- beautifulsoup4==4.14.2 # HTML parsing
- markdownify==1.2.2     # HTML→Markdown
- loguru                  # Logging
```

---

## 🖥️ Common Commands

### Running Discovery Phase (COMPLETED)

```bash
# Extract URL list from documentation sidebar
python -m src.discovery

# Verify results
cat tasks/url_list.json | jq 'length'  # Should show 471 documents
bash tasks/validation_report.sh
```

### Running Crawl Phase (NEXT)

```bash
# Fetch raw HTML from all discovered URLs
python src/crawler.py

# Check progress
tail -f data/logs/crawler.log
wc -l data/raw/docs.jsonl
```

### Running Parse Phase (FINAL)

```bash
# Convert HTML to Markdown
python src/parser.py

# Verify output
wc -l data/processed/knowledge_base.jsonl
cat data/processed/knowledge_base.jsonl | jq '.[0]' | head -20
```

### Testing Commands

```bash
# Test module imports
python test/test_import.py

# Test Playwright navigation
python test/test_playwright.py

# Debug DOM structure
python test/test_sidebar.py

# Validate breadcrumbs accuracy
python test/test_breadcrumbs.py
```

### Data Inspection

```bash
# View discovered URLs
cat tasks/url_list.json | jq '.[0:3]'

# View层级分布
cat tasks/url_list.json | jq -r '.[].depth' | sort -n | uniq -c

# Check for duplicate URLs
cat tasks/url_list.json | jq -r '.[].url' | sort | uniq -d | wc -l
```

---

## 📊 Data Schema

### Phase 1 Output (tasks/url_list.json)
```json
{
  "url": "https://developers.weixin.qq.com/doc/store/shop/...",
  "title": "文档标题",
  "breadcrumbs": ["层级1", "层级2", "层级3"],
  "depth": 3
}
```

### Phase 2 Output (独立文件: data/raw/docs/)
- **文件名格式**: `{content-hash}.html.json`
- **索引文件**: `data/raw/index.json`

**独立文件内容**:
```json
{
  "url": "...",
  "title": "...",
  "breadcrumbs": [...],
  "raw_html": "<div>...</div>",
  "content_hash": "a1b2c3d4e5f67890",  // ✅ Content-Hash（文件名）
  "timestamp": "2025-11-28T...Z"
}
```

### Phase 3 Output (独立文件: data/processed/docs/)
- **文件名格式**: `{content-hash}.html.md`（✅ 与Phase 2保持一致）
- **索引文件**: `data/processed/index.json`

**独立文件内容**:
```markdown
# {content-hash}.html.md

# 文档标题

> https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_upload_invoice_file.html

**文档路径**: 层级1 > 层级2 > 层级3

---

Markdown content...
```

---

## 🔧 Key Configuration (src/config.py)

**Target Website**:
```python
START_URL = "https://developers.weixin.qq.com/doc/store/shop/"
```

**CSS Selectors** (verified against actual DOM):
```python
SELECTORS = {
    "sidebar": "aside.sidebar",
    "menu_group": ".NavigationLevel > ul > li",
    "folder_title": ".NavigationLevel__parent",
    "sub_menu": ".NavigationLevel__children",
    "nav_link": ".NavigationItem > a",
    "is_closed": ".NavigationLevel--closed",
}
```

**Crawler Settings**:
```python
CONCURRENCY_LIMIT = 5      # Concurrent page fetches
REQUEST_DELAY = (1, 3)     # Random delay between requests (seconds)
PAGE_TIMEOUT = 30000       # Page load timeout (milliseconds)
MAX_RETRIES = 3            # Max retry attempts
```

---

## 🎯 Key Technical Insights

### 1. DOM Structure Discovery
The project successfully identified WeChat's Vue.js-based `TreeNavigation` component structure. Key findings:
- Sidebar uses `.NavigationLevel` classes for hierarchical nesting
- Collapsible folders have `.NavigationLevel--closed` class
- Expand buttons are `.NavigationToggle` elements
- Strict mode violations were resolved using `.first` locator modifier

### 2. Recursive Traversal Algorithm
```python
def _recursive_traverse(self, locator, current_path):
    # Check for NavigationLevel (folders)
    if item.locator(".NavigationLevel").count() > 0:
        # Handle expandable folder
        # 1. Check if closed
        # 2. Click to expand
        # 3. Recursively traverse children
    else:
        # Handle leaf nodes (direct links)
        # Extract URL and build breadcrumbs
```

### 3. URL Deduplication
Multiple sections link to the same document. Implemented check:
```python
if any(u['url'] == full_url for u in self.urls):
    continue  # Skip duplicates
```

### 4. Breadcrumbs Preservation
Critical for RAG context. Each document includes full hierarchical path:
```python
breadcrumbs_text = " > ".join(["API 接口", "商品管理", "获取商品列表"])
```
This enables semantic search with contextual awareness.

---

## 📁 Project Structure

```
wechat-shop-crawler/
├── src/                          # Core source code
│   ├── config.py                 # Global configuration
│   ├── utils.py                  # Utility functions
│   ├── discovery.py              # Phase 1: URL discovery
│   ├── crawler.py                # Phase 2: HTML fetching
│   └── parser.py                 # Phase 3: HTML→Markdown
│
├── test/                         # Test suite
│   ├── test_import.py            # Import validation
│   ├── test_playwright.py        # Navigation tests
│   ├── test_sidebar.py           # DOM structure tools
│   ├── test_breadcrumbs.py       # Breadcrumbs validation
│   └── README.md                 # Test documentation
│
├── tasks/                        # Intermediate files
│   ├── url_list.json             # Phase 1 output (471 docs)
│   ├── day1_summary.md           # Phase 1 completion report
│   └── validation_report.sh      # Data validation script
│
├── data/                         # Data outputs
│   ├── raw/                      # Phase 2 output location
│   ├── processed/                # Phase 3 output location
│   └── logs/                     # Log files
│
├── docs/                         # Documentation
│   ├── Architecture.md           # Technical architecture
│   ├── DevelopmentPlan.md        # Project roadmap
│   └── Note.md                   # Additional notes
│
├── environment.yml               # Conda environment
└── requirements.txt              # Python dependencies
```

---

## 🚀 Next Steps

### Phase 2: Crawl (Immediate Next)
```bash
# Run the crawler to fetch all 471 documents
python src/crawler.py

# Expected output:
# - data/raw/docs.jsonl (raw HTML for each document)
# - tasks/failed_urls.json (if any pages fail)
# - Progress logs in data/logs/crawler.log
```

### Phase 3: Parse (After Crawl Completes)
```bash
# Convert all HTML to Markdown
python src/parser.py

# Expected output:
# - data/processed/knowledge_base.jsonl (RAG-ready data)
```

### Quality Assurance
- **Phase 1**: ✅ 100% complete, 471 URLs discovered
- **Phase 2**: Monitor success rate (target: >95%)
- **Phase 3**: Verify Markdown quality (tables, code blocks, formatting)

---

## 🔍 Troubleshooting

### Issue: Import Errors
```bash
# Solution: Ensure correct path configuration
python test/test_import.py
```

### Issue: Playwright Browser Missing
```bash
# Solution: Install browser
python -m playwright install chromium
```

### Issue: Selector Not Found
```bash
# Solution: Debug DOM structure
python test/test_sidebar.py
# Check data/logs/sidebar_structure.png
```

### Issue: Low Success Rate in Crawl
- Check `tasks/failed_urls.json` for problematic pages
- Increase `REQUEST_DELAY` in `src/config.py`
- Verify network connectivity

---

## 📚 Additional Resources

- **Architecture**: See `docs/Architecture.md` for detailed system design
- **Roadmap**: See `docs/DevelopmentPlan.md` for complete project timeline
- **Test Documentation**: See `test/README.md` for testing guidelines
- **Phase 1 Report**: See `tasks/day1_summary.md` for completion metrics

---

## 🎯 Critical Success Metrics

| Metric | Target | Phase 1 Result |
|--------|--------|----------------|
| URL Coverage | 100% | ✅ 471/471 |
| Duplicate URLs | 0 | ✅ 0 |
| Breadcrumbs Accuracy | >95% | ✅ 100% |
| Crawl Success Rate | >95% | ⏳ Pending |
| Markdown Quality | Perfect | ⏳ Pending |

---

**Last Updated**: 2025-11-28
**Phase 1 Status**: ✅ COMPLETE
**Next Phase**: Phase 2 - Crawl (Ready to execute)
