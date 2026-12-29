# Market microstructure and liquidity | Methodology

This is synthetic, static and simulated only. No brokerage, live data or trading.

- [Open order-book simulator](../reports/Order-Book-Simulator.html).
- Run ` .\.venv\Scripts\python.exe order_book.py ` and the complete unittest suite.
- Price is in integer cents; size in whole shares. Take best opposing displayed level first, fill up to remaining quantity and stop when depth is exhausted. Execution VWAP = filled notional / filled shares.
- Cost relative to the initial midpoint = half-spread at touch + additional depth cost + explicitly assumed fees. A buy at higher prices or sale at lower prices costs more. Avoid double-counting quoted spread. Only filled shares incur costs. This is a static simulation, not an exchange matcher or a predictive model.
- For the thin book, buy 100 shares, then 300. Explain each fill, the weighted price, and why 150 shares remain unfilled at 300. Repeat with market sell and compare. Compare same order size in deep book.

