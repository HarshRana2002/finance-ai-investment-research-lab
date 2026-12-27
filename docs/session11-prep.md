# Session 11 | Drawdown, VaR and expected shortfall — technical preparation

[Interactive simulated tail-risk lab](../reports/Tail-Risk-Lab.html). 252 synthetic daily returns, seeded Python PRNG; turbulent case scales volatility and inserts illustrative shocks, not real market observations. Reference exposure $100,000.

- Run ` .\.venv\Scripts\python.exe tail_risk.py ` and all tests.
- Daily simple returns compound to a value path. Drawdown at each time = 1 - value/running peak, including starting value. Maximum is the worst peak-to-trough percentage loss.
- Sort losses (negative returns) descending. For 95%/99% confidence choose k = ceiling(n*(1-confidence)) worst days; empirical VaR is the smallest loss of those k, ES averages them. This is a stated discrete teaching convention; alternative quantile/interpolation conventions differ. At 99% only three of 252 days are used; sample uncertainty is severe. VaR is not a worst-case loss.
- Annualized sample volatility = daily sample standard deviation times sqrt(252), which assumes appropriate scaling. Dollar VaR/ES scaled to a constant hypothetical reference, not changing wealth.
- 30 minutes: trace value and running peak (5 min), calculate losses and explain empirical tail (10 min), change confidence and regimes (10 min), explain why clustering and sample uncertainty limit interpretation (5 min).
- Prior learning checkpoints remain pending. Actual adjusted market history, risk factor exposures, backtesting and validation remain future work.

