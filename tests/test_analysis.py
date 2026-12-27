import unittest
from analysis import load_data, margins, growth, debt, report


class MicrosoftTests(unittest.TestCase):
    def setUp(self):
        self.old, self.new = load_data()

    def test_growth(self):
        self.assertAlmostEqual(growth(self.new["revenue"], self.old["revenue"]), 36602/245122)

    def test_margins(self):
        for row, expected in [(self.old, (44.64, 35.96)), (self.new, (45.62, 36.15))]:
            self.assertEqual(tuple(round(x*100, 2) for x in margins(row)), expected)

    def test_debt(self):
        self.assertEqual([debt(self.old), debt(self.new)], [51630, 43151])

    def test_invalid_base(self):
        with self.assertRaises(ValueError):
            growth(10, 0)
        with self.assertRaises(ValueError):
            margins({"revenue": 0})

    def test_chart(self):
        html = report(self.old, self.new)
        self.assertEqual(html.count("<i style"), 10)
        for label in ("118,548", "136,162", "14.93%", "0.19 percentage points"):
            self.assertIn(label, html)
