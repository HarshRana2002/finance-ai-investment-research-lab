# Discounted cash flow | Methodology

[Interactive DCF valuation sandbox](../reports/DCF-Valuation-Sandbox.html). A fictitious business with normalized year-zero FCFF of $1,000 million. Five explicit forecast years. No company-specific cash-flow forecasts, market prices or target.
- Run ` .\.venv\Scripts\python.exe valuation.py ` and unittest discovery.
- Forecast annual FCFF by compounding the selected explicit growth rate. PV = FCFF / (1+WACC)^t. Terminal value at year 5 = year 5 FCFF * (1+terminal growth) / (WACC-terminal growth). WACC must exceed terminal growth.
- Enterprise value = explicit PVs plus discounted terminal value. To infer equity value use a consistent EV-to-equity bridge and diluted share count; do not confuse with market cap. Earlier cash FCF proxy is not automatically FCFF. Build normalized operations, working capital, reinvestment and tax assumptions before applying to an actual issuer; model WACC from defensible inputs.
- No recommendation or live trading.

