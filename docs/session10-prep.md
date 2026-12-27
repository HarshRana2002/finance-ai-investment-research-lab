# Session 10 | Portfolio construction, diversification and stress — technical preparation

[Interactive portfolio risk simulator](../reports/Portfolio-Risk-Simulator.html). Hypothetical $100,000 long-only, fully invested two-asset portfolio. Assumed annual volatilities 25% and 30%; correlations are scenarios, not measured market inputs. No price history, benchmark, trades or live data.

- Run ` .\.venv\Scripts\python.exe portfolio.py ` then unittest discovery.
- Portfolio variance = weighted squared volatilities plus twice weighted covariance. Covariance = correlation times the two volatilities. Volatility = square root of variance. Compare 50/50 at correlations +1, 0 and -1; discuss why correlation can change in a crisis.
- Stress return = wA×shockA + wB×shockB; loss/gain dollars = initial value times stress return. Ending weights drift after unequal shocks. Stress magnitude is not a probability. No fees, FX, taxes or rebalancing assumed.
- 30 minutes: recap returns (5 min), compute weighted risk and choose a stress scenario (10 min), vary allocation/correlation and calculate P/L (10 min), explain limitations (5 min). Real market series, sample covariance, benchmarks, VaR/ES and drawdown are future work.
- Prior learning checkpoints remain pending.

