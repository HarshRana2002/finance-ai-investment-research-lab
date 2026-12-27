# Session 7 | Financial data and SQL — technical preparation

Learning checkpoints remain pending. This is a small local data infrastructure prototype, not a live feed.

- [Point-in-time data demo](../reports/Financial-Data-Snapshot.html).
- Run ` .\.venv\Scripts\python.exe research_db.py --build ` to create the generated SQLite database data/lab_snapshot.sqlite3 and report. Query without writes to the project using ` .\.venv\Scripts\python.exe research_db.py --ticker MSFT --as-of 2025-07-31 `. The database is a generated snapshot; do not store manual edits in it.
- Each selected fact has company, fiscal year, period end, metric, amount, USD millions unit, investor-report URL, SEC filing index URL, filing date, conservative next-calendar-day availability, and UTC import time (not original retrieval time). A primary key rejects duplicate facts for the same source. Parameter binding prevents a ticker or date from becoming executable SQL.
- Filing index dates: [FY2025 July 30, 2025](https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/0000950170-25-100235-index.html); [FY2026 July 29, 2026](https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/0001193125-26-323660-index.htm). Older FY2024 income and balances are carried in the FY2025 source; cash flow facts are sourced from the FY2026 snapshot. Earlier vintages and later revisions are not yet comprehensively collected; do not claim genuine historical availability outside these specific sources. Date cutoff is conservative and does not model exchange sessions, intraday publication, or later revisions. Market price ingestion and corporate actions remain future work.
- 30-minute lesson: recall annual source amounts (5 min); inspect one SQL row and schema (10 min); run two as-of queries (10 min); explain why missing values must not become zero and why future data contaminates backtests (5 min).

