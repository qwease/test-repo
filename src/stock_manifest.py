# -*- coding: utf-8 -*-
"""把库房扫码记录整理为出库清单。"""


def normalize_sku(value):
    return value.strip().upper()


def quantities(scans):
    result = {}
    for code, quantity in scans:
        key = normalize_sku(code)
        result[key] = result.get(key, 0) + quantity
    return result
