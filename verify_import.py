# -*- coding: utf-8 -*-
"""从下游导入方核对真实的盘点、撤销和空净出库量。"""

import csv
import io
import unittest

from manifest_csv import render


class WarehouseImport(unittest.TestCase):
    def test_cancelled_pick_is_not_an_outbound_item(self):
        scans = [("wire", 2), (" steel ", 4), (" WIRE ", -2), ("STEEL", -1)]
        rows = list(csv.DictReader(io.StringIO(render(scans))))
        self.assertEqual(rows, [{"sku": "STEEL", "quantity": "3"}],
                         "出库单只列净出库量大于零的 SKU，撤销到零的货品不出库")

    def test_empty_outbound_manifest_keeps_header(self):
        self.assertEqual(render([("wire", 4), ("wire", -4)]), "sku,quantity\n",
                         "当日扫码全部撤销时下游仍需要表头，不能有明细行")


if __name__ == "__main__":
    unittest.main(verbosity=2)
