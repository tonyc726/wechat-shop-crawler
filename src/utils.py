"""
工具函数库
提供日志配置、文件读写等通用功能
"""

import json
from pathlib import Path
from typing import Any, List, Dict
from loguru import logger
from src.config import PATHS

# 配置日志
logger.add(
    PATHS["log_file"],
    rotation="10 MB",       # 日志文件超过 10MB 自动轮转
    retention="7 days",     # 保留最近 7 天的日志
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} | {message}",
    encoding="utf-8"
)


def ensure_dir(file_path: str) -> None:
    """确保文件所在目录存在"""
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)


def save_json(data: Any, file_path: str) -> None:
    """保存数据为 JSON 格式"""
    ensure_dir(file_path)
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    logger.info(f"✅ 已保存 JSON 文件: {file_path}")


def load_json(file_path: str) -> Any:
    """加载 JSON 文件"""
    if not Path(file_path).exists():
        logger.warning(f"⚠️  文件不存在: {file_path}")
        return None

    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def append_jsonl(data: Dict, file_path: str) -> None:
    """追加一行到 JSONL 文件"""
    ensure_dir(file_path)
    with open(file_path, 'a', encoding='utf-8') as f:
        f.write(json.dumps(data, ensure_ascii=False) + '\n')


def read_jsonl(file_path: str) -> List[Dict]:
    """读取 JSONL 文件"""
    data = []
    if not Path(file_path).exists():
        logger.warning(f"⚠️  文件不存在: {file_path}")
        return data

    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():  # 跳过空行
                data.append(json.loads(line))
    return data


def count_jsonl_lines(file_path: str) -> int:
    """统计 JSONL 文件行数"""
    if not Path(file_path).exists():
        return 0

    with open(file_path, 'r', encoding='utf-8') as f:
        return sum(1 for line in f if line.strip())
