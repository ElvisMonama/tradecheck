import unittest
from decimal import Decimal as D

from tradecheck import estimate, process


class Tests(unittest.TestCase):
    def test_estimate(self):
        self.assertEqual(estimate(D("1000"), D("10"), D("15")), (D("100.00"), D("165.00"), D("1265.00")))

    def test_negative(self):
        with self.assertRaises(ValueError):
            estimate(D("-1"), D("0"), D("15"))

    def test_problems_reported(self):
        rows = [{"order": "1", "destination": "", "category": "a", "value": "1"},
                {"order": "2", "destination": "x", "category": "a", "value": "abc"}]
        got = [r["problem"] for r in process(rows, {"a": D("0")}, D("15"))]
        self.assertEqual(got, ["missing destination", "invalid value"])
