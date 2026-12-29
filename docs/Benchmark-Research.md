# Benchmark research | S&P 500 vs. Nasdaq-100

**Market structure and research methodology • December 2026**  
Finance & AI Investment Research Lab | Research analysis, not investment advice

## Research question

Can a concentrated technology-oriented strategy outperform a broad US equity benchmark yet underperform a benchmark better matched to its opportunity set? Comparing more than one benchmark helps distinguish a strategy's contribution from market and sector exposure.

## Two indexes, two opportunity sets

| Feature | S&P 500 | Nasdaq-100 |
| --- | --- | --- |
| Universe | 500 leading US large-cap companies across industries | 100 of the largest non-financial companies listed on Nasdaq |
| Weighting principle | Size weighted, adjusted for publicly tradable shares | Modified market-cap weighting with concentration controls |
| Useful research role | Broad US large-cap market reference | Large-cap growth/innovation-oriented reference |
| Principal limitation | Weight concentrated in the largest firms; not the entire US market | Listing and financial-sector exclusion affect exposure; not a pure technology index |
| Example ETF proxy | SPY | QQQ |

Sources: [S&P 500 index](https://www.spglobal.com/spdji/en/indices/equity/sp-500/) and [S&P US indices methodology](https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-us-indices.pdf); [Nasdaq-100 index](https://indexes.nasdaq.com/index/Overview/NDX) and [Nasdaq methodology](https://indexes.nasdaq.com/docs/Methodology_NDX.pdf); ETF sponsor descriptions [SPY](https://www.ssga.com/us/en/individual/etfs/state-street-spdr-sp-500-etf-trust-spy) and [QQQ](https://www.invesco.com/qqq-etf/en/about.html). ETF returns are not identical to underlying index returns due to fees, trading and tracking differences. S&P Global Inc. (SPGI) is a listed company, not the S&P 500 index.

## No-install research example — fictional, not historical data

Consider three normalized wealth paths with an identical starting value. Each subsequent observation is an invented period-end value, provided only to show the effect of benchmark selection. The fictional strategy already reflects its assumed trading costs.

| Observation | Strategy | Broad reference | Growth-oriented reference |
| --- | ---: | ---: | ---: |
| 0 | 100 | 100 | 100 |
| 1 | 110 | 105 | 112 |
| 2 | 99 | 100 | 98 |
| 3 | 108 | 106 | 115 |
| 4 | 112 | 108 | 118 |
| Cumulative return | +12% | +8% | +18% |
| Maximum drawdown | −10.00% | −4.76% | −12.50% |

The strategy's cumulative return is **4 percentage points ahead of the broad reference and 6 percentage points behind the growth reference**. It also experienced a larger loss from a prior peak than the broad reference, but a smaller one than the growth reference.

The finding is not that either real index performs this way. It is that one benchmark alone may hide the opportunity cost or risk of a strategy. These invented observations provide no evidence of real investment performance or alpha.

## Reproducible benchmark protocol

1. Record ticker, benchmark choice and rationale before examining outcomes. A strategy investing primarily in large Nasdaq-listed nonfinancial companies should be evaluated against an appropriate growth-oriented benchmark as well as a broad-market reference.
2. Obtain aligned, authorized daily adjusted prices for the strategy universe, SPY and QQQ. Use consistent USD total-return-like conventions (split and distribution adjustments), the same dates, and no forward-filling missing trading observations as though they were observed.
3. Calculate period return as ending wealth divided by starting wealth minus one. Calculate maximum drawdown as the minimum of wealth divided by its running peak minus one. Compare cumulative return differences as percentage points, not as compounded relative wealth. If needed, relative wealth = strategy ending wealth / benchmark ending wealth − 1.
4. On a sufficiently long common daily series, report annualized return, annualized volatility, maximum drawdown, active return, tracking error and information ratio with a stated annualization basis. Tracking error is the sample standard deviation of daily active returns, annualized by multiplying by the square root of 252. Information ratio uses annualized arithmetic mean active return divided by annualized tracking error. Include transaction costs, use a chronological later test period and disclose all inspectable results.
5. Inspect concentration, sector exposures and overlap as of the relevant historical dates; do not retrofit current constituents into earlier periods. An overlapping benchmark is not an independent source of diversification. A risk-adjusted outperformance statistic is not a causal claim of alpha.

## Integration with the lab

- [Existing historical-strategy demonstration](https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/Historical-Strategy-Demo.html) illustrates lagged signals, costs and benchmark comparison with synthetic inputs; open directly online.
- [Microsoft research](MSFT-Research-Brief.md) and [S&P Global research](SPGI-Research-Brief.md) explain company fundamentals independently of index performance.
- A licensed actual SPY-versus-QQQ study is a separate private extension; it requires an approved common-date price snapshot. This document ships no vendor price data, index levels, weights or derived historical returns, and does not claim a completed real Nasdaq-100 backtest.
