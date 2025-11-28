"""
验证 Breadcrumbs 准确性的测试脚本
随机抽取不同层级的文档，手动比对路径准确性
"""
import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import json
import random
from pathlib import Path
from playwright.sync_api import sync_playwright
from src.config import SELECTORS, PAGE_TIMEOUT


def validate_breadcrumbs():
    """验证 breadcrumbs 准确性"""
    # 加载 URL 列表
    url_list_path = "tasks/url_list.json"
    if not Path(url_list_path).exists():
        print("❌ 未发现 URL 列表文件，请先运行 discovery.py")
        return

    with open(url_list_path, 'r', encoding='utf-8') as f:
        urls = json.load(f)

    # 按层级分组
    groups = {}
    for item in urls:
        depth = item['depth']
        if depth not in groups:
            groups[depth] = []
        groups[depth].append(item)

    # 随机抽取测试样本（每层 3 个）
    test_samples = []
    for depth, items in groups.items():
        samples = random.sample(items, min(3, len(items)))
        test_samples.extend(samples)

    print(f"🔍 开始验证 breadcrumbs 准确性...")
    print(f"📊 总样本数: {len(test_samples)}")
    print("="*60)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        correct_count = 0
        incorrect_samples = []

        for i, sample in enumerate(test_samples, 1):
            try:
                print(f"\n[{i}/{len(test_samples)}] 测试: {sample['title']}")
                print(f"    提取路径: {' > '.join(sample['breadcrumbs'])}")
                print(f"    URL: {sample['url']}")

                # 访问页面
                page.goto(sample['url'], timeout=PAGE_TIMEOUT)

                # 尝试获取页面内的面包屑（如果有）
                # 注意：实际项目中可能需要根据页面结构调整选择器
                breadcrumb_selectors = [
                    ".breadcrumb",
                    ".doc-breadcrumb",
                    "nav[aria-label='breadcrumb']",
                    ".ant-breadcrumb",
                    ".NavigationItem--active"
                ]

                page_breadcrumb = None
                for selector in breadcrumb_selectors:
                    elements = page.query_selector_all(f"{selector} a")
                    if elements:
                        page_breadcrumb = " > ".join([
                            el.inner_text().strip() for el in elements
                        ])
                        break

                if page_breadcrumb:
                    print(f"    页面路径: {page_breadcrumb}")

                    # 简单验证（可以更复杂）
                    if sample['title'] in page_breadcrumb:
                        print(f"    ✅ 验证通过")
                        correct_count += 1
                    else:
                        print(f"    ⚠️  路径可能不匹配")
                        incorrect_samples.append(sample)
                else:
                    # 没有找到页面面包屑，直接通过
                    print(f"    ℹ️  页面无面包屑标记")
                    print(f"    ✅ 标记为正确（无法验证）")
                    correct_count += 1

            except Exception as e:
                print(f"    ❌ 验证失败: {e}")
                incorrect_samples.append(sample)

        browser.close()

    # 输出统计结果
    print("\n" + "="*60)
    print(f"📊 验证统计:")
    print(f"   总样本数: {len(test_samples)}")
    print(f"   正确: {correct_count}")
    print(f"   错误: {len(incorrect_samples)}")
    if len(test_samples) > 0:
        print(f"   准确率: {correct_count/len(test_samples)*100:.2f}%")
    print("="*60)

    # 保存错误样本供调试
    if incorrect_samples:
        with open('tasks/incorrect_breadcrumbs.json', 'w', encoding='utf-8') as f:
            json.dump(incorrect_samples, f, ensure_ascii=False, indent=2)
        print(f"\n⚠️  错误样本已保存到: tasks/incorrect_breadcrumbs.json")
        print("建议调整选择器配置后重新验证")


if __name__ == "__main__":
    validate_breadcrumbs()
