# -*- coding: utf-8 -*-
"""根据配送计价表生成运单报价，金额使用分。"""

import json
from pathlib import Path


def quote(zone, grams, table=None):
    if grams <= 0:
        raise ValueError("重量需为正数")
    rules = table if table is not None else json.loads(Path(__file__).with_name("rates.json").read_text())
    tariff = rules[zone]
    additional = (grams - 1) // rules["unit_grams"]
    return tariff["first_cents"] + additional * tariff["next_cents"]
