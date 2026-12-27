# Session 1 | 30–40 minutes

Goal — reproduce the Microsoft comparison and explain how much of each sales dollar became profit. An analyst uses this check before carrying a margin assumption into a forecast.

1. **5 min** Open the project folder in VS Code. Open analysis.py and data/msft.csv side by side. Use the README commands to run the analysis. Expect 14.93% growth, 45.62% operating margin and 36.15% net margin.
2. **10 min** Open the annual report linked in the README. Find Income Statements. Match both years of total revenue to the CSV. The annual report puts the newer year first. The CSV puts the older one first. Divide the increase of 36,602 by 245,122. Why is the denominator the older year?
3. **10 min** In analysis.py, find margins(). A row is a dictionary, so row["net_income"] retrieves one number by name. The function returns two ratios. The format .2% converts a ratio to a percentage with two decimal places. Try 101832 / 281724 in a calculator. About 36 cents of each sales dollar remained after all expenses and taxes.
4. **5 min** Inside report(), immediately below the line starting with change =, add the following indented line, save and rerun.

        print(f"Operating margin change {(op1 - op0) * 100:.2f} percentage points")

5. **5 min** Expect 0.98 percentage points. Run the tests in the README. All five should pass. As a second check, compare the growth result with the rounded 15% increase in the annual report. Tests catch regressions but cannot establish that every input was copied correctly.

**Interview practice** How can sales rise almost 15% while net margin barely moves? Use the distinction between dollars earned and profit per dollar of sales. Which two lines between operating and net income would you investigate?

## Progress and decisions | 2026-12-24

- Prepared locally — Python environment, Git repository, historical CSV, analysis, chart and tests.
- Awaiting the learner — run the exercise and explain the result in your own words.
- Chose FY2024–25 for a reproducible comparison from one filing. Start with standard Python to expose the arithmetic. Keep AI, live trading and external deployment out of this session.
- Next session — reconcile operating profit to net income using other income or expense and income tax. Then verify debt and operating cash flow against their statements.
- GitHub publication, SQL ingestion, dashboards and AI remain future work.
