"""
全局配置文件
存放所有硬编码常量，便于统一管理和修改
"""

# 目标网站配置
START_URL = "https://developers.weixin.qq.com/doc/store/shop/"
BASE_URL = "https://developers.weixin.qq.com"

# CSS 选择器配置（实际测试后的正确选择器）
SELECTORS = {
    # 基础选择器
    "sidebar": "aside.sidebar",                     # 左侧目录容器
    "doc_content": ".content.custom",               # 正文容器（实际页面结构）

    # 递归遍历选择器（用于 discovery.py）
    "menu_group": ".NavigationLevel > ul > li",     # 顶层菜单组（所有 li 元素）
    "folder_title": ".NavigationLevel__parent",     # 可展开的文件夹标题/按钮
    "sub_menu": ".NavigationLevel__children",       # 子菜单容器
    "nav_link": ".NavigationItem > a",              # 导航链接（叶子节点）

    # 展开按钮
    "expand_button": ".NavigationToggle",            # 展开按钮
    "expand_button_icon": ".NavigationToggle__icon", # 展开按钮图标
    "is_closed": ".NavigationLevel--closed",        # 判断是否折叠的类
}

# 爬虫控制参数
CONCURRENCY_LIMIT = 5                    # 并发数
REQUEST_DELAY = (1, 3)                   # 请求间隔（秒），随机范围
PAGE_TIMEOUT = 30000                     # 页面加载超时（毫秒）
MAX_RETRIES = 3                          # 最大重试次数

# 文件路径配置
PATHS = {
    # 基础路径
    "data_dir": "data",
    "tasks_dir": "tasks",
    "log_dir": "data/logs",

    # 阶段一：Discovery 输出
    "url_list": "tasks/url_list.json",

    # 阶段二：Crawl 输出
    "raw_docs_dir": "data/raw/docs",              # 📁 独立HTML文档目录
    "raw_index": "data/raw/index.json",           # 📋 原始数据索引
    "failed_urls": "data/raw/failed_urls.json",   # ⚠️ 失败URL列表

    # 阶段三：Parse 输出
    "processed_docs_dir": "data/processed/docs",  # 📁 独立Markdown文档目录
    "processed_index": "data/processed/index.json", # 📋 处理后数据索引
    "knowledge_base": "data/processed/knowledge_base.jsonl",  # 📦 最终知识库文件

    # 其他
    "log_file": "data/logs/crawler.log",
}

# User-Agent 池（用于轮换，防反爬）
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
]

# 浏览器配置
BROWSER_CONFIG = {
    "headless": False,  # 调试时设为 False，生产环境设为 True
    "slow_mo": 100,     # 操作延迟（毫秒），方便观察
}
