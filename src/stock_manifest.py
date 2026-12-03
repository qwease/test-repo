# -*- coding: utf-8 -*-
"""把库房扫码记录整理为出库清单。"""


def normalize_sku(value):
    if not value:
        return ""
    return value.strip().upper()


def quantities(scans):
    result = {}
    for code, quantity in scans:
        key = normalize_sku(code)
        if not key:
            continue
        result[key] = result.get(key, 0) + quantity
    return result