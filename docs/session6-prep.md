# Session 6 | Capital returns — technical preparation only

Previous learning checkpoints remain pending. [Interactive capital returns report](../reports/MSFT-Capital-Returns.html). Run ` .\.venv\Scripts\python.exe capital_returns.py ` and unittest discovery.

The FY2025 and FY2026 calculations use the beginning/end balance averages already in the debt and liquidity module. FY2026 income data comes from the [Microsoft FY2026 annual report](https://www.microsoft.com/investor/reports/ar26/index.html), income statements. ROE = net income / average equity = net margin × asset turnover × equity multiplier. Only use comparable annual averages. Illustrative NOPAT = operating income × (1 − normalized tax rate); 25% is a teaching assumption. ROIC proxy uses average equity plus conventional borrowings and finance lease liabilities less cash and short-term investments. Narrow lease-excluding sensitivity is not a consistent valuation-grade alternative. Treat assumptions transparently; investigate operating cash, lease treatment, tax normalization, and other nonoperating assets before valuing.

30-minute lesson: recap margins (5 min), verify annual income and balances (10 min), reconcile DuPont and vary tax rate or capital definition (10 min), explain how a high ROE can reflect leverage and why ROIC definitions matter (5 min).

