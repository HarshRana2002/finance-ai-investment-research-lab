# Session 12 | Simulated momentum backtest — technical preparation

[Interactive strategy backtest](../reports/Strategy-Backtest-Lab.html). Fictional 504-day series from a fixed seeded PRNG, two predefined regimes. Rule fixed before simulation: long when past 20-day compounded return is positive, otherwise cash; position for return t uses observations ending t−2, providing a full return interval delay. No optimization, live prices or trade execution.

- Run ` .\.venv\Scripts\python.exe backtest.py ` and all tests.
- Development: days 22–252 after warmup; later test: days 253–504. Test has preceding observations available for the signal but starts in cash and pays cost at its first actual entry; benchmark pays its own initial entry fee. No terminal liquidation; mark to market. Cash return zero. Costs are all-in hypothetical one-way turnover bps, charged against pre-trade equity before the held-period return; no separate spread charge. Hypothesis: momentum may reduce downside but potentially fails under choppy returns. Benchmark is buy-and-hold on same synthetic series; inspect net return, drawdown, turnover and annualized zero-cash Sharpe. Do not claim evidence of alpha from synthetic results. Once the later segment is inspected, it is not an untouched final holdout.
- Try cost assumptions 0, 5, 20, 50 and 100 bps and compare both segments, including failed outcomes. Model exact trading sessions, historical adjusted prices, corporate actions, spread/slippage, impact, cash rates and walk-forward validation before real historical research.
- Prior learning checkpoints remain pending. No public publishing or real trading.

