import unittest
from bridge import statements, reconcile, contributions, scenario, render


class BridgeTests(unittest.TestCase):
    def setUp(self):
        self.old, self.new = statements()

    def test_filing(self):
        self.assertEqual([self.old["pretax"], self.new["pretax"]], [107787,123627])
        self.assertEqual([self.old["net_income"], self.new["net_income"]], [88136,101832])

    def test_misread_parentheses(self):
        with self.assertRaises(ValueError):
            reconcile(self.new | {"other": 4901})

    def test_tax_error(self):
        with self.assertRaises(ValueError):
            reconcile(self.old | {"tax": 19650})

    def test_attribution(self):
        values = contributions(self.old,self.new)
        self.assertAlmostEqual(sum(values[:3]), values[3])
        self.assertEqual([round(x,2) for x in values], [0.98,-1.07,0.28,0.19])

    def test_sensitivity(self):
        self.assertEqual(scenario(self.new,4901), ["101,832","36.15%","+0"])
        self.assertEqual(scenario(self.new,3901), ["102,832","36.50%","+1,000"])
        self.assertIn("102,832",render())
