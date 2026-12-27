# Session 4 | Debt and financial health — technical preparation only

The Session 2 assessment and subsequent learning checkpoints remain pending. Do not mark this lesson completed before the previous sessions are understood.

- [Interactive debt and liquidity demo](../reports/MSFT-Financial-Health.html)
- Run ` .\.venv\Scripts\python.exe financial_health.py ` then ` .\.venv\Scripts\python.exe -m unittest discover -s tests -v `.
- Sources: [FY2025 annual report](https://www.microsoft.com/investor/reports/ar25/index.html), [FY2026 annual report](https://www.microsoft.com/investor/reports/ar26/index.html), balance sheets, debt and lease notes. USD millions, June 30 balances. FY2026 short-term debt is zero in the balance sheet presentation and note 10 ties total borrowings to 40,294.
- Borrowings = short-term debt + current portion of long-term debt + noncurrent long-term debt. Finance-lease liabilities and operating-lease liabilities are separate from that total. Do not add them to total liabilities again. Net exposure here equals the selected gross exposure less cash, equivalents and short-term investments.
- FY2026 borrowings fell to 40,294 from 43,151 in FY2025; adding finance leases changes FY2026 gross exposure to 106,888, and adding operating leases as well changes it to 128,813. The finance-lease-inclusive definition yields 30,045 net exposure in FY2026 versus negative 5,242 in FY2025. This is a chosen analytical definition, not an issuer-reported debt metric.
- Current ratio uses current assets/current liabilities. Gross exposure/book equity depends on the selected definition. Balance sheet reconciles to liabilities plus equity.
- 30-minute learning plan after previous checkpoints: recall cash vs earnings (5 min); find the balance-sheet and notes (10 min); change the financing definition and explain signs and denominators (10 min); discuss debt maturity, uncommenced lease commitments and why liquidity metrics alone do not establish creditworthiness (5 min).

