# Investment Research Lab | Project inventory

An overview of the implemented financial analysis, data infrastructure, risk and quantitative research modules.

| Module | Research implementation | Documentation |
| --- | --- | --- |
| 1. Sales and profitability | Microsoft annual statement comparison, growth and margin calculations | [Methodology](session.md) |
| 2. Profitability bridge | Reconciliation of operating income to net income and expense sensitivity | [Interactive report](../reports/MSFT-Bridge.html) |
| 3. Cash flow and capital spending | Three-year cash-flow comparison and operating-cash-flow reconciliation | [Methodology](session3-prep.md) |
| 4. Debt and liquidity | Borrowings, leases, net exposure and liquidity ratios | [Methodology](session4-prep.md) |
| 5. Market microstructure | Synthetic order book, execution cost and liquidity | [Methodology](session5-prep.md) |
| 6. Capital returns | DuPont ROE and illustrative ROIC | [Methodology](session6-prep.md) |
| 7. Data engineering | Source-linked annual financial facts and SQLite date filters | [Methodology](session7-prep.md) |
| 8. Company comparisons | Microsoft and Apple financial metrics, different fiscal periods | [Methodology](session8-prep.md) |
| 9. Valuation | DCF sensitivity with hypothetical inputs | [Methodology](session9-prep.md) |
| 10. Portfolio risk | Hypothetical allocation, volatility, correlation and shocks | [Methodology](session10-prep.md) |
| 11. Tail risk | Drawdown, empirical VaR and expected shortfall | [Methodology](session11-prep.md) |
| 12. Strategy research | Simulated lagged momentum strategy with costs and benchmark | [Methodology](session12-prep.md) |
| 13. Robustness | Repeated seeded simulations and paired benchmarks | [Methodology](session13-prep.md) |
| 14. Evidence retrieval | Source-backed SQL fact retrieval and missing-data checks | [Methodology](session14-prep.md) |

## Portfolio case studies and presentation

- [Microsoft cash-flow research brief](MSFT-Research-Brief.md)
- [S&P Global filing research brief](SPGI-Research-Brief.md)
- [S&P 500 vs Nasdaq-100 benchmark methodology](Benchmark-Research.md)
- [Visual research comparison](Research-Overview.svg)
- [Live interactive dashboard](https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/index.html) · [Local copy](../reports/index.html)
- [Architecture](ARCHITECTURE.md) · [Release notes](RELEASE-CHECKLIST.md) · [Reproduction instructions](../README.md)

## Research standards

- Keep historical filing data distinct from synthetic inputs. State units, dates, definitions, assumptions and source provenance.
- Record hypotheses, universe, benchmark, decision time, holding period and costs before testing. Account for publication lags and corporate actions; retain negative results.
- Evaluate chronological periods, avoid look-ahead and assess sensitivity, uncertainty, drawdown and transaction costs. Simulation cannot establish real-market profitability.
- Preserve missing-data flags, source traceability and reproducible calculations. No brokerage credentials, order routing or investment advice.
- Keep licensed vendor prices, derived real-market results and credentials private. The public repository does not host a live application.
