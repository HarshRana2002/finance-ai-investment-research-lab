import unittest
from valuation import dcf,report

class DCFTests(unittest.TestCase):
    def test_flat_perpetuity(self):
        self.assertAlmostEqual(dcf(1000,0,.1,0)["enterprise_value"],10000)

    def test_sensitivity(self):
        a=dcf(1000,.1,.1,.02)
        self.assertEqual(len(a["flows"]),5)
        self.assertAlmostEqual(a["pv_explicit"]+a["pv_terminal"],a["enterprise_value"])
        self.assertLess(dcf(1000,.1,.12,.02)["enterprise_value"],a["enterprise_value"])
        self.assertGreater(dcf(1000,.1,.1,.04)["enterprise_value"],a["enterprise_value"])

    def test_invalid_terminal(self):
        with self.assertRaises(ValueError):
            dcf(1000,.05,.03,.03)
        with self.assertRaises(ValueError):
            dcf(float("nan"),.05,.1,.02)

    def test_report(self):
        self.assertNotIn("__DATA__",report())
        self.assertIn("HYPOTHETICAL BUSINESS",report())

