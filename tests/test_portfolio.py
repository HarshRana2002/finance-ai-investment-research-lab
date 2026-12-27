import unittest
from portfolio import risk,stress,report

class PortfolioTests(unittest.TestCase):
    def test_single_assets(self):
        self.assertAlmostEqual(risk(1,.5)["volatility"],.25)
        self.assertAlmostEqual(risk(0,.5)["volatility"],.30)

    def test_correlation(self):
        self.assertAlmostEqual(risk(.5,1)["volatility"],.275)
        self.assertLess(risk(.5,0)["volatility"],risk(.5,1)["volatility"])

    def test_stress(self):
        r=stress(.5,-.2,-.25)
        self.assertAlmostEqual(r["pnl"],-22500)
        self.assertAlmostEqual(r["end"],77500)
        self.assertAlmostEqual(r["end_weight_a"],40000/77500)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            risk(1.1,.5)
        with self.assertRaises(ValueError):
            stress(.5,-1.1,0)

    def test_report(self):
        self.assertNotIn("__DATA__",report())

