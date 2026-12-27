# Session 3 | Cash flow and quality of earnings — prepared, not completed

Session 2 knowledge assessment remains pending. This is supporting technical material only.

- Source: [Microsoft FY2026 Annual Report](https://www.microsoft.com/investor/reports/ar26/index.html), consolidated cash flow statements, USD millions. FY2024–26 ending June 30. Historical FY2024 and FY2025 income and OCF match Session 1. Signed cash additions to property and equipment are negative.
- Run from the existing project in PowerShell:
  - ` .\.venv\Scripts\python.exe cashflow.py `
  - ` .\.venv\Scripts\python.exe -m unittest discover -s tests -v `
- Open [interactive cash flow demo](../reports/MSFT-Cash-Flow.html) or [Excel-compatible CSV](../reports/MSFT-Cash-Flow.csv).
- Cash conversion = net cash from operations / net income. Cash FCF proxy = OCF + signed PPE additions (or OCF minus positive cash capex; never both).
- FY2026 vs FY2025: OCF rose 34.4%, cash capex rose 79.6%, cash FCF proxy declined 6.5%. This is a historical cash bridge, not a valuation or forecast. It excludes noncash acquisitions of PP&E, finance-lease principal and other investing uses. Review notes 6 and 13 for additional context.

## After the Session 2 checkpoint
30 minutes: 5 min recall; 10 min reconcile cash vs earnings and identify working-capital and noncash adjustments; 10 min run the module and change the capex slider; 5 min explain why rising OCF does not necessarily increase FCF and what information is needed to judge future returns. Keep learning completion pending until the learner explains it independently. Real transactions remain out of scope.


## Additional operating cash-flow reconciliation
- Open [interactive operating cash bridge](../reports/MSFT-Operating-Cash-Bridge.html), or run ` .\.venv\Scripts\python.exe operating_cash_bridge.py `.
- The signed reported adjustment lines in data/ocf_bridge.csv (Microsoft FY2026 annual report, cash-flow statement) reconcile exactly to operating cash flow. The FY2026 bridge starts at 133,749, adds 54,081 of reconciliation adjustments, then subtracts 4,895 of net changes in operating assets and liabilities, ending at 182,935 (USD millions).
- Investigate which changes may repeat, and distinguish accounting add-backs from genuine economic value. Do not advance learning checkpoints on technical completion alone.
