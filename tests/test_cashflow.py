import io
import unittest
from unittest.mock import patch
from analysis import load_data
from cashflow import metrics, read_cashflow, reconcile


class CashFlowTests(unittest.TestCase):
    def test_reported_values(self):
        rows = read_cashflow()
        self.assertEqual([r["operating_cash_flow"] for r in rows], [118548, 136162, 182935])
        self.assertEqual([metrics(r)["fcf_proxy"] for r in rows], [74071, 71611, 66987])

    def test_sign_and_conversion(self):
        row = read_cashflow()[-1]
        self.assertEqual(metrics(row)["cash_capex"], 115948)
        self.assertAlmostEqual(metrics(row)["ocf_to_net_income"], 182935/133749)
        with self.assertRaises(ValueError):
            metrics({**row, "cash_ppe_additions_signed": 115948})

    def test_missing_amount(self):
        csv = "year,net_income,operating_cash_flow,cash_ppe_additions_signed\n2024,88136,118548,\n"
        with patch("pathlib.Path.open", return_value=io.StringIO(csv)):
            with self.assertRaises(ValueError):
                read_cashflow()

    def test_reconcile(self):
        rows = read_cashflow()
        reconcile(rows, load_data())
        rows[0]["operating_cash_flow"] += 1
        with self.assertRaises(ValueError):
            reconcile(rows, load_data())

