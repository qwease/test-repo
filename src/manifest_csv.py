# -*- coding: utf-8 -*-
"""按产品编码写出可供库房系统导入的清单。"""

import csv
import io
import sys
import os

# 支持从项目根目录（src 作为包）和 src 目录本身两种入口
# 优先尝试相对导入（当作为 src 包的一部分时），失败则尝试绝对导入（当 src 在 PYTHONPATH 中时）
try:
    from .stock_manifest import quantities
except ImportError:
    from stock_manifest import quantities


def render(scans):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("sku", "quantity"))
    qty_map = quantities(scans)
    for code in sorted(qty_map.keys()):
        q = qty_map[code]
        if q > 0:
            writer.writerow((code, q))
    return output.getvalue()
