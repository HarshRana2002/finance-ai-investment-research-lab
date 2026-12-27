import unittest
from backtest import signals,run,series,experiment,report

class BacktestTests(unittest.TestCase):
    def test_no_future(self):
        x=[.01]*40
        original=signals(x,3)
        y=x.copy(); y[20]=-.99
        self.assertEqual(original[:22],signals(y,3)[:22])
        self.assertNotEqual(original[22],signals(y,3)[22])

    def test_cost_compound(self):
        r=run([.1,0],[1,0],100,start=100)
        self.assertAlmostEqual(r["end"],100*.99*1.1*.99)
        self.assertEqual(r["changes"],2)

    def test_benchmark(self):
        self.assertAlmostEqual(run([.1,-.1],[1,1],0,start=100)["end"],99)

    def test_cost_stress(self):
        e=experiment()
        self.assertLess(e["test"]["100"]["strategy"]["end"],e["test"]["0"]["strategy"]["end"])

    def test_seed_and_segments(self):
        self.assertEqual(series(),series())
        e=experiment()
        self.assertEqual(len(e["development"]["0"]["strategy"]["path"]),232)
        self.assertEqual(len(e["test"]["0"]["strategy"]["path"]),253)

    def test_report(self):
        self.assertNotIn("__DATA__",report())

