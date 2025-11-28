# 微信小店开发文档爬虫与 RAG 知识库构建技术架构书

**文档版本**: v2.0
**最后更新**: 2025-11-28

---

## 1. 项目背景与目标

### 1.1 项目定位

这是一个**面向 RAG (检索增强生成) 场景的数据工程项目**，而非简单的脚本爬虫。

**目标对象**: 微信小店官方开发文档 (SPA 单页应用/动态渲染)。

**核心目标**: 构建一个自动化管道，将非结构化的网页文档转化为结构化、带有上下文语义的 Markdown 数据，供 LLM (RAG) 知识库索引使用。

### 1.2 关键指标 (KPI)

- **完整性**: 100% 覆盖左侧目录树所有层级节点
- **可读性**: 将 HTML 表格完美转换为 Markdown 表格，保留代码块格式
- **上下文**: 每个文档块必须包含完整的面包屑导航 (Breadcrumbs)，例如 `API列表 > 基础能力 > 获取凭证`

---

## 2. 技术架构设计

### 2.1 三阶段解耦架构

我们将项目拆分为三个解耦的阶段 (Stages)，每个阶段产出独立的文件，方便调试和断点续传。

```mermaid
graph LR
    A[阶段一: 发现 Discovery] -->|产出 URL 列表| B(阶段二: 抓取 Fetch)
    B -->|产出 Raw HTML| C{阶段三: 清洗 ETL}
    C -->|产出 Knowledge Base| D[RAG 数据库]

    subgraph "Phase 1: 目录解析"
    direction TB
    A1[Playwright 浏览器] --> A2[递归扫描目录树]
    A2 --> A3[tasks/url_list.json]
    end

    subgraph "Phase 2: 内容获取"
    direction TB
    B1[读取 URL 列表] --> B2[Playwright 渲染正文]
    B2 --> B3[data/raw/docs.jsonl]
    end

    subgraph "Phase 3: 数据清洗"
    direction TB
    C1[读取 Raw HTML] --> C2[BeautifulSoup 解析]
    C2 --> C3[HTML转Markdown]
    C3 --> C4[data/processed/kb.jsonl]
    end
```

### 2.2 总体数据流向

```mermaid
graph TD
    A[入口 URL] --> B(目录解析器 Discovery Engine)
    B -->|生成任务队列| C{任务调度器 Scheduler}
    C -->|分发 URL| D[页面渲染器 Content Fetcher]
    D -->|Playwright 渲染 DOM| E[内容提取器 Extractor]
    E -->|HTML 清洗/Markdown 转换| F[数据清洗管道 ETL]
    F -->|结构化 JSONL| G[持久化存储 Storage]
    G -->|验证完整性| H[RAG 预处理 (Chunking)]
```

### 2.3 核心模块详细定义

#### A. 目录解析器 (Discovery Engine)

**职责**: 解决"我需要爬什么"的问题。

**策略**:

- 初始化 Playwright 浏览器（Headless=False，方便调试）
- 加载首页，定位左侧 Sidebar DOM (`.doc-sidebar` 或类似容器)
- 递归逻辑: 检测目录节点是否折叠 -> 模拟点击展开 -> 抓取子节点 -> 重复直至叶子节点

**输出**: 这里的输出不仅是 URL，而是一个元数据对象：

```json
{
  "url": "https://...",
  "title": "获取 Access Token",
  "breadcrumbs": ["API 管理", "基础能力", "调用凭证"],
  "depth": 3
}
```

**输出文件**: `tasks/url_list.json`

#### B. 页面渲染器 (Content Fetcher)

**职责**: 解决"CSR 动态加载"的问题。

**工具**: Playwright (Python)

**策略**:

- **并发控制**: 使用 `asyncio.Semaphore(5)` 限制同时打开 5 个页面，避免触发 WAF (Web Application Firewall)
- **智能等待**: 弃用死板的 `time.sleep`，使用 `await page.wait_for_selector('.doc-content')` 确保正文渲染完毕
- **容错机制**: 如果失败，记录到错误日志，不中断主流程
- **防反爬**:
  - User-Agent 轮换
  - 必要时注入 `navigator.webdriver = undefined` 脚本

**输入文件**: `tasks/url_list.json`
**输出文件**: `data/raw/docs.jsonl` (追加写入)

