# -*- coding: utf-8 -*-
"""物流渠道对生产计价与临时运价的真实结算断言。"""

import json
from pathlib import Path
import unittest

from tariff import quote


class Invoice(unittest.TestCase):
    def test_published_table(self):
        rules=json.loads(Path("parcel/rates.json").read_text())
        self.assertEqual(rules["unit_grams"],500,"已公布的计重单位为 500 克")
        self.assertEqual(rules["local"]["next_cents"],120,"本地续重为 120 分")

    def test_carrier_invoice(self):
        for grams,expected in [(1,300),(500,300),(501,420),(1000,420),(1001,540)]:
            with self.subTest(grams=grams):
                self.assertEqual(quote("local",grams),expected)
        self.assertEqual(quote("remote",501),850)

    def test_temporary_price_sheet(self):
        book={"unit_grams":30,"cold":{"first_cents":90,"next_cents":7}}
        for weight,expected in [(1,90),(30,90),(31,97),(60,97),(61,104)]:
            self.assertEqual(quote("cold",weight,book),expected)
        with self.assertRaises(ValueError):
            quote("cold",0,book)
