# -*- coding: utf-8 -*-
"""同时安装两个真实库房版本时，项目根目录入口应使用本版本的业务实现。"""

import os
from pathlib import Path
import subprocess
import sys
import unittest


class PackageImport(unittest.TestCase):
    def test_export_uses_the_project_version(self):
        root = Path(__file__).resolve().parents[1]
        # 此文件取自本仓库提交 a6a533e07affaad5d1d9fb03a34a706c08cfeb8f 的 src/stock_manifest.py。
        previous = root / "tests" / "fixtures" / "previous_release"
        program = (
            "from src.manifest_csv import render; "
            "print(render([('wire', 2), (' WIRE ', 3)]), end='')"
        )
        output = subprocess.check_output(
            [sys.executable, "-c", program], cwd=root,
            env={**os.environ, "PYTHONPATH": str(previous)}, text=True,
        )
        self.assertEqual(output.splitlines(), ["sku,quantity", "WIRE,5"])
