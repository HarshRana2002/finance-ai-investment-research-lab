"""Empirical one-day risk on fictional, deterministic daily return paths."""
import json
import math
import random
import statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parent


def simulated_returns(regime, n=252):
    if regime not in ("calm","turbulent") or type(n) is not int or n<2:
        raise ValueError("Choose a valid simulation regime and number of days")
    rng=random.Random(1701)
    scale=.009 if regime=="calm" else .022
    values=[rng.gauss(.00025,scale) for _ in range(n)]
    if regime=="turbulent" and n>=140:
        values[120]=-.08
        values[121]=-.045
        values[139]=.06
    return values


def risk_metrics(returns, confidence=95, start=100000):
    if confidence not in (95,99) or len(returns)<2 or start<=0 or not math.isfinite(start):
        raise ValueError("Invalid risk assumptions")
    if any(not math.isfinite(r) or r<=-1 for r in returns):
        raise ValueError("Require valid simple daily returns above -100%")
    path=[start]
    peak=start
    drawdowns=[0]
    for value in returns:
        path.append(path[-1]*(1+value))
        peak=max(peak,path[-1])
        drawdowns.append(1-path[-1]/peak)
    # Worst k daily losses; exact integer ceiling avoids floating point rank errors.
    k=(len(returns)*(100-confidence)+99)//100
    worst=sorted((-r for r in returns),reverse=True)[:k]
    return {"count":len(returns),"tail_count":k,
            "var":worst[-1],"es":sum(worst)/k,
            "max_drawdown":max(drawdowns),"daily_volatility":statistics.stdev(returns),
            "annualized_volatility":statistics.stdev(returns)*math.sqrt(252),
            "end_value":path[-1],"path":path,"drawdowns":drawdowns}


def report():
    cases={name:{str(c):risk_metrics(simulated_returns(name),c) for c in (95,99)} for name in ("calm","turbulent")}
    return (ROOT/"docs/tail_risk.template").read_text(encoding="utf-8").replace("__DATA__",json.dumps(cases))


if __name__=="__main__":
    (ROOT/"reports/Tail-Risk-Lab.html").write_text(report(),encoding="utf-8")
    for regime in ("calm","turbulent"):
        m=risk_metrics(simulated_returns(regime))
        print(regime,{k:m[k] for k in ("var","es","max_drawdown")})

