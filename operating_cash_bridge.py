"""Reconcile Microsoft net income to operating cash flow, USD millions."""
import csv
import html
import json
from pathlib import Path

from cashflow import SOURCE, read_cashflow

ROOT = Path(__file__).resolve().parent
ADJUSTMENTS = (
    "depreciation_amortization_other", "stock_based_compensation",
    "investment_derivative_losses_gains", "deferred_taxes",
)
OPERATING_CHANGES = (
    "receivables", "inventories", "other_current_assets", "other_long_term_assets",
    "payables", "unearned_revenue", "income_taxes", "other_current_liabilities",
    "other_long_term_liabilities",
)
FIELDS = ("year", "net_income", *ADJUSTMENTS, *OPERATING_CHANGES)
LABELS = {
    "net_income": "Net income",
    "depreciation_amortization_other": "Depreciation, amortization and other",
    "stock_based_compensation": "Stock-based compensation expense",
    "investment_derivative_losses_gains": "Net investment / derivative losses (gains)",
    "deferred_taxes": "Deferred income taxes",
    "receivables": "Accounts receivable", "inventories": "Inventories",
    "other_current_assets": "Other current assets", "other_long_term_assets": "Other long-term assets",
    "payables": "Accounts payable", "unearned_revenue": "Unearned revenue",
    "income_taxes": "Income taxes", "other_current_liabilities": "Other current liabilities",
    "other_long_term_liabilities": "Other long-term liabilities",
}


def load_bridge(path=ROOT / "data/ocf_bridge.csv"):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("Unexpected cash bridge columns")
        try:
            rows = [{k: int(r[k]) for k in FIELDS} for r in reader]
        except (TypeError, ValueError) as exc:
            raise ValueError("Missing or invalid bridge figure") from exc
    if [r["year"] for r in rows] != [2024, 2025, 2026]:
        raise ValueError("Expected FY2024-26 in order")
    return rows


def bridge(row):
    adjustments = sum(row[k] for k in ADJUSTMENTS)
    changes = sum(row[k] for k in OPERATING_CHANGES)
    return {"net_income": row["net_income"], "adjustments": adjustments,
            "operating_changes": changes,
            "operating_cash_flow": row["net_income"] + adjustments + changes}


def reconcile(rows, cashflow):
    expected = {r["year"]: r for r in cashflow}
    if {r["year"] for r in rows} != set(expected):
        raise ValueError("Mismatched fiscal years")
    for row in rows:
        truth = expected[row["year"]]
        for field in ("net_income", "operating_cash_flow"):
            if bridge(row)[field] != truth[field]:
                raise ValueError(f"FY{row['year']} {field} failed reconciliation")


def report(rows):
    payload = [{"year": r["year"], "summary": bridge(r),
                "details": [{"label": LABELS[k], "value": r[k]} for k in FIELDS[1:]]}
               for r in rows]
    options = "".join(f'<option value="{row["year"]}">FY{row["year"]}</option>' for row in rows)
    template = (ROOT / "docs/ocf_bridge.template").read_text(encoding="utf-8")
    return (template.replace("__DATA__", json.dumps(payload))
            .replace("__OPTIONS__", options).replace("__SOURCE__", html.escape(SOURCE)))


if __name__ == "__main__":
    rows = load_bridge()
    reconcile(rows, read_cashflow())
    path = ROOT / "reports/MSFT-Operating-Cash-Bridge.html"
    path.write_text(report(rows), encoding="utf-8")
    for row in rows:
        print(f"FY{row['year']}: {bridge(row)['operating_cash_flow']:,} USD million (reconciled)")

