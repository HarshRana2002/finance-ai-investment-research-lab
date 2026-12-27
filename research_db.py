"""Reproducible local SQL snapshot of selected filed annual financial facts."""
from contextlib import closing
import argparse
import datetime as dt
import html
import sqlite3
from pathlib import Path
from capital_returns import load_income
from apple_facts import apple_facts
from cashflow import read_cashflow
from financial_health import load_health

ROOT=Path(__file__).resolve().parent
DB=ROOT/"data/lab_snapshot.sqlite3"
FILING={
    2025:("2025-07-30","https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/0000950170-25-100235-index.html"),
    2026:("2026-07-29","https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/0001193125-26-323660-index.htm"),
}
SCHEMA="""CREATE TABLE facts(
 ticker TEXT NOT NULL, fiscal_year INTEGER NOT NULL, period_end TEXT NOT NULL,
 metric TEXT NOT NULL, value INTEGER NOT NULL, unit TEXT NOT NULL,
 source_url TEXT NOT NULL, filing_url TEXT NOT NULL, filed_on TEXT NOT NULL,
 available_on TEXT NOT NULL, imported_at_utc TEXT NOT NULL,
 PRIMARY KEY(ticker,fiscal_year,metric,source_url),
 CHECK(unit='USD millions'), CHECK(available_on > filed_on), CHECK(filed_on>period_end)
)"""
QUERY="""SELECT ticker, fiscal_year, metric, value, unit, filed_on, available_on, source_url
 FROM facts WHERE ticker=? AND available_on<=?
 ORDER BY fiscal_year, metric"""


def collect():
    income, balance, cashflow = load_income(),load_health(),read_cashflow()
    rows=[]
    imported=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    for a,b,c in zip(income,balance,cashflow,strict=True):
        if a["year"]!=b["year"] or a["year"]!=c["year"] or a["net_income"]!=c["net_income"]:
            raise ValueError("Mismatched source tables")
        year=a["year"]
        groups=(
            (2025 if year in (2024,2025) else 2026,
             {k:a[k] for k in ("revenue","operating_income","net_income")}),
            (2025 if year in (2024,2025) else 2026,
             {k:b[k] for k in ("cash","short_term_investments","current_assets","current_liabilities",
             "short_term","current_ltd","noncurrent_ltd","finance_lease_liabilities","operating_lease_liabilities",
             "equity","total_assets","total_liabilities")}),
            (2026, {k:c[k] for k in ("operating_cash_flow","cash_ppe_additions_signed")}),
        )
        for vintage,fields in groups:
            filed,filing_url=FILING[vintage]
            available=(dt.date.fromisoformat(filed)+dt.timedelta(days=1)).isoformat()
            source=f"https://www.microsoft.com/investor/reports/ar{vintage%100}/index.html"
            for metric,value in fields.items():
                rows.append(("MSFT",year,f"{year}-06-30",metric,value,"USD millions",
                             source,filing_url,filed,available,imported))
    rows.extend(apple_facts(imported))
    return rows


def build(rows=None):
    db=sqlite3.connect(":memory:")
    db.row_factory=sqlite3.Row
    db.execute(SCHEMA)
    try:
        db.executemany("INSERT INTO facts VALUES(?,?,?,?,?,?,?,?,?,?,?)",collect() if rows is None else rows)
        db.commit()
    except Exception:
        db.close()
        raise
    return db


def as_of(db,ticker="MSFT",date="2026-12-27"):
    dt.date.fromisoformat(date)
    return [dict(row) for row in db.execute(QUERY,(ticker,date))]


def render(db):
    # These queries are intentionally restricted to the selected data vintages.
    dates=("2025-07-30","2025-07-31","2026-07-29","2026-07-30")
    import json
    cases={d:as_of(db,date=d) for d in dates}
    return (ROOT/"docs/research_db.template").read_text(encoding="utf-8").replace("__DATA__",json.dumps(cases)).replace("__QUERY__",html.escape(QUERY))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--as-of",default="2026-12-27")
    parser.add_argument("--ticker",default="MSFT")
    parser.add_argument("--build",action="store_true",help="Regenerate dedicated SQLite file and demo")
    args=parser.parse_args()
    with closing(build()) as db:
        if args.build:
            # The file is generated output only, not a user's hand-edited database.
            with closing(sqlite3.connect(DB)) as disk:
                db.backup(disk)
            (ROOT/"reports/Financial-Data-Snapshot.html").write_text(render(db),encoding="utf-8")
        rows=as_of(db,args.ticker,args.as_of)
        print(f"{len(rows)} eligible facts on {args.as_of}")
        for row in rows:
            if row["metric"] in ("revenue","net_income","operating_cash_flow"):
                print(row["fiscal_year"],row["metric"],row["value"],row["unit"])

