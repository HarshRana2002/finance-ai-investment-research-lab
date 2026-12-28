"""Import user-authorized adjusted-price CSVs and calculate aligned return/risk snapshots."""
import argparse
import csv
import datetime as dt
import html
import json
import math
import random
import statistics
from pathlib import Path
from backtest import run,signals,LOOKBACK
from tail_risk import risk_metrics
ROOT=Path(__file__).resolve().parent
FIELDS=("date","ticker","adjusted_close","currency")


def load_prices(stream,metadata,as_of):
    cutoff=dt.date.fromisoformat(as_of)
    if metadata.get("data_kind") not in ("historical","synthetic"):
        raise ValueError("Specify historical or synthetic data_kind")
    for key in ("source","adjustment_method","retrieved_at"):
        if not isinstance(metadata.get(key),str) or not metadata[key].strip():
            raise ValueError(f"Missing source metadata: {key}")
    # Timestamp must carry a timezone so retrieval provenance is explicit.
    stamp=dt.datetime.fromisoformat(metadata["retrieved_at"].replace("Z","+00:00"))
    if stamp.tzinfo is None:
        raise ValueError("retrieved_at requires timezone")
    if metadata.get("adjusted_for") != "splits_and_distributions":
        raise ValueError("Confirm the input series is adjusted for splits and distributions")
    reader=csv.DictReader(stream)
    if tuple(reader.fieldnames or ())!=FIELDS:
        raise ValueError("Expected date,ticker,adjusted_close,currency")
    groups={}
    currencies={}
    excluded=0
    for row in reader:
        date=dt.date.fromisoformat(row["date"])
        ticker=row["ticker"].strip().upper()
        if not ticker or not ticker.replace(".","").replace("-","").isalnum():
            raise ValueError("Invalid ticker")
        try:
            value=float(row["adjusted_close"])
        except (TypeError,ValueError) as exc:
            raise ValueError("Invalid adjusted close") from exc
        if not math.isfinite(value) or value<=0:
            raise ValueError("Adjusted close must be finite and positive")
        currency=row["currency"].strip().upper()
        if len(currency)!=3 or not currency.isalpha():
            raise ValueError("Currency must be a three-letter code")
        if ticker in currencies and currencies[ticker]!=currency:
            raise ValueError("Mixed currencies within instrument")
        currencies[ticker]=currency
        observations=groups.setdefault(ticker,[])
        if observations and date<=observations[-1][0]:
            raise ValueError("Duplicate or non-ascending date within ticker")
        observations.append((date,value))
        if date>cutoff: excluded+=1
    selected={t:[(d,p) for d,p in rows if d<=cutoff] for t,rows in groups.items()}
    if not selected or any(len(rows)<3 for rows in selected.values()):
        raise ValueError("Need at least 3 eligible observations per ticker")
    if len(set(currencies.values()))!=1:
        raise ValueError("Cross-currency portfolios require FX adjustment")
    calendars=[tuple(d for d,_ in rows) for rows in selected.values()]
    if any(dates!=calendars[0] for dates in calendars[1:]):
        raise ValueError("Date coverage differs across tickers; reconcile source calendars rather than fill missing prices")
    return selected, currencies, excluded


def analyze(groups,currencies,excluded,meta,as_of):
    returns={t:[b[1]/a[1]-1 for a,b in zip(rows,rows[1:])] for t,rows in groups.items()}
    results={}
    for t,rr in returns.items():
        r=risk_metrics(rr,95,start=100000)
        results[t]={"currency":currencies[t],"return":math.prod(1+x for x in rr)-1,
                    "annualized_volatility":r["annualized_volatility"],"max_drawdown":r["max_drawdown"],
                    "empirical_var95":r["var"],"empirical_es95":r["es"],"observations":len(rr),
                    "tail_count":r["tail_count"]}
    corr={}
    symbols=list(returns)
    for a in symbols:
        for b in symbols:
            try: value=statistics.correlation(returns[a],returns[b])
            except statistics.StatisticsError: value=None
            corr[f"{a}|{b}"]=value
    rows=next(iter(groups.values()))
    return {"data_kind":meta["data_kind"],"metadata":meta,"as_of":as_of,
            "start":rows[0][0].isoformat(),"end":rows[-1][0].isoformat(),
            "price_observations":len(rows),"excluded_future_rows":excluded,
            "metrics":results,"correlation":corr,
            "limitations":["Metadata and adjustment semantics are supplied by the data provider/user, not independently verified by this loader.",
                "Identical date coverage is enforced across tickers; full exchange-calendar completeness and corporate actions are not verified.",
                "Annualized volatility assumes daily observations and sqrt(252) scaling. Historical empirical tail loss is not a prediction.",
                "No FX conversion, live feed, transaction costs or real orders in the price metrics."]}


