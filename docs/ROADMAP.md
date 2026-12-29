# Investment Research Lab | Master roadmap

Original study sequence prepared December 27, 2026 · Educational research project

## Progress and handoff

| Session | Software evidence | Learning checkpoint |
|---|---|---|
| 1. Sales and profit margins | Original data, chart and five tests retained | Pending independent run and explanation of the growth denominator |
| 2. From operations to net income | Two years reconciled, four dropdown cases, five additional tests | Await answers below before starting session 3 |
| 3. Cash versus earnings | Supporting code, filing data, demo and four tests prepared ([Session 3 preparation](session3-prep.md)) | Locked until Session 2 assessment; trace cash flow and cash capex before advancing |

Log answers, corrections, date and test results here at each review. Advance after an independent explanation, a small code change and a check against evidence. Revisit mistakes with changed numbers. Keep roughly four sessions on the core platform for every one on trading research.

Session 4 debt and liquidity code, data, demo and tests are technically prepared ([prep notes](session4-prep.md)); learning is locked until preceding checkpoints are met.

Session 5 synthetic order-book simulator and tests are technically prepared ([prep notes](session5-prep.md)); learning remains locked.

Session 6 DuPont ROE and illustrative ROIC technical preparation ([prep notes](session6-prep.md)); learning remains locked.

Session 7 local annual-fact database and date-filtered demo are technically prepared ([prep notes](session7-prep.md)); learning remains locked.

Session 8 first cross-company comparison (AAPL and MSFT) added to the shared database and report ([prep notes](session8-prep.md)); learning remains locked.

Session 9 illustrative DCF and sensitivity grid technically prepared ([prep notes](session9-prep.md)); learning remains locked.

Session 10 hypothetical two-asset portfolio risk and stress scenarios technically prepared ([prep notes](session10-prep.md)); learning remains locked.

Session 11 simulated drawdown, empirical VaR and expected shortfall prepared ([prep notes](session11-prep.md)); learning remains locked.

Session 12 synthetic momentum backtester with chronological segments and costs technically prepared ([prep notes](session12-prep.md)); learning remains locked.

Session 13 repeated synthetic momentum experiments technically prepared ([prep notes](session13-prep.md)); learning remains locked.

Session 14 source-grounded evidence retrieval and AI-ready evidence packet technically prepared ([prep notes](session14-prep.md)); no live model integration. Learning remains locked.

## Suggested 30-minute study session (when learning resumes)

- **0–5 min** Explain why the 36,602 increase in sales is divided by 245,122. Revisit [session 1](session.md) if needed.
- **5–12 min** Find the income statements in [Microsoft's filing](https://www.microsoft.com/investor/reports/ar25/index.html). Reconcile FY2025 in USD millions. Operating profit 128,528 plus signed other result (4,901) gives pretax profit 123,627. Subtract 21,795 tax to get 101,832 net income. Compare FY2024 in the demo.
- **12–18 min** Divide each signed amount by that year's sales and subtract the older ratio from the newer. Multiply by 100 for percentage points. Tax expense rose in dollars but fell relative to revenue. The effective tax rate instead divides tax by pretax income. An analyst distinguishes these before forecasting earnings.
- **18–25 min** Run bridge.py using the README. In VS Code, inside the final main block above the output line, add the two indented lines below. The underscore discards the earlier year. The second argument is a positive expense magnitude. Predict the answer, save, rerun and check the dropdown.

        _, latest = statements()
        print(scenario(latest, 3901))

  Expect 102,832 million, 36.50% and +1,000 million versus reported. Run the ten tests. In reconcile(), a mismatch raises ValueError to stop unreliable figures reaching the report.
- **25–30 min** Explain why the expense change affects net margin but leaves operating margin alone. Interview challenge — why would a forecast based solely on operating margin miss part of the story? Identify one assumption to investigate.

## Milestones and evidence

The original 12 weeks are a planning estimate. Each row can take several sessions. Use five minutes for recall, ten for finance and math, ten for implementation and five for verification and interview practice.

| Phase | Research question and deliverable | Demonstrate before advancing |
|---|---|---|
| 1. Statements and Python | Microsoft margins, cash conversion, debt, free cash flow, ROE and ROIC | Reconcile totals and explain units |
| 2. Data and SQL | Ingest filings and adjusted prices, store source, publication date, currency and retrieval time, automate checks | Rebuild a dated snapshot and catch duplicates |
| 3. Macro and valuation | Rates, inflation, FX, WACC, DCF and multiples with peer and scenario comparisons | Defend assumptions and show sensitivity |
| 4. Statistics and portfolios | Sampling uncertainty, returns, covariance and a $100,000 portfolio versus benchmark | Explain diversification and weight drift |
| 5. Risk | Volatility, beta, Sharpe, Sortino, drawdown, VaR, expected shortfall, stress tests and risk contributions | Change MSFT weight, reconcile risk and explain tail limits |
| 6. Microstructure | Simulate book depth, spreads, queue priority, order flow, liquidity and price impact | Calculate a multi-level fill and explain why delta alone cannot identify institutional intent |
| 7. Quantitative research | Momentum baseline, factors, Monte Carlo and constrained optimization | Compare with benchmarks after costs and quantify uncertainty |
| 8. Product and AI | Streamlit, Plotly, cited filing retrieval, deterministic calculations and exportable research and risk reports | Demonstrate source tracing, refusal on missing data and regression tests |
| 9. Release and career | GitHub documentation, architecture, data dictionary, CI, cloud demo, screenshots, resume, LinkedIn and interview walkthrough | Show the MSFT allocation shock and explain the report in two minutes |

## Research decisions

- Preserve the original annual comparison. Use fixed tax dollars only to isolate the expense effect. Historical data and simulated outcomes stay separate.
- Simulation only. No order routing or brokerage credentials. Record hypotheses, universe, benchmark, decision time, holding period, cost assumptions and rejection criteria before testing.
- Respect publication lags, delistings, corporate actions and information available at each decision. Simulate fills after signals with fees, bid-ask spread, slippage, impact and applicable financing or borrow costs. Avoid counting spread twice. Stress costs and liquidity.
- Split chronologically, use walk-forward validation, separate overlapping labels and reserve a final untouched period. Log failed trials, assess multiple testing and report uncertainty, turnover, drawdown and net results by regime. Treat inconclusive or negative results as valid findings.
- Keep AI explanations traceable to source rows and calculations. Review data redistribution rights and secrets before public deployment. The public portfolio is a sanitized GitHub snapshot with filing-based research briefs, a benchmark methodology note and a visual overview. No cloud application or public vendor-price data. Technical preparation is not evidence that the learning assessments were completed.
