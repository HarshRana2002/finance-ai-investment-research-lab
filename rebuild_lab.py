"""Rebuild every generated report, verify dashboard links and run all tests."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import shutil
import subprocess
import sys
from urllib.parse import urlsplit,unquote

ROOT=Path(__file__).resolve().parent
MODULES=[
    ("analysis.py",),("bridge.py",),("cashflow.py",),("operating_cash_bridge.py",),
    ("financial_health.py",),("order_book.py",),("capital_returns.py",),
    ("research_db.py","--build"),("peer_compare.py",),("valuation.py",),("portfolio.py",),
    ("tail_risk.py",),("backtest.py",),("robustness.py",),("evidence_research.py","--build"),("historical_research.py","--demo"),
]


class ReportParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
        self.scripts=[]
        self.active=False

    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=="a" and "href" in attrs:
            self.links.append(attrs["href"])
        if tag=="script" and "src" not in attrs:
            self.active=True
            self.scripts.append("")

    def handle_endtag(self,tag):
        if tag=="script":
            self.active=False

    def handle_data(self,data):
        if self.active:
            self.scripts[-1]+=data


def verify_links():
    index=ROOT/"reports/index.html"
    parser=ReportParser()
    parser.feed(index.read_text(encoding="utf-8-sig"))
    count=0
    for link in parser.links:
        parsed=urlsplit(link)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        target=(index.parent/unquote(parsed.path)).resolve()
        if ROOT not in target.parents or not target.is_file():
            raise ValueError(f"Missing or out-of-project dashboard link: {link}")
        count+=1
    return count


def verify_javascript():
    node=shutil.which("node")
    if not node:
        return None
    count=0
    for report in sorted((ROOT/"reports").glob("*.html")):
        parser=ReportParser()
        parser.feed(report.read_text(encoding="utf-8-sig"))
        for script in parser.scripts:
            result=subprocess.run([node,"--check","-"],input=script.encode("utf-8"),capture_output=True,timeout=15)
            if result.returncode:
                raise ValueError(f"{report.name}: JavaScript syntax error: {result.stderr.decode("utf-8",errors="replace")}")
            count+=1
    return count


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--verify-only",action="store_true")
    a=p.parse_args()
    if not a.verify_only:
        for args in MODULES:
            print(f"Rebuilding {args[0]}...",flush=True)
            subprocess.run([sys.executable,"-B",*args],cwd=ROOT,check=True,stdout=subprocess.DEVNULL)
    print(f"Verified {verify_links()} local dashboard links.")
    js=verify_javascript()
    print("Node.js unavailable; browser script syntax check skipped." if js is None else f"Verified syntax of {js} inline browser scripts.")
    subprocess.run([sys.executable,"-B","-m","unittest","discover","-s","tests","-q"],cwd=ROOT,check=True)
    print("Local build verification complete. No publication or network deployment.")


if __name__=="__main__":
    main()

