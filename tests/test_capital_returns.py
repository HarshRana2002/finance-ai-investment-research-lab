import unittest
from capital_returns import make_cases,invested_capital,returns,load_income
from financial_health import load_health

class CapitalReturnTests(unittest.TestCase):
    def test_dupont_identity(self):
        for row in make_cases():
            self.assertAlmostEqual(row["inclusive"]["roe"],row["inclusive"]["dupont"])

    def test_roe_averages(self):
        case=make_cases()[-1]["inclusive"]
        self.assertAlmostEqual(case["roe"],133749/((343479+442387)/2))

    def test_roic(self):
        rows=load_health()
        cases=make_cases()[-1]
        self.assertAlmostEqual(cases["inclusive"]["roic_proxy"],155237*.75/((invested_capital(rows[-1])+invested_capital(rows[-2]))/2))
        self.assertLess(cases["inclusive"]["roic_proxy"],cases["exclusive"]["roic_proxy"])

    def test_bad_tax(self):
        r=load_health()
        with self.assertRaises(ValueError):
            returns(load_income()[-1],r[-2],r[-1],1)

