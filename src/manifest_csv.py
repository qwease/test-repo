# -*- coding: utf-8 -*-
"""按产品编码写出可供库房系统导入的清单。"""

import csv
import io

from stock_manifest import quantities


def render(scans):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("sku", "quantity"))
    for code in sorted(quantities(scans).keys()):
        writer.writerow((code, quantities(scans)[code]))
    return output.getvalue()
