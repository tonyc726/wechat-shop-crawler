# 微信小店文档爬虫工程笔记

> 🛠 **技术栈**: Python 3.10 + Playwright + Conda

---

## 🧠 项目本质

微信小店官方文档是 SPA 单页应用，靠 JavaScript 动态渲染。传统爬虫（如 `requests`）抓不到内容，只能拿到一堆 `<div id="root"></div>` 的空壳。

**破局方案**：用 Playwright 模拟真实浏览器，等 DOM 渲染完成再下手。输出高质量 Markdown，直接喂给 LLM RAG 系统。

**关键指标**：

- ✅ 100% 覆盖左侧目录树所有节点
- ✅ 保留完整面包屑路径（Breadcrumbs），增强语义检索
- ✅ 精准处理表格、代码块等复杂结构

---

## 🐍 环境初始化：Conda 三板斧

### 第一板斧：创建隔离环境

```bash
# 命名原则：见名知意，别整 env1, env2 这种谜语
conda create -n wechat-shop-env python=3.10
conda activate wechat-shop-env
```

**为什么用 Conda？**
依赖隔离 + 环境可复现 = 不背"我电脑上能跑"的锅。

### 第二板斧：装核心武器

```bash
# 爬虫三件套 + Markdown 转换器
pip install playwright requests beautifulsoup4 lxml markdownify tqdm

# Playwright 灵魂操作：安装浏览器驱动
playwright install
```

**划重点**：`playwright install` 会下载 Chromium、Firefox、WebKit 三个浏览器（约 300MB），别在 4G 网络下干这事。

### 第三板斧：锁死依赖版本

```bash
# 导出 Conda 环境快照
conda env export > environment.yml

# 导出 pip 依赖清单
pip freeze > requirements.txt
```

**黄金法则**：永远把 `environment.yml` 和 `requirements.txt` 提交到 Git，否则半年后你自己都跑不起来。

**复现环境只需一行**：

```bash
conda env create -f environment.yml
```

---

## 🏗 技术架构：分而治之

```
入口 URL
   ↓
【目录解析器】递归展开左侧 Sidebar，生成任务队列
   ↓
【页面渲染器】Playwright 加载页面，等待 DOM 渲染完成
   ↓
【内容提取器】BeautifulSoup 抓取正文 HTML
   ↓
【清洗管道】HTML → Markdown（表格/代码块特殊处理）
   ↓
【持久化】输出 JSONL（一行一个文档对象）
```

### 核心模块速览

| 模块                 | 职责                              | 关键技术                    |
| -------------------- | --------------------------------- | --------------------------- |
| **Discovery Engine** | 解决"爬什么"：递归展开目录树      | Playwright DOM 操作         |
| **Content Fetcher**  | 解决"动态加载"：等待 CSR 渲染     | `page.wait_for_selector()`  |
| **ETL Pipeline**     | 解决"LLM 可读性"：HTML → Markdown | BeautifulSoup + markdownify |

### 数据模型（JSONL 格式）

```json
{
  "id": "uuid_v4",
  "url": "https://developers.weixin.qq.com/doc/store/...",
  "doc_title": "获取调用凭证",
  "breadcrumbs": "API 列表 > 基础能力 > 获取调用凭证",
  "content_markdown": "# 获取调用凭证\n\n## 接口说明...",
  "metadata": {
    "last_crawled": "2025-11-28T10:00:00Z",
    "is_api_doc": true
  }
}
```

**为什么要 `breadcrumbs`？**
RAG 检索时，"在 API 管理/基础能力模块中..." 比单独的 "获取 Access Token" 语义更丰富，召回率更高。

---

## 🚀 实施路线：四天搞定

### Day 1 - 原型验证

- [x] 搭建 Playwright 环境
- [x] 跑通 Discovery 脚本，打印目录树结构
- [x] 确定正文 DOM 的 CSS Selector（如 `.doc-content`）

**验收标准**：能打印出完整的文档 URL 列表及其层级路径。

### Day 2 - 全量爬取

- [ ] 实现生产者-消费者模型（目录解析器生产 URL，下载器消费 URL）
- [ ] 并发控制：Semaphore 限制并发数（3-5），避免触发 WAF
- [ ] 错误重试机制（Exponential Backoff）
- [ ] 存储 Raw HTML 到本地 JSONL

### Day 3 - 数据清洗（核心）

- [ ] HTML → Clean Markdown 转换
- [ ] 特殊处理：
  - API 参数表格 → Markdown Table
  - 代码块保留语言标识（`json ...`）
  - 去除"相关链接"、"版权声明"等噪声
- [ ] 人工抽检：随机抽 10 篇文档对比原文和 Markdown

### Day 4 - RAG 适配

- [ ] 基于 Markdown 结构（H1, H2）进行 Text Split
- [ ] 将 Breadcrumbs 嵌入文本块："在[API 管理/基础能力]中，获取 Access Token 的方法是..."
- [ ] 交付最终数据集

---

## ⚠️ 踩坑预案

### 1. URL Hash 路由

**问题**：如果文档使用 `#/api/token` 做路由，Playwright 直接访问 URL 可能无效。
**预案**：强制模拟点击左侧菜单，监听 `hashchange` 事件。

### 2. IP 封禁

**问题**：短时间高频请求可能触发 WAF。
**预案**：

- 请求间隔加随机延迟（1-3s）
- 必要时配置代理 IP 池

### 3. 反爬虫检测

**问题**：微信可能检测 `navigator.webdriver` 属性。
**预案**：注入脚本伪装浏览器：

```python
await page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
```

### 4. 文档更新

**问题**：官方文档可能迭代更新。
**预案**：记录每个页面的 Content-Hash，下次爬取时增量更新变化内容。

---

## 📦 项目文件结构

```
wechat-shop-crawler/
├── discovery_engine.py    # 阶段一：目录解析器
├── content_fetcher.py     # 阶段二：页面渲染器
├── etl_pipeline.py        # 阶段三：数据清洗管道
├── environment.yml        # Conda 环境快照
├── requirements.txt       # pip 依赖清单
├── data/
│   ├── raw_html/          # 原始 HTML 存档
│   └── final_docs.jsonl   # 最终输出（Markdown）
└── NOTE.md                # 你正在看的这个
```

---

## 💡 经验总结

1. **Playwright 是神器，但别滥用**
   只在动态渲染的场景用。能 `requests` 解决的别开浏览器，费资源。

2. **并发不是越多越好**
   爬虫不是压测，3-5 并发已经很快了。过高反而容易触发限流。

3. **Breadcrumbs 是 RAG 的灵魂**
   别只存正文，上下文路径能显著提升检索精度。

4. **测试数据集先行**
   别一上来就全量爬，先手动挑 10 篇文档跑通流程，验证清洗质量。

5. **Conda 环境文件务必提交 Git**
   `environment.yml` 是生产环境的护身符，丢了就等着加班还原环境吧。

---

## 🎓 参考资料

- [Playwright Python 官方文档](https://playwright.dev/python/)
- [BeautifulSoup4 文档](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [Conda 环境管理最佳实践](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html)
