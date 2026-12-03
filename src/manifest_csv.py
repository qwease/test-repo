# -*- coding: utf-8 -*-
"""按产品编码写出可供库房系统导入的清单。"""

import csv
import io

from stock_manifest import quantities


def render(scans):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("sku", "quantity"))
    qty_map = quantities(scans)
    sorted_codes = sorted(code for code, q in qty_map.items() if q > 0)
    for code in sorted_codes:
        q = qty_map[code]
        writer.writerow((code, q))
    return output.getvalue()