import unittest
from order_book import BOOKS, fill, report


class BookTests(unittest.TestCase):
    def test_buy_at_touch(self):
        r=fill(BOOKS["deep"],"buy",50)
        self.assertEqual(r["vwap"],10001)
        self.assertEqual(r["depth_cost"],0)
        self.assertEqual(r["total_cost"],100)

    def test_thin_buy(self):
        r=fill(BOOKS["thin"],"buy",100)
        self.assertEqual([f["quantity"] for f in r["fills"]],[25,50,25])
        self.assertEqual(r["vwap"],10007.5)
        self.assertEqual(r["total_cost"],850)

    def test_sell_symmetry(self):
        r=fill(BOOKS["thin"],"sell",100)
        self.assertEqual(r["vwap"],9992.5)
        self.assertEqual(r["total_cost"],850)

    def test_insufficient_depth(self):
        r=fill(BOOKS["thin"],"buy",300)
        self.assertEqual((r["executed"],r["unfilled"],r["fees"]),(150,150,150))

    def test_invalid(self):
        for side,q in [("buy",0),("hold",10),("sell",1.2)]:
            with self.assertRaises(ValueError):
                fill(BOOKS["deep"],side,q)
        with self.assertRaises(ValueError):
            fill({"bids":[(100,2)],"asks":[(99,2)]},"buy",1)

    def test_report(self):
        html=report()
        self.assertIn("SIMULATION ONLY",html)
        self.assertNotIn("__DATA__",html)

