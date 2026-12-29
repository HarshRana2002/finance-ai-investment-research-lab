# Finance & AI Investment Research Lab

**[Open the interactive dashboard online →](https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/index.html)** · No installation or sign-in required.

An AI-assisted research portfolio for financial statement analysis, capital efficiency, valuation sensitivity, portfolio risk, and simulated quantitative research. No investment advice or live trade execution.

![Two FY2025 filing-based comparisons: Microsoft versus S&P Global, operating margin and cash capital intensity](docs/Research-Overview.svg)

[Open the full-sized research visual](docs/Research-Overview.svg).

## Start here: a 60-second research case

**Research question:** Why did Microsoft's operating cash flow rise while its free-cash-flow proxy fell?

| Fiscal year ended June 30 | FY2025 | FY2026 | Change |
| --- | ---: | ---: | ---: |
| Operating cash flow (US$ billions) | 136.162 | 182.935 | +46.773 |
| Cash additions to property and equipment (US$ billions) | 64.551 | 115.948 | +51.397 |
| Free-cash-flow proxy (US$ billions) | 71.611 | 66.987 | −4.624 |

**Finding:** Cash capex increased by more than operating cash flow, reducing the cash-flow proxy by US$4.624 billion despite stronger cash generation. This illustrates why an analyst should examine capital intensity alongside profitability, not infer cash availability from revenue or earnings growth alone.

**Method:** Operating cash flow minus positive cash additions to property and equipment. This is a simple historical cash-flow proxy, not unlevered free cash flow, a valuation, or an investment recommendation. It excludes noncash capital additions, including assets acquired through finance leases.

**Verify:** [Microsoft FY2026 annual report](https://www.microsoft.com/investor/reports/ar26/index.html) · [Source-backed worksheet (CSV)](reports/MSFT-Cash-Flow.csv) · [Live interactive cash-flow bridge](https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/MSFT-Operating-Cash-Bridge.html) · [Automated test workflow](https://github.com/HarshRana2002/finance-ai-investment-research-lab/actions).

**Research briefs:** [Microsoft: cash generation and capital intensity](docs/MSFT-Research-Brief.md) · [S&P Global: financial-data business and cross-industry cash-flow comparison](docs/SPGI-Research-Brief.md).

The S&P Global brief uses the original FY2025 reporting scope, including Mobility; it flags the 2026 Mobility separation and the difference between issuer-specific and consistent cash-flow proxies.

**Market benchmark research:** [S&P 500 vs. Nasdaq-100: methodology and worked fictional comparison](docs/Benchmark-Research.md).

## Two-minute demo

1. **Company research:** Read the case above, then open the [live cash-flow report](https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/MSFT-Cash-Flow.html) and compare fiscal years. Inspect the reported figures and source.
2. **Portfolio risk:** From the live dashboard, change allocation or correlation in the synthetic risk exercises. Ask how diversification affects volatility, rather than assuming it guarantees profits.
3. **Strategy research:** Open the [live synthetic benchmark demonstration](https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/Historical-Strategy-Demo.html). Compare fixed momentum with buy-and-hold and the benchmark after transaction costs; keep negative results visible.

The case and data table above can be read directly on GitHub. The interactive reports are available on the [live dashboard](https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/index.html) or can be opened locally after rebuilding.

## Explore the project

Open the [live interactive dashboard](https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/index.html) in a browser. The [local copy](reports/index.html) is also included.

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

Annual company financial figures come from [Microsoft FY2025](https://www.microsoft.com/investor/reports/ar25/index.html), [Microsoft FY2026](https://www.microsoft.com/investor/reports/ar26/index.html), and [Apple FY2026 Form 10-K](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm). See module notes for units, source vintage, definitions and calculations. Separate synthetic returns and assumptions from filed historical figures. Retain negative strategy results, avoid look-ahead and distinguish software tests from investment validation. A local authorized-price import workflow is supported. Comprehensive point-in-time history, live model integration and production backend deployment remain future work. Static reports are already hosted on GitHub Pages.

[Architecture](docs/ARCHITECTURE.md) · [Project inventory](docs/ROADMAP.md) · [Release notes](docs/RELEASE-CHECKLIST.md)

This project is an AI-assisted research prototype, not a production trading or advisory system. No order routing, brokerage credentials or live investment decisions. No license has been selected.


## Fixed-rule benchmark research
[Interactive strategy research demonstration](https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/Historical-Strategy-Demo.html) uses only reproducible synthetic price paths. Compare a pre-specified, lagged 20-observation momentum rule with an asset buy-and-hold and a reference benchmark over consistent early and later periods, after explicit one-way transaction costs. This is not a proven profitable strategy.

Run the fictional example with `python historical_research.py --demo`. For private personal research with a legally authorized USD adjusted daily price CSV containing aligned MSFT, AAPL and SPY observations, provide `--input`, `--metadata`, and `--as-of`. Metadata must state data_kind, source, retrieved_at (with timezone), adjustment_method and adjusted_for (splits_and_distributions). Price CSV columns: date,ticker,adjusted_close,currency. Keep provider data and results in ignored data/private_prices and local_outputs. Obtain permission before any redistribution; the public project ships no vendor price observations or real-data results.