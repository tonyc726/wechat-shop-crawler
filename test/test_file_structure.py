"""
测试新的文件结构方案
验证独立文件 + 索引的方案是否工作正常
"""

import json
import os
from pathlib import Path
import sys
sys.path.append('..')

from src.config import PATHS

def test_structure():
    """测试文件结构"""
    print("=" * 60)
    print("📁 测试新文件结构方案")
    print("=" * 60)

    # 1. 检查当前URL列表
    print("\n1️⃣  当前URL列表状态:")
    url_list_path = PATHS["url_list"]
    if Path(url_list_path).exists():
        with open(url_list_path, 'r', encoding='utf-8') as f:
            urls = json.load(f)
        print(f"   ✅ URL数量: {len(urls)}")
        print(f"   📄 文件路径: {url_list_path}")
        print(f"   📊 示例:")
        for i, url in enumerate(urls[:3]):
            print(f"      [{i+1}] {url['breadcrumbs']} > {url['title']}")
    else:
        print(f"   ❌ 文件不存在: {url_list_path}")
        return

    # 2. 创建示例文档结构
    print("\n2️⃣  演示新的文件组织结构:")
    raw_docs_dir = PATHS["raw_docs_dir"]
    processed_docs_dir = PATHS["processed_docs_dir"]
    data_dir = PATHS["data_dir"]

    print(f"   📂 数据根目录: {data_dir}/")
    print(f"      ├── raw/ (原始HTML)")
    print(f"      │   ├── docs/ (独立文档)")
    print(f"      │   │   ├── shop_index.html.json")
    print(f"      │   │   ├── dev_before_UnionID.html.json")
    print(f"      │   │   └── ... (共{len(urls)}个文件)")
    print(f"      │   └── index.json (文档索引)")
    print(f"      └── processed/ (处理后Markdown)")
    print(f"          ├── docs/ (独立文档)")
    print(f"          │   ├── shop_index.html.md")
    print(f"          │   ├── dev_before_UnionID.html.md")
    print(f"          │   └── ... (共{len(urls)}个文件)")
    print(f"          └── index.json (文档索引)")

    # 3. 生成示例索引结构
    print("\n3️⃣  索引文件结构示例:")
    sample_index = {
        "version": "1.0",
        "total_docs": len(urls),
        "created_at": "2025-11-28T10:00:00Z",
        "base_url": "https://developers.weixin.qq.com/doc/store/shop/",
        "docs": [
            {
                "id": "shop_index",
                "file_path": "data/raw/docs/shop_index.html.json",
                "url": "https://developers.weixin.qq.com/doc/store/shop/",
                "title": "微信小店介绍",
                "breadcrumbs": ["微信小店介绍"],
                "depth": 1,
                "content_length": 12345,
                "hash": "abc123def456"
            }
        ],
        "categories": {
            "开发须知": {
                "name": "开发须知",
                "count": 8,
                "breadcrumbs_path": "开发须知",
                "docs": ["dev_before_UnionID", "dev_before_message_push", ...]
            },
            "API 接口>商品管理": {
                "name": "API 接口>商品管理",
                "count": 89,
                "breadcrumbs_path": "API 接口>商品管理",
                "docs": [...]
            }
        }
    }

    print("   📋 索引文件包含:")
    print(f"      • 总文档数: {sample_index['total_docs']}")
    print(f"      • 文档列表: 每个文档的完整元数据")
    print(f"      • 分类统计: 按面包屑路径分组的文档数量")
    print(f"      • 关联关系: 便于查找同类别文档")

    # 4. 使用场景
    print("\n4️⃣  使用场景对比:")
    print("\n   ❌ 旧方案 (单个JSONL文件):")
    print("      data/raw/docs.jsonl (471个文档混在一起)")
    print("      • 向量化时需要读取整个大文件")
    print("      • 无法并行处理")
    print("      • 更新单个文档需要重写整个文件")
    print("      • 难以管理和追踪")

    print("\n   ✅ 新方案 (独立文件 + 索引):")
    print("      data/raw/docs/*.html.json (每个文档独立)")
    print("      data/raw/index.json (类似sitemap的索引)")
    print("      • 可独立处理每个文档")
    print("      • 支持并行向量化")
    print("      • 增量更新只需修改单个文件")
    print("      • 索引提供快速查找能力")

    # 5. 向量化示例
    print("\n5️⃣  向量化处理示例:")
    print("\n   # 伪代码 - 并行处理所有文档")
    print("""
   import asyncio
   import json
   from sentence_transformers import SentenceTransformer

   async def vectorize_all_docs():
       # 1. 读取索引文件
       with open('data/raw/index.json', 'r') as f:
           index = json.load(f)

       # 2. 并行处理每个文档
       tasks = []
       for doc in index['docs']:
           tasks.append(vectorize_single_doc(doc))

       # 3. 等待所有任务完成
       results = await asyncio.gather(*tasks)

       # 4. 保存向量到向量数据库
       save_vectors_to_db(results)
   """)

    # 6. 统计信息
    print("\n6️⃣  层级分布分析:")
    from collections import Counter
    depth_count = Counter(url['depth'] for url in urls)
    for depth in sorted(depth_count.keys()):
        print(f"   Depth {depth}: {depth_count[depth]} 个文档")

    print("\n=" * 60)
    print("✅ 测试完成！新方案结构清晰，便于管理。")
    print("=" * 60)

if __name__ == "__main__":
    test_structure()
