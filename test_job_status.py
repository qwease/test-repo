# -*- coding: utf-8 -*-
import unittest

from job_status import describe


class JobStatusTest(unittest.TestCase):
    def test_completed(self):
        self.assertEqual(describe("completed"), "已完成")

    def test_unknown(self):
        self.assertEqual(describe("unknown"), "未知")


if __name__ == "__main__":
    unittest.main()
