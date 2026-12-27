"""Selected annual Apple facts from its FY2026 10-K; USD millions."""
import csv
from pathlib import Path
SOURCE="https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm"
FILING="https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/0000320193-26-000026-index.htm"
METRICS=("revenue","operating_income","net_income","operating_cash_flow","cash_ppe_additions_signed")
ROOT=Path(__file__).resolve().parent


def apple_facts(imported):
    with (ROOT/"data/apple_annual.csv").open(encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f)
        if tuple(reader.fieldnames or ()) != ("year","period_end",*METRICS):
            raise ValueError("Unexpected Apple annual columns")
        rows=list(reader)
    if [r["year"] for r in rows]!=["2024","2025","2026"]:
        raise ValueError("Expected unique annual Apple observations")
    facts=[]
    for row in rows:
        for metric in METRICS:
            value=int(row[metric])
            if (metric=="cash_ppe_additions_signed" and value>0) or (metric!="cash_ppe_additions_signed" and value<=0):
                raise ValueError("Unexpected sign in Apple facts")
            facts.append(("AAPL",int(row["year"]),row["period_end"],metric,value,"USD millions",SOURCE,FILING,
                          "2026-11-03","2026-11-04",imported))
    return facts

