"""Reproducible fixed-rule research with common date windows, cost stress and reference benchmark."""
import argparse
import datetime as dt
import html
import json
import math
import random
from pathlib import Path
from backtest import LOOKBACK,signals,run
from price_pipeline import load_prices

ROOT=Path(__file__).resolve().parent
COSTS=(0,20,50,100)

def study(groups,assets,reference):
    ids=(*assets,reference)
    if len(set(ids))!=3 or any(t not in groups for t in ids):
        raise ValueError("Require two distinct assets and a distinct benchmark")
    dates=[d for d,_ in groups[reference]]
    if any([d for d,_ in groups[t]]!=dates for t in ids):
        raise ValueError("All assets and reference must use the same dates")
    if len(dates)<121:
        raise ValueError("Require at least 121 aligned daily observations")
    returns={t:[y[1]/x[1]-1 for x,y in zip(groups[t],groups[t][1:])] for t in ids}
    cutoff=int((len(dates)-1)*.7)
    windows={"early":(LOOKBACK+1,cutoff),"later":(cutoff,len(dates)-1)}
    output={}
    for asset in assets:
        pos=signals(returns[asset])
        output[asset]={}
        for segment,(lo,hi) in windows.items():
            a=returns[asset][lo:hi]; b=returns[reference][lo:hi]
            output[asset][segment]={"start":dates[lo+1].isoformat(),"end":dates[hi].isoformat(),
                "days":hi-lo,"cases":{str(c):{"momentum":run(a,pos[lo:hi],c),
                "buyhold":run(a,[1]*len(a),c),"reference":run(b,[1]*len(b),c)} for c in COSTS}}
    return output

def synth():
    rng=random.Random(715)
    group={t:[] for t in ("DEMO-A","DEMO-B","DEMO-REF")}
    values={t:100.0 for t in group}
    date=dt.date(2024,1,2)
    for n in range(501):
        while date.weekday()>=5:date+=dt.timedelta(days=1)
        market=rng.gauss(.0002,.012)
        for t in group:
            r=market+(rng.gauss(0,.008) if t!="DEMO-REF" else rng.gauss(0,.003))
            if n:values[t]*=1+r
            group[t].append((date,values[t]))
        date+=dt.timedelta(days=1)
    return group

def render(groups,assets,reference,meta):
    data=study(groups,assets,reference)
    template=(ROOT/"docs/historical_research.template").read_text(encoding="utf-8")
    kind=meta["data_kind"]
    title="Actual historical prices - private research" if kind=="historical" else "Synthetic example - not historical performance"
    tokens={"__DATA__":json.dumps(data,allow_nan=False).replace("<","\\u003c"),
        "__ASSETS__":"".join(f'<option value="{html.escape(a,quote=True)}">{html.escape(a)}</option>' for a in assets),
        "__REFERENCE__":html.escape(reference),"__KIND__":html.escape(title),
        "__SOURCE__":html.escape(meta["source"]),
        "__RETRIEVED__":html.escape(meta.get("retrieved_at","Reproducible fixed seed")),
        "__BACK__":"../reports/index.html" if kind=="historical" else "index.html"}
    for k,v in tokens.items():template=template.replace(k,v)
    return template

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path);p.add_argument("--metadata",type=Path);p.add_argument("--as-of")
    p.add_argument("--demo",action="store_true")
    a=p.parse_args()
    if a.demo:
        group=synth();assets=("DEMO-A","DEMO-B");reference="DEMO-REF"
        meta={"data_kind":"synthetic","source":"Deterministic fictional return paths, seed 715; dates are illustrative weekdays, not exchange calendar."}
        target=ROOT/"reports/Historical-Strategy-Demo.html"
    else:
        if not(a.input and a.metadata and a.as_of):p.error("Supply input, metadata and as-of or --demo")
        meta=json.loads(a.metadata.read_text(encoding="utf-8-sig"))
        with a.input.open(encoding="utf-8-sig",newline="") as f:group,_,_=load_prices(f,meta,a.as_of)
        assets=("MSFT","AAPL");reference="SPY"
        target=ROOT/"local_outputs/Historical-Strategy-Research.html"
        target.parent.mkdir(exist_ok=True)
    target.write_text(render(group,assets,reference,meta),encoding="utf-8")
    print("Saved",target)
    if not a.demo:
        for ticker,segments in study(group,assets,reference).items():
            later=segments["later"]
            # Minimal aggregate summary; the full data and results remain local.
            print(ticker,later["start"],later["end"],
                  {key:round(value["return"]*100,2) for key,value in later["cases"]["20"].items()})
if __name__=="__main__":main()
