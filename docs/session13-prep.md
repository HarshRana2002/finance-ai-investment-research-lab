# Session 13 | Monte Carlo robustness challenge — technical preparation

[Interactive strategy robustness lab](../reports/Strategy-Robustness-Lab.html). Repeat the exact predefined momentum rule over 100 synthetic paths for each drift/volatility scenario. Paired buy-and-hold benchmark; both share same random draws, starting capital and all-in one-way fee assumption. 21 warmup periods, then 252 evaluated periods. Costs 0, 20 and 50 basis points. No retuning and no actual historical evidence.

Run ` .\.venv\Scripts\python.exe robustness.py ` and all tests. Output shows fraction beating benchmark, paired median difference and 10th/90th nearest-order-statistic percentiles, and median max drawdowns. Assumptions of independent Gaussian returns are intentionally simplistic. Results are conditional on those assumptions, not a probability of real profits or an inferential confidence interval. Investigate autocorrelation, regime shift, fat tails, actual spreads/impact, data availability and fresh holdouts before a genuine research conclusion.

Prior learning checkpoints remain pending. No real trades or publication.

