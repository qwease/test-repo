# -*- coding: utf-8 -*-
"""把库房扫码记录整理为出库清单。"""


def normalize_sku(value):
    return value.strip()


def quantities(scans):
    result = {}
    for code, quantity in scans:
        result[normalize_sku(code)] = quantity
    return result
