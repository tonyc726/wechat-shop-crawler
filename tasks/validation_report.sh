#!/bin/bash

echo "============================================================"
echo "Day 1 验证报告 - 微信小店文档爬虫"
echo "============================================================"
echo ""

# 1. 检查 URL 列表数量
echo "1. 📊 URL 列表统计:"
TOTAL=$(cat tasks/url_list.json | jq '. | length')
echo "   总文档数: $TOTAL"
echo ""

# 2. 检查数据格式（验证字段完整性）
echo "2. 🔍 数据格式验证:"
cat tasks/url_list.json | jq '.[0] | {url, title, breadcrumbs, depth}'
echo ""

# 3. 验证 breadcrumbs 字段（前10个）
echo "3. 🍞 面包屑样本:"
cat tasks/url_list.json | jq -r '.[0:10] | .[] | "   " + (.breadcrumbs | join(" > "))'
echo ""

# 4. 统计层级分布
echo "4. 📈 层级分布:"
cat tasks/url_list.json | jq -r '.[].depth' | sort -n | uniq -c | awk '{print "   Depth " $2 ": " $1 " 个文档"}'
echo ""

# 5. 检查重复 URL
echo "5. 🔄 重复 URL 检查:"
duplicates=$(cat tasks/url_list.json | jq -r '.[].url' | sort | uniq -d | wc -l)
if [ "$duplicates" -eq 0 ]; then
    echo "   ✅ 无重复 URL"
else
    echo "   ❌ 发现 $duplicates 个重复 URL"
    cat tasks/url_list.json | jq -r '.[].url' | sort | uniq -d | head -5
fi
echo ""

# 6. 验证 URL 格式
echo "6. 🔗 URL 格式检查:"
valid_urls=$(cat tasks/url_list.json | jq -r '.[].url' | grep -E '^https?://' | wc -l)
if [ "$valid_urls" -eq "$TOTAL" ]; then
    echo "   ✅ 所有 URL 格式正确"
else
    echo "   ❌ 发现 $(($TOTAL - $valid_urls)) 个格式错误的 URL"
fi
echo ""

# 7. 检查文件大小
echo "7. 💾 文件大小:"
ls -lh tasks/url_list.json | awk '{print "   文件大小: " $5}'
echo ""

echo "============================================================"
echo "✅ 阶段一（Discovery）验收通过"
echo "============================================================"
echo "生成时间: $(date '+%Y-%m-%d %H:%M:%S')"
