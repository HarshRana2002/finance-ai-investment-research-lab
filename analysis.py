"""Reproduce a historical Microsoft comparison with standard Python."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load_data():
    with (ROOT / "data/msft.csv").open(encoding="utf-8-sig") as file:
        rows = [{k: int(v) for k, v in row.items()} for row in csv.DictReader(file)]
    if [r["year"] for r in rows] != [2024, 2025]:
        raise ValueError("Expected FY2024 then FY2025")
    return rows


def margins(row):
    revenue = row["revenue"]
    if revenue <= 0:
        raise ValueError("Revenue must be positive")
    return row["operating_income"] / revenue, row["net_income"] / revenue


def growth(current, previous):
    if previous <= 0:
        raise ValueError("Positive base required")
    return current / previous - 1


def debt(row):
    return row["short_term"] + row["current_ltd"] + row["noncurrent_ltd"]


def report(old, new):
    op0, net0 = margins(old)
    op1, net1 = margins(new)
    change = growth(new["revenue"], old["revenue"])
    print(f"Revenue growth {change:.2%} | Operating margin {op1:.2%} | Net margin {net1:.2%}")
    bars = ""
    for title, key in [("Revenue","revenue"), ("Operating income","operating_income"),
                       ("Net income","net_income"), ("Operating cash flow","operating_cash_flow"),
                       ("Borrowings","debt")]:
        bars += f"<h2>{title}</h2>"
        for row in (old, new):
            value = debt(row) if key == "debt" else row[key]
            bars += f"""<div>FY{row['year']}<span><i style="width:{value/300000:.4%}"></i></span>
                        <b>{value:,}</b></div>"""
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MSFT | Annual comparison</title>
<style>
body{{background:#eef3f6;color:#15344b;font:16px/1.5 system-ui;margin:0}}
main{{max-width:740px;margin:3vh auto;padding:4%;background:white}}
header{{color:#006f66;font-weight:700;letter-spacing:2px;font-size:13px}}
h1{{font-size:clamp(24px,5vw,38px);line-height:1.15;margin:14px 0}}
h2{{font-size:16px;margin:18px 0 4px}}
div{{display:grid;grid-template-columns:64px 1fr 72px;gap:8px;align-items:center;font-variant-numeric:tabular-nums;font-size:14px}}
b{{text-align:right}}span,i{{display:block;background:#eff3f7;height:12px}}
i{{background:#91aabe}}div+div i{{background:#00796d}}
footer{{margin-top:22px;border-top:1px solid #cad5dd;padding-top:12px;font-size:13px}}a{{color:#006f66}}
</style><main><header>MSFT &nbsp; / &nbsp; EQUITY RESEARCH &nbsp; 01</header>
<h1>Microsoft grew revenue {change:.2%}</h1>
<p>Operating margin rose from {op0:.2%} to {op1:.2%}. Net margin moved from
{net0:.2%} to {net1:.2%}, a gain of {(net1-net0)*100:.2f} percentage points.</p>
<strong>USD millions · June 30 fiscal year-end</strong>
{bars}
<footer>All bars start at zero and share a 300,000 ceiling. Borrowings are year-end balances
excluding leases. Other values cover the full year.<br>
Source: <a href="https://www.microsoft.com/investor/reports/ar25/index.html">Microsoft 2025 Annual Report</a>
· Historical teaching case</footer></main></html>"""


if __name__ == "__main__":
    output = ROOT / "reports/msft.html"
    output.parent.mkdir(exist_ok=True)
    output.write_text(report(*load_data()), encoding="utf-8")
