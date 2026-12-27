from contextlib import closing
import sqlite3
import unittest
from research_db import build,collect,as_of,render

class ResearchDBTests(unittest.TestCase):
    def test_count_and_source(self):
        with closing(build()) as db:
            rows=as_of(db)
            self.assertEqual(len(rows),51)
            self.assertTrue(all(r["unit"]=="USD millions" and r["source_url"].startswith("https://www.microsoft.com") for r in rows))

    def test_no_future_data(self):
        with closing(build()) as db:
            self.assertEqual(as_of(db,date="2025-07-30"),[])
            earlier=as_of(db,date="2025-07-31")
            self.assertEqual(len(earlier),30)
            self.assertTrue(all(r["fiscal_year"]<2026 for r in earlier))
            self.assertEqual(len(as_of(db,date="2026-07-30")),51)

    def test_duplicate_fails(self):
        rows=collect()
        with self.assertRaises(sqlite3.IntegrityError):
            build(rows+[rows[0]])

    def test_values_and_parameters(self):
        with closing(build()) as db:
            rows=as_of(db)
            self.assertEqual(next(r["value"] for r in rows if r["fiscal_year"]==2026 and r["metric"]=="revenue"),331839)
            self.assertEqual(as_of(db,ticker="'; DROP TABLE facts; --"),[])
            self.assertEqual(len(as_of(db)),51)

    def test_report(self):
        with closing(build()) as db:
            self.assertNotIn("__DATA__",render(db))

