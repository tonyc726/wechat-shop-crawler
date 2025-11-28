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
    """确保目录存在
    支持文件路径和目录路径两种方式
    """
    path = Path(file_path)
    # 如果路径以常见的扩展名结尾，认为是文件路径
    # 否则认为是目录路径
    if path.suffix:
        # 文件路径：创建父目录
        path.parent.mkdir(parents=True, exist_ok=True)
    else:
        # 目录路径：直接创建目录
        path.mkdir(parents=True, exist_ok=True)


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
