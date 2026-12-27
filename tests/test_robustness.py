import unittest
from robustness import experiment,report

class RobustnessTests(unittest.TestCase):
    def test_repeatable(self):
        self.assertEqual(experiment("iid_flat",20,8),experiment("iid_flat",20,8))

    def test_distribution(self):
        r=experiment("iid_up",20,12)
        self.assertEqual(len(r["results"]),12)
        self.assertTrue(0<=r["beat_fraction"]<=1)
        self.assertLessEqual(r["p10_difference"],r["p90_difference"])
        for row in r["results"]:
            self.assertAlmostEqual(row["difference"],row["strategy"]-row["benchmark"])

    def test_costs(self):
        a=experiment("iid_flat",0,12)["results"]
        b=experiment("iid_flat",50,12)["results"]
        self.assertTrue(all(x["strategy"]>=y["strategy"] for x,y in zip(a,b)))

    def test_report(self):
        self.assertNotIn("__DATA__",report())

