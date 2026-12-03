# -*- coding: utf-8 -*-
"""把库房扫码记录整理为出库清单。"""

import unicodedata


def normalize_sku(value):
    """标准化 SKU：去除首尾空白，进行 Unicode NFKC 规范化并转为大写。

    NFKC 规范化会将兼容字符（如开尔文符号 U+212A）转换为其标准等价形式
    （拉丁字母 K U+004B），从而确保忽略大小写比较时的正确性。
    """
    if not value:
        return ""
    # 1. 去除首尾空白
    stripped = value.strip()
    # 2. Unicode NFKC 规范化 (处理兼容字符，如 Kelvin Sign -> K)
    normalized = unicodedata.normalize('NFKC', stripped)
    # 3. 转为大写
    return normalized.upper()


def quantities(scans):
    result = {}
    for code, quantity in scans:
        key = normalize_sku(code)
        result[key] = result.get(key, 0) + quantity
    return result