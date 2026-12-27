"""Deterministic educational long/cash momentum experiment on synthetic returns."""
import json
import math
import random
import statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parent
LOOKBACK=20
START=100000
COSTS=(0,5,20,50,100)


def series():
    rng=random.Random(2210)
    # Fixed synthetic regimes, selected before running the rule.
    return [rng.gauss(.00045,.012) for _ in range(252)]+[rng.gauss(-.00010,.022) for _ in range(252)]


def signals(returns,lookback=LOOKBACK):
    if type(lookback) is not int or lookback<1 or any(not math.isfinite(x) or x<=-1 for x in returns):
        raise ValueError("Invalid return series or lookback")
    # Holding return t uses only returns through t-2; one full return interval of lag.
    return [int(t>=lookback+1 and math.prod(1+r for r in returns[t-lookback-1:t-1])>1)
            for t in range(len(returns))]


def run(returns, positions, cost_bps, start=START):
    if (len(returns)!=len(positions) or not returns or start<=0 or not math.isfinite(start)
        or not 0<=cost_bps<10000 or any(p not in (0,1) for p in positions)
        or any(not math.isfinite(r) or r<=-1 for r in returns)):
        raise ValueError("Invalid simulation inputs")
    wealth=start
    path=[wealth]
    changes=0
    fees=0
    previous=0
    net=[]
    peak=start
    max_dd=0
    for observed,desired in zip(returns,positions):
        before=wealth
        turnover=abs(desired-previous)
        charge=wealth*turnover*cost_bps/10000
        fees+=charge
        changes+=turnover
        wealth=(wealth-charge)*(1+desired*observed)
        net.append(wealth/before-1)
        path.append(wealth)
        peak=max(peak,wealth)
        max_dd=max(max_dd,1-wealth/peak)
        previous=desired
    vol=statistics.stdev(net) if len(net)>1 else 0
    return {"path":path,"end":wealth,"return":wealth/start-1,"max_drawdown":max_dd,
            "changes":changes,"cost_dollars":fees,"invested_fraction":sum(positions)/len(positions),
            "sharpe_zero_cash":statistics.mean(net)/vol*math.sqrt(252) if vol>0 else None}


def experiment():
    returns=series()
    position=signals(returns)
    cases={}
    for name,lo,hi in (("development",21,252),("test",252,504)):
        rr=returns[lo:hi]
        cases[name]={str(bps):{"strategy":run(rr,position[lo:hi],bps),
                              "benchmark":run(rr,[1]*len(rr),bps)} for bps in COSTS}
    return cases


def report():
    return (ROOT/"docs/backtest.template").read_text(encoding="utf-8").replace("__DATA__",json.dumps(experiment()))


if __name__=="__main__":
    (ROOT/"reports/Strategy-Backtest-Lab.html").write_text(report(),encoding="utf-8")
    for name,case in experiment().items():
        print(name, {k:{q:v for q,v in val.items() if q!="path"} for k,val in case["20"].items()})

