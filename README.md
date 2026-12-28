# Finance & AI Investment Research Lab

An AI-assisted educational research platform for financial statement analysis, capital efficiency, valuation sensitivity, portfolio risk, and simulated quantitative research. No investment advice or live trade execution.

## Explore the project

Open [the interactive dashboard](reports/index.html) locally in a browser.

| Module | Evidence |
| --- | --- |
| Fundamental analysis | Microsoft FY2024–26 profitability, cash-flow and debt reports |
| Capital efficiency | DuPont ROE and illustrative ROIC |
| Data infrastructure | SQLite source-traceable, date-filtered annual fact snapshot (MSFT and AAPL) |
| Equity comparisons | Microsoft and Apple historical financial metrics; distinct fiscal periods |
| Valuation | Hypothetical five-year DCF sensitivity |
| Portfolio risk | Synthetic allocation, volatility, shock and empirical tail-risk exercises |
| Quantitative research | Fixed-rule simulated momentum, cost stress, chronological test, repeated synthetic paths |
| Applied AI | Deterministic evidence retrieval, missing-data flags and copyable source packet; no live LLM API |

## Reproduce

Python 3.14, standard library only, SQLite included. Node.js is optional for checking report JavaScript syntax.

Windows PowerShell:
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe rebuild_lab.py
Start-Process .\reports\index.html
```

macOS/Linux:
```bash
python3 -m venv .venv
.venv/bin/python rebuild_lab.py
```
Open reports/index.html in your browser. The build regenerates reports, a local SQLite file, checks dashboard links and optional script syntax, and runs the unit tests.

## Research integrity

Annual company financial figures come from [Microsoft FY2025](https://www.microsoft.com/investor/reports/ar25/index.html), [Microsoft FY2026](https://www.microsoft.com/investor/reports/ar26/index.html), and [Apple FY2026 Form 10-K](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm). See module notes for units, source vintage, definitions and calculations. Separate synthetic returns and assumptions from filed historical figures. Retain negative strategy results, avoid look-ahead and distinguish software tests from investment validation. A local authorized-price import workflow is supported. Comprehensive point-in-time history, live model integration and cloud deployment remain future work.

[Architecture](docs/ARCHITECTURE.md) · [Study roadmap](docs/ROADMAP.md) · [Release notes](docs/RELEASE-CHECKLIST.md)

This project is an AI-assisted educational prototype, not a production trading or advisory system. No order routing, brokerage credentials or live investment decisions. No license has been selected.


## Fixed-rule benchmark research
[Interactive strategy research demonstration](reports/Historical-Strategy-Demo.html) uses only reproducible synthetic price paths. Compare a pre-specified, lagged 20-observation momentum rule with an asset buy-and-hold and a reference benchmark over consistent early and later periods, after explicit one-way transaction costs. This is not a proven profitable strategy.

Run the fictional example with `python historical_research.py --demo`. For private personal research with a legally authorized USD adjusted daily price CSV containing aligned MSFT, AAPL and SPY observations, provide `--input`, `--metadata`, and `--as-of`. Metadata must state data_kind, source, retrieved_at (with timezone), adjustment_method and adjusted_for (splits_and_distributions). Price CSV columns: date,ticker,adjusted_close,currency. Keep provider data and results in ignored data/private_prices and local_outputs. Obtain permission before any redistribution; the public project ships no vendor price observations or real-data results.