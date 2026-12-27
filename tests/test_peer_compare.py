from contextlib import closing
import unittest
from research_db import build,as_of
from peer_compare import comparable,report

class PeerTests(unittest.TestCase):
    def test_apple_added(self):
        with closing(build()) as db:
            self.assertEqual(len(as_of(db,"AAPL")),15)
            self.assertEqual(len(as_of(db,"MSFT")),51)
            self.assertEqual(as_of(db,"AAPL","2026-11-03"),[])

    def test_comparable(self):
        with closing(build()) as db:
            r=comparable(db,"AAPL","2026-12-27")[-1]
            self.assertEqual(r["revenue"],478834)
            self.assertEqual(r["fcf_proxy"],136056)
            self.assertAlmostEqual(r["operating_margin"],158063/478834)
            self.assertAlmostEqual(r["revenue_growth"],478834/416161-1)

    def test_report(self):
        with closing(build()) as db:
            self.assertNotIn("__DATA__",report(db))
            self.assertIn("Microsoft versus Apple",report(db))

