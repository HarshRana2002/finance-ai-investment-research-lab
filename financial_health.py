"""Microsoft balance sheet and financing exposure in USD millions."""
import csv
import json
from pathlib import Path
from analysis import load_data, debt

ROOT = Path(__file__).resolve().parent
FIELDS = ("year","cash","short_term_investments","current_assets","current_liabilities",
          "short_term","current_ltd","noncurrent_ltd","finance_lease_liabilities",
          "operating_lease_liabilities","equity","total_assets","total_liabilities")


def load_health(path=ROOT / "data/financial_health.csv"):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader=csv.DictReader(f)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("Unexpected balance-sheet columns")
        try:
            rows=[{k:int(row[k]) for k in FIELDS} for row in reader]
        except (ValueError,TypeError) as exc:
            raise ValueError("Missing or invalid balance-sheet value") from exc
    if [r["year"] for r in rows] != [2024,2025,2026]:
        raise ValueError("Expected unique FY2024-26 in order")
    for row in rows:
        health(row)
    return rows


def health(row, definition="borrowings"):
    if any(row[k] < 0 for k in FIELDS[1:]):
        raise ValueError("Amounts must be nonnegative in this case")
    if row["equity"] <= 0 or row["current_liabilities"] <= 0:
        raise ValueError("Positive denominators required for case ratios")
    if row["total_assets"] != row["total_liabilities"] + row["equity"]:
        raise ValueError("Balance sheet does not reconcile")
    borrowed=debt(row)
    if definition == "borrowings":
        gross=borrowed
    elif definition == "finance":
        gross=borrowed+row["finance_lease_liabilities"]
    elif definition == "all_leases":
        gross=borrowed+row["finance_lease_liabilities"]+row["operating_lease_liabilities"]
    else:
        raise ValueError("Unknown debt definition")
    liquid=row["cash"]+row["short_term_investments"]
    return {"gross":gross, "liquid":liquid, "net":gross-liquid,
            "current_ratio":row["current_assets"]/row["current_liabilities"],
            "gross_to_equity":gross/row["equity"]}


def reconcile(rows, original):
    by_year={r["year"]:r for r in rows}
    for row in original:
        for k in ("short_term","current_ltd","noncurrent_ltd"):
            if by_year[row["year"]][k] != row[k]:
                raise ValueError("Debt mismatch with Session 1")


def report(rows):
    definitions=("borrowings","finance","all_leases")
    payload=[{"year":r["year"],"borrowings":debt(r),
              "finance_leases":r["finance_lease_liabilities"],
              "operating_leases":r["operating_lease_liabilities"],
              "current_assets":r["current_assets"],"current_liabilities":r["current_liabilities"],
              "equity":r["equity"],"scenarios":{d:health(r,d) for d in definitions}}
             for r in rows]
    return (ROOT/"docs/financial_health.template").read_text(encoding="utf-8").replace("__DATA__",json.dumps(payload))


if __name__=="__main__":
    rows=load_health()
    reconcile(rows,load_data())
    (ROOT/"reports/MSFT-Financial-Health.html").write_text(report(rows),encoding="utf-8")
    for row in rows:
        print(row["year"],health(row,"finance"))

