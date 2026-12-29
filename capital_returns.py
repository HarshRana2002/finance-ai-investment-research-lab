"""Historical DuPont ROE and explicitly simplified ROIC illustrative proxy."""
from pathlib import Path
import csv
import json
from analysis import load_data, debt
from financial_health import load_health
from cashflow import read_cashflow

ROOT=Path(__file__).resolve().parent
TAX_RATE=0.25  # illustrative normalized tax assumption, not issuer's effective tax rate


def load_income(path=ROOT/"data/capital_income.csv"):
    with Path(path).open(encoding="utf-8-sig",newline="") as f:
        rows=[{k:int(v) for k,v in row.items()} for row in csv.DictReader(f)]
    if [r["year"] for r in rows] != [2024,2025,2026]:
        raise ValueError("Expected unique FY2024-26")
    return rows


def invested_capital(b, include_finance_leases=True):
    return (b["equity"]+debt(b)+(b["finance_lease_liabilities"] if include_finance_leases else 0)
            -b["cash"]-b["short_term_investments"])


def returns(income, previous, current, tax_rate=TAX_RATE, include_finance_leases=True):
    if current["year"] != income["year"] or previous["year"] != current["year"]-1:
        raise ValueError("Income and consecutive fiscal-year balances must align")
    if not 0 <= tax_rate < 1:
        raise ValueError("Tax assumption must be between zero and one")
    assets=(previous["total_assets"]+current["total_assets"])/2
    equity=(previous["equity"]+current["equity"])/2
    capital=(invested_capital(previous,include_finance_leases)+invested_capital(current,include_finance_leases))/2
    if min(assets,equity,capital,income["revenue"]) <= 0:
        raise ValueError("Positive denominators required")
    margin=income["net_income"]/income["revenue"]
    turnover=income["revenue"]/assets
    leverage=assets/equity
    nopat=income["operating_income"]*(1-tax_rate)
    return {"margin":margin,"turnover":turnover,"leverage":leverage,
            "roe":income["net_income"]/equity,"dupont":margin*turnover*leverage,
            "nopat_proxy":nopat,"average_capital":capital,"roic_proxy":nopat/capital}


def make_cases():
    income=load_income()
    balance=load_health()
    for earlier in load_data():
        matched=next(r for r in income if r["year"]==earlier["year"])
        for k in ("revenue","operating_income","net_income"):
            if earlier[k] != matched[k]:
                raise ValueError("Historic income mismatch")
    for a,b in zip(income,read_cashflow()):
        if a["year"]!=b["year"] or a["net_income"]!=b["net_income"]:
            raise ValueError("Cashflow dataset mismatch")
    return [{"year":income[i]["year"],"inclusive":returns(income[i],balance[i-1],balance[i]),
             "exclusive":returns(income[i],balance[i-1],balance[i],include_finance_leases=False)}
            for i in range(1,len(income))]


def report(cases):
    return (ROOT/"docs/capital_returns.template").read_text(encoding="utf-8").replace("__DATA__",json.dumps(cases))


if __name__=="__main__":
    cases=make_cases()
    (ROOT/"reports/MSFT-Capital-Returns.html").write_text(report(cases),encoding="utf-8")
    for c in cases:
        print(c["year"],c["inclusive"])

