import unittest
from financial_health import load_health,health,reconcile,report
from analysis import load_data


class HealthTests(unittest.TestCase):
    def test_borrowings(self):
        rows=load_health()
        reconcile(rows,load_data())
        self.assertEqual([health(r)["gross"] for r in rows],[51630,43151,40294])

    def test_leases(self):
        r=load_health()[-1]
        self.assertEqual(health(r,"finance")["gross"],106888)
        self.assertEqual(health(r,"finance")["net"],30045)
        self.assertEqual(health(r,"all_leases")["gross"],128813)
        self.assertEqual(health(r)["net"],-36549)

    def test_liquidity(self):
        r=load_health()[-1]
        self.assertAlmostEqual(health(r)["current_ratio"],207710/168825)
        self.assertEqual(health(r)["current_ratio"],health(r,"all_leases")["current_ratio"])

    def test_bad_data(self):
        r=load_health()[-1]
        with self.assertRaises(ValueError):
            health({**r,"equity":0})
        with self.assertRaises(ValueError):
            health({**r,"total_assets":1})
        with self.assertRaises(ValueError):
            health(r,"unknown")

    def test_report(self):
        html=report(load_health())
        self.assertIn('"net": 30045',html)
        self.assertNotIn('__DATA__',html)

