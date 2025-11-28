"""
测试增量更新机制
模拟文档内容变化，验证Content-Hash对比功能
"""

import json
import hashlib
import os
from pathlib import Path
from datetime import datetime

def generate_content_hash(content: str) -> str:
    """生成Content-Hash（与crawler.py中的逻辑一致）"""
    return hashlib.md5(content.encode('utf-8')).hexdigest()[:16]

def test_incremental_update():
    """测试增量更新流程"""
    print("=" * 70)
    print("🧪 测试增量更新机制")
    print("=" * 70)

    # 模拟现有文档
    print("\n1️⃣  模拟现有文档（第一次抓取）:")
    existing_docs = [
        {
            "id": "doc1",
            "title": "微信小店介绍",
            "content": "这是第一版内容",
            "content_hash": generate_content_hash("这是第一版内容")
        },
        {
            "id": "doc2",
            "title": "UnionID机制说明",
            "content": "这是第一版内容",
            "content_hash": generate_content_hash("这是第一版内容")
        },
        {
            "id": "doc3",
            "title": "消息推送说明",
            "content": "这是第一版内容",
            "content_hash": generate_content_hash("这是第一版内容")
        }
    ]

    for doc in existing_docs:
        print(f"   📄 {doc['id']}: {doc['title']}")
        print(f"      Content-Hash: {doc['content_hash']}")

    # 模拟第二次抓取（部分文档有变化）
    print("\n2️⃣  模拟第二次抓取（部分文档更新）:")
    new_docs = [
        {
            "id": "doc1",
            "title": "微信小店介绍",
            "content": "这是第一版内容",  # 未变化
            "content_hash": generate_content_hash("这是第一版内容")
        },
        {
            "id": "doc2",
            "title": "UnionID机制说明",
            "content": "这是第二版内容（已更新）",  # 有变化
            "content_hash": generate_content_hash("这是第二版内容（已更新）")
        },
        {
            "id": "doc3",
            "title": "消息推送说明",
            "content": "这是第一版内容",  # 未变化
            "content_hash": generate_content_hash("这是第一版内容")
        }
    ]

    # 对比Content-Hash
    print("\n3️⃣  Content-Hash对比结果:")
    updated_count = 0
    skipped_count = 0

    for new_doc in new_docs:
        # 找到对应的旧文档
        old_doc = next((d for d in existing_docs if d['id'] == new_doc['id']), None)

        if old_doc:
            old_hash = old_doc['content_hash']
            new_hash = new_doc['content_hash']

            if old_hash == new_hash:
                print(f"   ✅ {new_doc['id']}: {new_doc['title']}")
                print(f"      Content-Hash未变化: {old_hash}")
                print(f"      动作: ⏭️  跳过（不更新）")
                skipped_count += 1
            else:
                print(f"   🔄 {new_doc['id']}: {new_doc['title']}")
                print(f"      旧Hash: {old_hash}")
                print(f"      新Hash: {new_hash}")
                print(f"      动作: ✅ 更新文件")
                updated_count += 1

    # 统计结果
    total = len(new_docs)
    print("\n4️⃣  增量更新统计:")
    print(f"   总文档数: {total}")
    print(f"   ✅ 需要更新: {updated_count}")
    print(f"   ⏭️  跳过（未变化）: {skipped_count}")
    print(f"   ⚡ 增量更新率: {skipped_count/total*100:.2f}%")
    print(f"   🚀 时间节省: {(1 - (updated_count/total))*100:.2f}%")

    # 文件命名演示
    print("\n5️⃣  Content-Hash文件名演示:")
    for doc in new_docs:
        filename = f"{doc['content_hash']}.html.json"
        print(f"   📁 {doc['title']}")
        print(f"      文件名: {filename}")

    print("\n6️⃣  索引文件示例（增量更新后）:")
    index_example = {
        "version": "1.0",
        "total_docs": 3,
        "incremental_mode": True,
        "updated_docs": updated_count,
        "skipped_docs": skipped_count,
        "docs": []
    }

    for doc in new_docs:
        old_doc = next((d for d in existing_docs if d['id'] == doc['id']), None)
        is_updated = old_doc and old_doc['content_hash'] != doc['content_hash']

        index_example["docs"].append({
            "id": doc["id"],
            "filename": f"{doc['content_hash']}.html.json",
            "title": doc["title"],
            "content_hash": doc["content_hash"],
            "is_updated": is_updated,
            "last_updated": datetime.now().isoformat()
        })

    print(json.dumps(index_example, ensure_ascii=False, indent=2))

    print("\n" + "=" * 70)
    print("✅ 增量更新机制测试完成！")
    print("=" * 70)

    # 演示不同哈希长度的影响
    print("\n📊 附加演示：哈希长度对比")
    content = "示例文档内容"
    print(f"   内容: {content}")
    print(f"   MD5完整: {hashlib.md5(content.encode()).hexdigest()}")
    print(f"   前16位:  {hashlib.md5(content.encode()).hexdigest()[:16]}")
    print(f"   前8位:   {hashlib.md5(content.encode()).hexdigest()[:8]}")
    print(f"   冲突概率 (16位): 1/16^16 ≈ 1/18446744073709551616")
    print(f"   冲突概率 (8位):  1/16^8  ≈ 1/4294967296")

if __name__ == "__main__":
    test_incremental_update()