> **JSONL 优势**: 写一行存一行，程序崩溃不会丢失前面已抓取的数据。

#### C. 数据清洗管道 (ETL Pipeline)

**职责**: 解决"HTML 到 LLM 可读文本"的转换。

**工具**: BeautifulSoup4 + html2text 或 markdownify

**处理流程**:

1. **降噪**: 移除 `<script>`, `<style>`, `<footer>`, `<nav>` 等无关标签
2. **表格处理**: 遍历 `<table>` 标签，将其转换为 Markdown Table 字符串
3. **代码块**: 必须保留 `<pre><code>` 标签内的编程语言标识，转换为 Markdown 的 code block
4. **格式转换**: 使用 html2text 或 markdownify 将剩余 HTML 转为 Markdown
5. **元数据组装**: 将 breadcrumbs 拼接到正文头部，增强语义

**输入文件**: `data/raw/docs.jsonl`
**输出文件**: `data/processed/knowledge_base.jsonl`

---

## 3. 工程目录结构

作为 Python 新手，保持良好的目录结构能避免很多模块导入错误。请严格按照以下结构创建项目：

```
wechat-shop-crawler/
├── data/                        # [数据层] 存放所有爬取数据，该目录不提交到 Git
│   ├── raw/                     # 存放阶段二生成的原始 HTML 数据 (.jsonl)
│   ├── processed/               # 存放阶段三处理后的 Markdown 数据 (.jsonl)
│   └── logs/                    # 存放程序运行日志 (.log)
├── src/                         # [代码层] 核心源代码
│   ├── __init__.py              # 使 src 成为一个 Python 包
│   ├── config.py                # 全局配置文件 (URL, 超时设置, 选择器配置)
│   ├── discovery.py             # 阶段一脚本：解析目录，生成任务列表
│   ├── crawler.py               # 阶段二脚本：根据列表抓取内容
│   ├── parser.py                # 阶段三脚本：HTML 清洗与格式化
│   └── utils.py                 # 工具库 (日志配置, 文件读写助手)
├── tasks/                       # [任务层] 存放中间过程文件
│   └── url_list.json            # 阶段一的产出物，阶段二的输入物
├── docs/                        # [文档层] 项目文档
│   └── Architecture.md          # 技术架构文档
├── environment.yml              # Conda 环境依赖导出文件
├── requirements.txt             # Pip 依赖列表
├── .gitignore                   # Git 忽略配置
├── NOTE.md                      # 项目笔记
└── README.md                    # 项目说明书
```

### 关键文件说明

| 文件名             | 职责描述                                                           |
| ------------------ | ------------------------------------------------------------------ |
| `src/config.py`    | 集中管理常量，如 `START_URL`，`SELECTORS` (CSS 选择器)，避免硬编码 |
| `src/discovery.py` | 负责"找路"。只管把所有文档的 URL 和层级关系找出来，不下载正文      |
| `src/crawler.py`   | 负责"搬运"。读取 URL，下载网页 HTML，不进行复杂的清洗逻辑          |
| `src/parser.py`    | 负责"加工"。纯 CPU 计算任务，将 HTML 转化为 RAG 需要的 Markdown    |
| `src/utils.py`     | 提供日志配置、文件读写等通用工具函数                               |

---

## 4. 数据模型设计 (Schema)

### 4.1 阶段一产出 (URL 列表)

文件: `tasks/url_list.json`

```json
[
  {
    "url": "https://developers.weixin.qq.com/doc/store/shop/...",
    "title": "获取Token",
    "breadcrumbs": ["API 列表", "基础能力"],
    "depth": 2
  }
]
```

### 4.2 阶段二产出 (原始 HTML)

文件: `data/raw/docs.jsonl`

```json
{
  "url": "https://developers.weixin.qq.com/doc/store/shop/...",
  "title": "获取调用凭证",
  "breadcrumbs": ["API 列表", "基础能力", "获取调用凭证"],
  "raw_html": "<div class='doc-content'>...</div>",
  "timestamp": "2025-11-28T10:00:00Z"
}
```

### 4.3 阶段三产出 (最终知识库)

文件: `data/processed/knowledge_base.jsonl`

这是我们最终交付给 RAG 系统的每一条数据的格式：

