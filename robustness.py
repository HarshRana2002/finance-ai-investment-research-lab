"""Repeated synthetic experiments with an unchanged momentum rule."""
import json
import random
import statistics
from pathlib import Path
from backtest import signals,run
ROOT=Path(__file__).resolve().parent
N=100
COSTS=(0,20,50)
REGIMES={"iid_flat":(0,.015),"iid_up":(.0004,.015),"iid_down":(-.0004,.022)}


def experiment(regime,cost_bps,n=N):
    drift,vol=REGIMES[regime]
    if type(n) is not int or n<1:
        raise ValueError("Require positive integer path count")
    results=[]
    for seed in range(7300,7300+n):
        rng=random.Random(seed)
        returns=[rng.gauss(drift,vol) for _ in range(273)]
        positions=signals(returns)
        window=returns[21:]
        a=run(window,positions[21:],cost_bps)
        b=run(window,[1]*len(window),cost_bps)
        results.append({"strategy":a["return"],"benchmark":b["return"],
                        "difference":a["return"]-b["return"],
                        "strategy_dd":a["max_drawdown"],"benchmark_dd":b["max_drawdown"]})
    diffs=sorted(r["difference"] for r in results)
    # Explicit nearest-order statistic based on index floor(p*(n-1)).
    return {"n":n,"median_difference":statistics.median(diffs),
            "p10_difference":diffs[int(.10*(n-1))],"p90_difference":diffs[int(.90*(n-1))],
            "beat_fraction":sum(d>0 for d in diffs)/n,
            "median_strategy_dd":statistics.median(r["strategy_dd"] for r in results),
            "median_benchmark_dd":statistics.median(r["benchmark_dd"] for r in results),
            "results":results}


def report():
    data={regime:{str(c):experiment(regime,c) for c in COSTS} for regime in REGIMES}
    return (ROOT/"docs/robustness.template").read_text(encoding="utf-8").replace("__DATA__",json.dumps(data))


if __name__=="__main__":
    (ROOT/"reports/Strategy-Robustness-Lab.html").write_text(report(),encoding="utf-8")
    for name in REGIMES:
        x=experiment(name,20)
        print(name,{k:v for k,v in x.items() if k!="results"})

