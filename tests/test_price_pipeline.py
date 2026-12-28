import io
import unittest
from price_pipeline import load_prices,analyze,evaluate_fixed_rule
META={"data_kind":"synthetic","source":"fixture","adjustment_method":"fixture",
      "adjusted_for":"splits_and_distributions","retrieved_at":"2026-12-27T00:00:00Z"}
HEADER="date,ticker,adjusted_close,currency\n"
ROWS="2025-01-02,X,100,USD\n2025-01-03,X,110,USD\n2025-01-06,X,99,USD\n"

class PricePipelineTests(unittest.TestCase):
    def test_compounded_returns(self):
        g,u,n=load_prices(io.StringIO(HEADER+ROWS),META,"2025-01-06")
        r=analyze(g,u,n,META,"2025-01-06")
        self.assertAlmostEqual(r["metrics"]["X"]["return"],-.01)
        self.assertAlmostEqual(r["metrics"]["X"]["max_drawdown"],.10)

    def test_future_cutoff(self):
        g,u,n=load_prices(io.StringIO(HEADER+ROWS+"2025-01-07,X,200,USD\n"),META,"2025-01-06")
        self.assertEqual(n,1)
        self.assertEqual(len(g["X"]),3)

    def test_duplicate_missing_alignment(self):
        with self.assertRaises(ValueError):
            load_prices(io.StringIO(HEADER+ROWS+"2025-01-06,X,101,USD\n"),META,"2025-01-06")
        other="2025-01-02,Y,100,USD\n2025-01-04,Y,102,USD\n2025-01-06,Y,101,USD\n"
        with self.assertRaises(ValueError):
            load_prices(io.StringIO(HEADER+ROWS+other),META,"2025-01-06")

    def test_currency_and_metadata(self):
        with self.assertRaises(ValueError):
            load_prices(io.StringIO(HEADER+ROWS.replace("99,USD","99,CAD")),META,"2025-01-06")
        with self.assertRaises(ValueError):
            load_prices(io.StringIO(HEADER+ROWS),{**META,"adjusted_for":"unknown"},"2025-01-06")

    def test_short_backtest_rejected(self):
        g,_,_=load_prices(io.StringIO(HEADER+ROWS),META,"2025-01-06")
        with self.assertRaises(ValueError):
            evaluate_fixed_rule(g,"X")