```json
{
  "id": "uuid_v4_string",
  "url": "https://developers.weixin.qq.com/doc/store/shop/...",
  "doc_title": "获取调用凭证",
  "breadcrumbs_text": "API 列表 > 基础能力 > 获取调用凭证",
  "content_md": "# 获取调用凭证\n\n## 接口说明...",
  "metadata": {
    "version": "1.0",
    "timestamp": "2025-11-28T10:00:00Z",
    "source": "wechat_docs",
    "content_length": 1500,
    "is_api_doc": true
  }
}
```

**字段说明**:

- `id`: 唯一标识符，使用 UUID v4
- `breadcrumbs_text`: 用于增强向量检索的语义上下文
- `content_md`: RAG 系统直接输入的 Markdown 内容
- `metadata.is_api_doc`: 标记文档类型，用于后续的差异化处理策略

---

## 5. 核心执行逻辑与代码规划

### 5.1 阶段一：发现 (src/discovery.py)

**输入**: 首页 URL

**逻辑**:

1. 启动 Playwright (Headless=False，方便调试)
2. 定位左侧目录容器 (`.doc-sidebar` 或类似)
3. 递归算法:
   - 找到当前层级的所有 `<li>`
   - 如果是文件夹且折叠，点击展开
   - 如果是文件，提取 `href` 和 `title`，记录当前的面包屑路径

**输出**: `tasks/url_list.json`

**关键代码片段**:

```python
from playwright.sync_api import sync_playwright
from loguru import logger

def discover_urls(start_url: str) -> list:
    """递归发现所有文档 URL"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(start_url)

        # 等待侧边栏加载
        page.wait_for_selector('.doc-sidebar')

        # TODO: 实现递归展开逻辑

    return url_list
```

### 5.2 阶段二：抓取 (src/crawler.py)

**输入**: `tasks/url_list.json`

**逻辑**:

1. 读取 URL 列表
2. 并发控制: 使用 `asyncio.Semaphore(5)` 限制同时打开 5 个页面
3. 智能等待: `await page.wait_for_selector('.doc-content')`
4. 容错: 失败记录到错误日志，不中断主流程

**输出**: `data/raw/docs.jsonl` (追加写入)

**关键代码片段**:

```python
import asyncio
from playwright.async_api import async_playwright

async def fetch_page(url: str, semaphore: asyncio.Semaphore):
    """抓取单个页面内容"""
    async with semaphore:
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            page = await browser.new_page()

            try:
                await page.goto(url)
                await page.wait_for_selector('.doc-content')
                html = await page.content()
                # 保存到 JSONL
            except Exception as e:
                logger.error(f"Failed to fetch {url}: {e}")
            finally:
                await browser.close()
```

### 5.3 阶段三：清洗 (src/parser.py)

**输入**: `data/raw/docs.jsonl`

**逻辑**:

1. **降噪**: 移除 `<script>`, `<style>`, `<footer>`, `<nav>` 等无关标签
2. **表格处理**: 将 `<table>` 转换为 Markdown Table
3. **格式转换**: 使用 `html2text` 或 `markdownify`
4. **元数据组装**: 将 breadcrumbs 拼接到正文头部

**输出**: `data/processed/knowledge_base.jsonl`

**关键代码片段**:

```python
from bs4 import BeautifulSoup
from markdownify import markdownify as md

def clean_html(raw_html: str) -> str:
    """清洗 HTML 并转换为 Markdown"""
    soup = BeautifulSoup(raw_html, 'html.parser')

    # 移除噪声标签
    for tag in soup(['script', 'style', 'footer', 'nav']):
        tag.decompose()

    # 转换为 Markdown
    markdown = md(str(soup), heading_style="ATX")

    return markdown
```

---

## 6. 实施规划 (Roadmap)

### 阶段一：原型验证 (Day 1)

**目标**: 跑通 Playwright 环境，成功解析左侧目录树

**任务**:

- 环境搭建 (Python, Playwright install)
- 编写 Discovery 脚本，能够打印出所有文档的 URL 和层级路径
- 验证页面动态加载机制，确定正文 DOM 的 CSS Selector

**验收标准**: 能够生成完整的 `tasks/url_list.json` 文件

### 阶段二：全量爬取与存储 (Day 2)

**目标**: 获取所有页面的原始内容 (Raw HTML)

**任务**:

