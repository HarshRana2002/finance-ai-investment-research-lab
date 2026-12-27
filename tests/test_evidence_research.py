from contextlib import closing
import unittest
from research_db import build
from evidence_research import evidence,report

class EvidenceTests(unittest.TestCase):
    def test_supported(self):
        with closing(build()) as db:
            r=evidence(db,"MSFT",2026,"profitability","2026-12-27")
            self.assertEqual(r["status"],"supported")
            self.assertAlmostEqual(r["derived"]["operating_margin"],155237/331839)
            self.assertEqual(len(r["facts"]),3)

    def test_missing_no_fake_calculation(self):
        with closing(build()) as db:
            for args in [("AAPL",2026,"liquidity","2026-12-27"),("AAPL",2026,"profitability","2026-07-30"),("MSFT",2026,"valuation","2026-12-27")]:
                r=evidence(db,*args)
                self.assertEqual(r["status"],"insufficient_evidence")
                self.assertEqual(r["derived"],{})

    def test_cash_fcf_proxy(self):
        with closing(build()) as db:
            r=evidence(db,"AAPL",2026,"cash_flow","2026-12-27")
            self.assertEqual(r["derived"]["cash_fcf_proxy"],136056)

    def test_report(self):
        with closing(build()) as db:
            self.assertNotIn("__DATA__",report(db))

