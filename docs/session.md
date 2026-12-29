# Microsoft annual financial comparison | Methodology

The module uses two annual financial statement periods, with USD millions disclosed in the issuer's annual report.

- Data: `data/msft.csv`; source links and build commands in the [README](../README.md).
- Revenue growth = (current revenue − previous revenue) / previous revenue. For this comparison, 36,602 / 245,122 = 14.93%.
- Operating margin = operating income / revenue; net margin = net income / revenue. FY2025 operating margin is 45.62% and net margin is 36.15%.
- Run `python analysis.py` to regenerate the [annual comparison report](../reports/msft.html). The automated tests verify calculations and input consistency; issuer filings remain the source of truth.
- Differences between operating profit and net income are analyzed in the [profitability bridge](../reports/MSFT-Bridge.html). Cash conversion and capital spending are covered in the [cash-flow report](../reports/MSFT-Cash-Flow.html).
