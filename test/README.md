# 测试目录

本目录包含所有与项目相关的测试脚本和调试工具。

## 📁 目录结构

```
test/
├── __init__.py                  # Python 包初始化文件
├── README.md                    # 本文件
├── test_import.py              # 模块导入测试
├── test_playwright.py          # Playwright 导航测试
├── test_playwright_debug.py    # Playwright 调试工具
├── test_sidebar.py             # 侧边栏结构提取工具
└── test_breadcrumbs.py         # Breadcrumbs 验证工具
```

## 🧪 测试脚本说明

### test_import.py
**功能**: 验证所有依赖是否正确安装
- 测试外部依赖导入（playwright, beautifulsoup4, loguru 等）
- 测试本地模块导入（src.config, src.utils）

**用法**:
```bash
python test/test_import.py
```

### test_playwright.py
**功能**: 测试 Playwright 能否正常启动并导航到目标网站
- 验证浏览器启动
- 验证页面加载
- 验证侧边栏选择器

**用法**:
```bash
python test/test_playwright.py
```

### test_playwright_debug.py
**功能**: 调试页面结构，找到正确的选择器
- 尝试多种侧边栏选择器
- 获取页面所有 class
- 生成页面截图

**用法**:
```bash
python test/test_playwright_debug.py
```

### test_sidebar.py
**功能**: 提取侧边栏的详细结构
- 获取所有导航项
- 获取 TreeNavigation 的详细结构
- 生成页面截图

**用法**:
```bash
python test/test_sidebar.py
```

### test_breadcrumbs.py
**功能**: 验证 Breadcrumbs 准确性
- 随机抽取不同层级的文档
- 访问页面并提取实际面包屑
- 对比提取的路径与实际路径

**用法**:
```bash
python test/test_breadcrumbs.py
```

## ⚠️ 注意事项

1. **路径配置**: 每个测试文件已在开头自动添加了路径配置，确保能正确导入 `src` 模块

2. **浏览器模式**: 大多数测试脚本默认使用 `headless=False` 模式，方便调试观察。如需在 CI/CD 环境中运行，请手动修改为 `headless=True`

3. **网络依赖**: 这些测试需要访问网络（微信开发者文档网站），请确保网络连接正常

## 🔧 运行所有测试

如需运行所有测试脚本，可以使用以下命令：

```bash
# 运行导入测试
python test/test_import.py

# 运行导航测试（需要手动观察）
python test/test_playwright.py

# 运行其他测试...
```

## 📝 添加新测试

如需添加新的测试文件，请：

1. 将文件命名为 `test_*.py`
2. 在文件开头添加路径配置：

```python
import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
```

3. 确保文件名清晰反映测试功能
4. 在本 README.md 中添加说明
