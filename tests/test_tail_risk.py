import unittest
from tail_risk import risk_metrics,simulated_returns,report

class TailRiskTests(unittest.TestCase):
    def test_drawdown(self):
        r=risk_metrics([.1,-.2,.1])
        self.assertAlmostEqual(r["max_drawdown"],.2)
        self.assertAlmostEqual(r["end_value"],96800)

    def test_tail(self):
        data=[.01]*98+[-.1,-.2]
        r=risk_metrics(data,99)
        self.assertEqual(r["tail_count"],1)
        self.assertAlmostEqual(r["var"],.2)
        self.assertAlmostEqual(r["es"],.2)
        r=risk_metrics(data,95)
        self.assertEqual(r["tail_count"],5)
        self.assertGreaterEqual(r["es"],r["var"])

    def test_regimes_and_seed(self):
        a=simulated_returns("calm")
        self.assertEqual(a,simulated_returns("calm"))
        self.assertGreater(risk_metrics(simulated_returns("turbulent"))["annualized_volatility"],risk_metrics(a)["annualized_volatility"])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            risk_metrics([0,-1])
        with self.assertRaises(ValueError):
            risk_metrics([0,.01],90)

    def test_report(self):
        self.assertNotIn("__DATA__",report())