def evaluate_fixed_rule(groups,ticker,cost_bps=20):
    if ticker not in groups:
        raise ValueError("Requested ticker not found")
    prices=groups[ticker]
    rr=[b[1]/a[1]-1 for a,b in zip(prices,prices[1:])]
    if len(rr)<120:
        raise ValueError("Need at least 120 aligned returns for this preliminary chronological split")
    pos=signals(rr)
    split=int(len(rr)*.7)
    result={}
    for name,lo,hi in (("development",LOOKBACK+1,split),("later_test",split,len(rr))):
        a=run(rr[lo:hi],pos[lo:hi],cost_bps)
        b=run(rr[lo:hi],[1]*(hi-lo),cost_bps)
        result[name]={"start":prices[lo+1][0].isoformat(),"end":prices[hi][0].isoformat(),
                      "strategy":{k:v for k,v in a.items() if k!="path"},
                      "benchmark":{k:v for k,v in b.items() if k!="path"}}
    return {"rule":"20-observation trailing momentum, one interval lag, long/cash",
            "cost_bps":cost_bps,"split_index":split,"segments":result,
            "limits":"Reference-close execution approximation only; no actual exchange fill, spread model, FX or validated adjusted price timing. Data reviewed after evaluation is no longer untouched."}


def generate_demo():
    dates=[]; d=dt.date(2025,1,2)
    while len(dates)<141:
        if d.weekday()<5: dates.append(d)
        d+=dt.timedelta(days=1)
    rng=random.Random(415)
    a,b=100.0,100.0
    target=ROOT/"data/demo_adjusted_prices.csv"
    with target.open("w",encoding="utf-8",newline="") as f:
        writer=csv.writer(f);writer.writerow(FIELDS)
        for date in dates:
            market=rng.gauss(.00025,.012)
            a*=1+market+rng.gauss(0,.006)
            b*=1+.5*market+rng.gauss(.00005,.010)
            writer.writerow([date.isoformat(),"DEMO-A",f"{a:.8f}","USD"])
            writer.writerow([date.isoformat(),"DEMO-B",f"{b:.8f}","USD"])
    meta={"data_kind":"synthetic","source":"Lab fixed-seed fictional price series (seed 415)",
          "adjustment_method":"Fictional prices; no splits or distributions are simulated",
          "adjusted_for":"splits_and_distributions","retrieved_at":"2026-12-27T00:00:00Z"}
    (ROOT/"data/demo_price_metadata.json").write_text(json.dumps(meta,indent=2)+"\n",encoding="utf-8")
    with target.open(encoding="utf-8",newline="") as f:
        groups,units,excluded=load_prices(f,meta,"2025-12-31")
    result=analyze(groups,units,excluded,meta,"2025-12-31")
    result["fixed_rule_experiment"]=evaluate_fixed_rule(groups,"DEMO-A")
    (ROOT/"reports/Price-Import-Demo.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo",action="store_true")
    parser.add_argument("--input",type=Path)
    parser.add_argument("--metadata",type=Path)
    parser.add_argument("--as-of")
    parser.add_argument("--backtest-ticker")
    parser.add_argument("--cost-bps",type=float,default=20)
    parser.add_argument("--save",action="store_true",help="Save local JSON in ignored local_outputs folder")
    args=parser.parse_args()
    if args.demo:
        print(json.dumps(generate_demo(),indent=2,allow_nan=False))
        return
    if not (args.input and args.metadata and args.as_of):
        parser.error("Supply --input, --metadata and --as-of, or --demo")
    meta=json.loads(args.metadata.read_text(encoding="utf-8-sig"))
    with args.input.open(encoding="utf-8-sig",newline="") as f:
        groups,units,excluded=load_prices(f,meta,args.as_of)
    result=analyze(groups,units,excluded,meta,args.as_of)
    if args.backtest_ticker:
        result["fixed_rule_experiment"]=evaluate_fixed_rule(groups,args.backtest_ticker.upper(),args.cost_bps)
    text=json.dumps(result,indent=2,allow_nan=False)
    if args.save:
        out=ROOT/"local_outputs"
        out.mkdir(exist_ok=True)
        name=out/f"price-analysis-{dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')}.json"
        name.write_text(text+"\n",encoding="utf-8")
        print(f"Saved local-only analysis: {name}")
    else:
        print(text)


if __name__=="__main__":
    main()