- 实现生产者-消费者模型：目录解析器生产 URL，下载器消费 URL
- 实现错误重试机制 (Exponential Backoff)
- 将 Raw HTML 存入本地 JSONL 文件

**验收标准**: `data/raw/docs.jsonl` 包含所有文档的原始 HTML

### 阶段三：清洗与格式化 (Day 3) - 最关键步骤

**目标**: HTML -> Clean Markdown

**任务**:

- 开发 HTMLParser 类
- 重点攻克：复杂表格转 Markdown、多层级标题标准化
- 人工抽检：随机抽取 10 篇文档（包含 API、指南、公告），对比原文和 Markdown

**验收标准**: Markdown 格式完美，表格清晰可读

### 阶段四：RAG 适配与交付 (Day 4)

**目标**: 数据分块与最终交付

**任务**:

- 基于 Markdown 结构（H1, H2）进行 Text Split
- 将 Breadcrumbs 合并入文本块中（例如："在[API 管理/基础能力]中，获取 Access Token 的方法是..."）
- 交付最终数据集 `data/processed/knowledge_base.jsonl`

---

## 7. 研发规范与环境配置

### 7.1 环境管理 (Conda)

**永远不要直接使用系统自带的 Python。**

```bash
# 初始化环境
conda create -n wechat-crawler python=3.10
conda activate wechat-crawler

# 安装依赖
pip install playwright beautifulsoup4 requests html2text loguru markdownify tqdm

# 必装浏览器驱动
playwright install
```

### 7.2 日志规范

**不要在代码里到处用 `print()`。**

在 `src/utils.py` 中配置 `loguru`，并在代码中使用：

```python
from loguru import logger

# 错误用法
# print("开始抓取...")

# 正确用法
logger.info(f"开始抓取页面: {url}")
logger.error(f"页面加载超时: {url}")
logger.success(f"成功抓取: {url}")
```

### 7.3 版本控制 (.gitignore)

创建 `.gitignore` 文件，**千万不要把抓取下来的大量数据提交到 GitHub**：

```gitignore
# Python
__pycache__/
*.pyc
*.pyo
*.pyd
.Python

# 环境
.env
.venv
env/
venv/

# IDE
.vscode/
.idea/
*.swp
*.swo
.DS_Store

# 数据文件（重要！）
/data/
/logs/
/tasks/*.json

# Playwright
playwright/.local-browsers/
```

### 7.4 依赖管理

始终导出环境配置：

```bash
# 导出 Conda 环境
conda env export > environment.yml

# 导出 pip 依赖
pip freeze > requirements.txt
```

### 7.5 代码规范

- 使用 Type Hints (类型注解)
- 函数命名遵循 `snake_case`
- 类命名遵循 `PascalCase`
- 常量使用 `UPPER_CASE`
- 每个函数必须有 docstring

**示例**:

```python
from typing import List, Dict

def parse_sidebar(page_content: str) -> List[Dict[str, str]]:
    """
    解析侧边栏目录结构

    Args:
        page_content: 页面 HTML 内容

    Returns:
        包含 URL 和标题的字典列表
    """
    # 实现代码
    pass
```

---

## 8. 潜在风险与预案

### 8.1 URL Hash 路由

**风险**: 如果微信文档使用 `#` 做路由，Playwright 需要监听 `hashchange` 事件。

**预案**: 强制 Playwright 模拟点击左侧菜单来跳转，而不是直接访问 URL。

### 8.2 IP 封禁

**风险**: 虽然文档站通常宽松，但短时间高频访问仍可能触发。

**预案**:

- 增加请求间隔 (Random Sleep 1-3s)
- 必要时配置代理 IP 池
- 使用 User-Agent 轮换

### 8.3 文档更新

**风险**: 官方文档可能迭代更新。

**预案**: 记录 Content-Hash，下次爬取时对比 Hash，仅增量更新变化的内容。

### 8.4 内存溢出

**风险**: Playwright 长时间运行可能导致内存泄漏。

**预案**:

- 每抓取 100 个页面重启浏览器实例
- 使用 `context.close()` 及时释放资源

### 8.5 数据一致性

**风险**: 程序中断导致数据不完整。

**预案**:

- 使用 JSONL 格式逐行写入
- 记录已完成的 URL，支持断点续传
- 定期备份 `tasks/url_list.json`
