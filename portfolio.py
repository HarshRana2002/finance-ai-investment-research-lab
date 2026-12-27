"""Hypothetical long-only two-asset risk and stress scenarios; no price feed."""
import math
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
START=100000
VOL_A=.25
VOL_B=.30
CORRELATIONS=(-1,-.5,0,.5,1)
SHOCKS={"asset_a":[-.25,0],"asset_b":[0,-.30],"broad":[-.20,-.25],"divergent":[.10,-.20]}


def risk(weight, correlation, vol_a=VOL_A, vol_b=VOL_B):
    if not all(math.isfinite(x) for x in (weight, correlation, vol_a, vol_b)):
        raise ValueError("Finite assumptions required")
    if not 0<=weight<=1 or not -1<=correlation<=1 or min(vol_a,vol_b)<0:
        raise ValueError("Invalid long-only weight, correlation or volatility")
    b=1-weight
    covariance=correlation*vol_a*vol_b
    variance=weight**2*vol_a**2+b**2*vol_b**2+2*weight*b*covariance
    return {"variance":max(0,variance),"volatility":math.sqrt(max(0,variance)),
            "covariance":covariance}


def stress(weight, shock_a, shock_b, start=START):
    if not all(math.isfinite(x) for x in (weight,shock_a,shock_b,start)) or not 0<=weight<=1 or min(shock_a,shock_b)<-1 or start<=0:
        raise ValueError("Invalid hypothetical stress assumptions")
    a_value=start*weight*(1+shock_a)
    b_value=start*(1-weight)*(1+shock_b)
    end=a_value+b_value
    return {"end":end,"pnl":end-start,"return":end/start-1,
            "end_weight_a":a_value/end if end>0 else None}


def report():
    scenarios={str(w):{"risk":{str(c):risk(w/100,c) for c in CORRELATIONS},
                      "stress":{k:stress(w/100,*v) for k,v in SHOCKS.items()}}
               for w in range(0,101,5)}
    return (ROOT/"docs/portfolio.template").read_text(encoding="utf-8").replace("__DATA__",json.dumps(scenarios))


if __name__=="__main__":
    (ROOT/"reports/Portfolio-Risk-Simulator.html").write_text(report(),encoding="utf-8")
    print(risk(.5,.5),stress(.5,-.2,-.25))

