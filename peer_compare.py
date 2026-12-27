"""Comparable historical margins and cash flow, drawn from selected SQL facts."""
from contextlib import closing
import json
from pathlib import Path
from research_db import build,as_of
from apple_facts import METRICS

ROOT=Path(__file__).resolve().parent


def comparable(db,ticker,date):
    rows=as_of(db,ticker,date)
    grouped={}
    for r in rows:
        if r["metric"] in METRICS:
            if r["metric"] in grouped.setdefault(r["fiscal_year"],{}):
                raise ValueError("Multiple eligible vintages require explicit selection")
            grouped[r["fiscal_year"]][r["metric"]]=r["value"]
    result=[]
    for year,row in sorted(grouped.items()):
        if not set(METRICS).issubset(row):
            continue  # incompleteness is not zero
        r= row["revenue"]
        if r<=0 or row["cash_ppe_additions_signed"]>0:
            raise ValueError("Invalid metric sign")
        prior=grouped.get(year-1,{}).get("revenue")
        result.append({"ticker":ticker,"year":year,**row,
                       "revenue_growth":r/prior-1 if prior and prior>0 else None,
                       "operating_margin":row["operating_income"]/r,
                       "net_margin":row["net_income"]/r,
                       "fcf_proxy":row["operating_cash_flow"]+row["cash_ppe_additions_signed"],
                       "fcf_margin":(row["operating_cash_flow"]+row["cash_ppe_additions_signed"])/r})
    return result


def report(db):
    data=[r for ticker in ("MSFT","AAPL") for r in comparable(db,ticker,"2026-12-27")]
    return (ROOT/"docs/peer_compare.template").read_text(encoding="utf-8").replace("__DATA__",json.dumps(data))


if __name__=="__main__":
    with closing(build()) as db:
        (ROOT/"reports/Tech-Peer-Comparison.html").write_text(report(db),encoding="utf-8")
        for ticker in ("MSFT","AAPL"):
            print(comparable(db,ticker,"2026-12-27")[-1])

