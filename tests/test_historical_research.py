import unittest
from historical_research import study,synth,render
from backtest import signals

class HistoricalStudyTests(unittest.TestCase):
    def test_aligned_windows_and_costs(self):
        data=study(synth(),("DEMO-A","DEMO-B"),"DEMO-REF")
        for ticker in data:
            a,b=data[ticker]["early"],data[ticker]["later"]
            self.assertLess(a["end"],b["start"])
            for window in (a,b):
                self.assertEqual(len(window["cases"]["20"]["momentum"]["path"]),window["days"]+1)
                for model in ("momentum","buyhold","reference"):
                    self.assertGreaterEqual(window["cases"]["0"][model]["end"],window["cases"]["100"][model]["end"])
        self.assertEqual(data["DEMO-A"]["later"]["cases"]["20"]["reference"],data["DEMO-B"]["later"]["cases"]["20"]["reference"])
    def test_signal_cannot_see_future(self):
        r=[.01]*40; p=signals(r)
        r[32]=-.90
        self.assertEqual(p[:34],signals(r)[:34])
    def test_missing_date_rejected(self):
        groups=synth();groups["DEMO-B"].pop()
        with self.assertRaisesRegex(ValueError,"same dates"):
            study(groups,("DEMO-A","DEMO-B"),"DEMO-REF")
    def test_synthetic_disclosure(self):
        s=render(synth(),("DEMO-A","DEMO-B"),"DEMO-REF",{"data_kind":"synthetic","source":"Mock"})
        self.assertIn("not historical performance",s)
        self.assertNotIn("__DATA__",s)
