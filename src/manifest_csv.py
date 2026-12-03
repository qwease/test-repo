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
    for code in sorted(qty_map.keys()):
        q = qty_map[code]
        if q > 0:
            writer.writerow((code, q))
    return output.getvalue()
