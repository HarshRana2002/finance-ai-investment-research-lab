import unittest

from cashflow import read_cashflow
from operating_cash_bridge import bridge, load_bridge, reconcile, report


class OperatingCashBridgeTests(unittest.TestCase):
    def test_all_totals(self):
        rows = load_bridge()
        self.assertEqual([bridge(r)["operating_cash_flow"] for r in rows], [118548,136162,182935])
        reconcile(rows, read_cashflow())

    def test_signed_groups(self):
        s = bridge(load_bridge()[-1])
        self.assertEqual(s["adjustments"], 54081)
        self.assertEqual(s["operating_changes"], -4895)
        self.assertEqual(s["net_income"] + s["adjustments"] + s["operating_changes"], 182935)

    def test_error_caught(self):
        rows = load_bridge()
        rows[-1]["receivables"] *= -1
        with self.assertRaises(ValueError):
            reconcile(rows, read_cashflow())

    def test_report(self):
        output = report(load_bridge())
        self.assertIn('"operating_cash_flow": 182935', output)
        self.assertIn('Microsoft FY2026 Annual Report', output)
        self.assertNotIn('__DATA__', output)

