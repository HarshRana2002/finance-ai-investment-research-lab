"""Historical reconciliation and fixed-tax sensitivity, USD millions."""
import csv
import json
from analysis import ROOT, load_data


def reconcile(row):
    pretax = row["operating_income"] + row["other"]
    if pretax != row["pretax"] or pretax - row["tax"] != row["net_income"]:
        raise ValueError(f"FY{row['year']} does not reconcile")
    if row["revenue"] <= 0:
        raise ValueError("Expected positive revenue")
    return row


def statements():
    with (ROOT / "data/income_bridge.csv").open(encoding="utf-8-sig") as source:
        extra = [{k: int(v) for k, v in r.items()} for r in csv.DictReader(source)]
    if [r["year"] for r in extra] != [2024, 2025]:
        raise ValueError("Missing, duplicate or misordered year")
    return [reconcile(a | b) for a, b in zip(load_data(), extra, strict=True)]


def contributions(old, new):
    def change(key):
        return 100 * (new[key]/new["revenue"] - old[key]/old["revenue"])
    return [change("operating_income"), change("other"), -change("tax"), change("net_income")]


def scenario(row, expense):
    net = row["operating_income"] - expense - row["tax"]
    return [f"{net:,}", f"{net/row['revenue']:.2%}", f"{net-row['net_income']:+,}"]


def render():
    old, new = statements()
    table = ""
    for title, key in [("Operating profit","operating_income"), ("Other income / (expense)","other"),
                       ("Pretax profit","pretax"), ("Tax provision (subtract)","tax"),
                       ("Net income","net_income"), ("Revenue","revenue")]:
        table += f"<tr><th>{title}</th><td>{old[key]:,}</td><td>{new[key]:,}</td></tr>"
    bars = ""
    for label, value in zip(["Operations","Other income / expense","Tax effect","Net margin change"],
                            contributions(old, new)):
        width = abs(value)*40
        left = 50-width if value < 0 else 50
        color = "#bf542b" if value < 0 else "#08796f"
        bars += f'<div>{label}<span><i style="left:{left}%;width:{width}%;background:{color}"></i></span><b>{value:+.2f}</b></div>'
    cases = [scenario(new, x) for x in (4901, 3901, 1646, 0)]
    template = (ROOT / "docs/bridge.template").read_text(encoding="utf-8-sig")
    return template.replace("@table",table).replace("@bars",bars).replace("@cases",json.dumps(cases))


if __name__ == "__main__":
    (ROOT / "reports/MSFT-Bridge.html").write_text(render(), encoding="utf-8")
