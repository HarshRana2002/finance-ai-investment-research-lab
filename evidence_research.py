"""Deterministic evidence retrieval for a future AI research assistant; no model API."""
from contextlib import closing
import argparse
import json
from pathlib import Path
from research_db import as_of,build
ROOT=Path(__file__).resolve().parent
QUESTIONS={
    "profitability":("revenue","operating_income","net_income"),
    "cash_flow":("operating_cash_flow","cash_ppe_additions_signed"),
    "liquidity":("current_assets","current_liabilities","cash","short_term_investments"),
    "valuation":("market_price","diluted_shares","fcff"),
}


def evidence(db,ticker,year,topic,date):
    if topic not in QUESTIONS:
        raise ValueError("Unknown evidence question")
    rows=as_of(db,ticker,date)
    selected={}
    for row in rows:
        if row["fiscal_year"]==year and row["metric"] in QUESTIONS[topic]:
            if row["metric"] in selected:
                raise ValueError("Ambiguous versions require explicit selection")
            selected[row["metric"]]=row
    missing=[key for key in QUESTIONS[topic] if key not in selected]
    derived={}
    if not missing:
        val={key:row["value"] for key,row in selected.items()}
        if topic=="profitability" and val["revenue"]>0:
            derived={"operating_margin":val["operating_income"]/val["revenue"],
                     "net_margin":val["net_income"]/val["revenue"]}
        if topic=="cash_flow":
            derived={"cash_fcf_proxy":val["operating_cash_flow"]+val["cash_ppe_additions_signed"]}
        if topic=="liquidity" and val["current_liabilities"]>0:
            derived={"current_ratio":val["current_assets"]/val["current_liabilities"]}
    return {"ticker":ticker,"fiscal_year":year,"topic":topic,"as_of":date,"facts":list(selected.values()),
            "missing":missing,"derived":derived,"status":"insufficient_evidence" if missing else "supported"}


def report(db):
    dates=("2025-07-31","2026-07-30","2026-11-04","2026-12-27")
    cases={f"{ticker}|{year}|{topic}|{date}":evidence(db,ticker,year,topic,date)
           for ticker in ("MSFT","AAPL") for year in (2024,2025,2026)
           for topic in QUESTIONS for date in dates}
    return (ROOT/"docs/evidence_research.template").read_text(encoding="utf-8").replace("__DATA__",json.dumps(cases))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--ticker",default="MSFT")
    p.add_argument("--year",type=int,default=2026)
    p.add_argument("--topic",choices=QUESTIONS,default="profitability")
    p.add_argument("--as-of",default="2026-12-27")
    p.add_argument("--build",action="store_true")
    a=p.parse_args()
    with closing(build()) as db:
        if a.build:
            (ROOT/"reports/Research-Evidence-Assistant.html").write_text(report(db),encoding="utf-8")
        print(json.dumps(evidence(db,a.ticker,a.year,a.topic,a.as_of),indent=2))

