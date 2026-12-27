"""Cash conversion and cash capex research; fixed annual filing, USD millions."""
import csv
from pathlib import Path
from analysis import load_data

ROOT = Path(__file__).resolve().parent
SOURCE = "https://www.microsoft.com/investor/reports/ar26/index.html"
FIELDS = ("year", "net_income", "operating_cash_flow", "cash_ppe_additions_signed")


def read_cashflow(path=ROOT / "data/cash_flow.csv"):
    with Path(path).open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("Missing or unexpected cash flow columns")
        try:
            rows = [{key: int(row[key]) for key in FIELDS} for row in reader]
        except (TypeError, ValueError) as exc:
            raise ValueError("Missing or invalid cash flow amount") from exc
    if [row["year"] for row in rows] != [2024, 2025, 2026]:
        raise ValueError("Expected one row per fiscal year, FY2024-26")
    for row in rows:
        metrics(row)
    return rows


def metrics(row):
    """The filing reports cash PPE additions as negative investing cash flow."""
    ocf = row["operating_cash_flow"]
    capex = row["cash_ppe_additions_signed"]
    income = row["net_income"]
    if capex > 0:
        raise ValueError("Cash PPE additions must be signed as an outflow")
    if income <= 0:
        raise ValueError("Positive income required for this cash conversion case")
    return {"cash_capex": -capex, "fcf_proxy": ocf + capex,
            "ocf_to_net_income": ocf / income}


def reconcile(rows, original):
    """Cross-check overlapping historical totals without changing prior lessons."""
    by_year = {row["year"]: row for row in rows}
    for row in original:
        for key in ("net_income", "operating_cash_flow"):
            if by_year[row["year"]][key] != row[key]:
                raise ValueError(f"Historical mismatch: FY{row['year']} {key}")


def export(rows):
    data = [{**row, **metrics(row)} for row in rows]
    with (ROOT / "reports/MSFT-Cash-Flow.csv").open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(data[0]))
        writer.writeheader()
        writer.writerows(data)
    cells = "".join(
        f"<tr><th>FY{r['year']}</th><td>{r['net_income']:,}</td>"
        f"<td>{r['operating_cash_flow']:,}</td><td>{r['cash_capex']:,}</td>"
        f"<td>{r['fcf_proxy']:,}</td><td>{r['ocf_to_net_income']:.2f}x</td></tr>"
        for r in data
    )
    prior, latest = data[-2:]
    ocf_growth = latest["operating_cash_flow"] / prior["operating_cash_flow"] - 1
    capex_growth = latest["cash_capex"] / prior["cash_capex"] - 1
    fcf_growth = latest["fcf_proxy"] / prior["fcf_proxy"] - 1
    html = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MSFT | Cash flow and quality of earnings</title>
<style>body{{background:#eef3f6;color:#15344b;font:16px/1.5 system-ui;margin:0}}
main{{max-width:980px;margin:3vh auto;padding:4%;background:white}}
header{{color:#006f66;letter-spacing:2px;font-weight:700;font-size:13px}}
table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}}
td,th{{padding:10px;border-bottom:1px solid #cad5dd;text-align:right}}
th:first-child{{text-align:left}}.scroll{{overflow-x:auto}}a{{color:#006f66}}
.callout{{background:#eaf3ef;border-left:4px solid #00796d;padding:14px}}
footer{{margin-top:24px;font-size:14px}}input{{width:100%;max-width:450px}}
output{{font-weight:700;color:#006f66}}</style>
<main><header>MSFT / EQUITY RESEARCH / SESSION 03 PREPARATION</header>
<h1>More operating cash, less free cash flow?</h1>
<p>USD millions, fiscal year ended June 30. Actual historical figures.</p>
<div class="scroll"><table><thead><tr><th>Fiscal year</th><th>Net income</th>
<th>Operating cash flow</th><th>Cash capex</th><th>FCF proxy</th><th>Cash conversion</th>
</tr></thead><tbody>{cells}</tbody></table></div>
<p class="callout">FY2026 versus FY2025: operating cash flow {ocf_growth:+.1%},
cash capex {capex_growth:+.1%}, FCF proxy {fcf_growth:+.1%}.</p>
<h2>Explore an isolated cash capex scenario</h2>
<p>Hold FY2026 operating cash flow constant. Change capital spending to see its mechanical effect.
This is hypothetical, not a forecast.</p>
<label for="capex">Cash capex (USD millions)</label><br>
<input id="capex" type="range" min="0" max="180000" step="1" value="{latest['cash_capex']}">
<p>Cash capex: <output id="spend">{latest['cash_capex']:,}</output> &nbsp;
FCF proxy: <output id="fcf">{latest['fcf_proxy']:,}</output></p>
<button id="reset">Reset to reported FY2026</button>
<h2>Interpretation</h2><p>Cash conversion is operating cash flow divided by net income.
Cash FCF proxy is operating cash flow less positive cash PPE additions. More cash from operations
does not establish investment returns. Depreciation, working capital, tax timing and stock-based
compensation all matter. This proxy excludes noncash investment, finance-lease principal,
acquisitions and other investing outflows; it is not FCFF, FCFE or a measure of intrinsic value.</p>
<footer>Source: <a href="{SOURCE}">Microsoft 2026 Annual Report, consolidated cash flow statements</a>.
Earlier years cross-checked with Session 1. No market-price data or trading advice.
Learning checkpoint remains pending.</footer></main>
<script>const slider=document.getElementById('capex');
const format=n=>n.toLocaleString('en-US');
function update(){{const spend=Number(slider.value);document.getElementById('spend').value=format(spend);
document.getElementById('fcf').value=format({latest['operating_cash_flow']}-spend);}}
slider.addEventListener('input',update);
document.getElementById('reset').addEventListener('click',()=>{{slider.value={latest['cash_capex']};update();}});
update();</script></html>"""
    (ROOT / "reports/MSFT-Cash-Flow.html").write_text(html, encoding="utf-8")
    return data


if __name__ == "__main__":
    rows = read_cashflow()
    reconcile(rows, load_data())
    for row in export(rows):
        print(f"FY{row['year']}: cash FCF proxy {row['fcf_proxy']:,} USD million")

