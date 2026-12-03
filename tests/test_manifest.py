# -*- coding: utf-8 -*-
"""核对库房交付格式和扫码记录的业务含义。"""

import unittest

from manifest_csv import render
from stock_manifest import quantities


class ManifestContract(unittest.TestCase):
    def test_combine_repeated_scans(self):
        self.assertEqual(quantities([(" metal ", 3), ("METAL", 2)]), {"METAL": 5})

    def test_export_order_is_independent_of_scan_order(self):
        scans = [("ZINC", 4), ("COPPER", 2)]
        self.assertEqual(render(scans), "sku,quantity\nCOPPER,2\nZINC,4\n")
