"""Illustrative unlevered DCF; no issuer forecast, price target or market feed."""
import json
import math
from pathlib import Path

ROOT=Path(__file__).resolve().parent
BASE=1000  # Hypothetical normalized year-0 FCFF, USD millions.
GROWTH=(0,5,10,15,20)
DISCOUNT=(6,8,10,12,14)
TERMINAL=(0,2,4)


def dcf(base, growth, discount, terminal, years=5):
    if not all(math.isfinite(x) for x in (base,growth,discount,terminal)):
        raise ValueError("Finite numeric inputs required")
    if base<=0 or growth<=-1 or terminal<=-1 or discount<=0 or discount<=terminal:
        raise ValueError("Require positive base and discount rate above terminal growth")
    if type(years) is not int or years<1:
        raise ValueError("Positive integer forecast horizon required")
    flows=[base*(1+growth)**t for t in range(1,years+1)]
    pv=[flow/(1+discount)**t for t,flow in enumerate(flows,1)]
    tv=flows[-1]*(1+terminal)/(discount-terminal)
    pv_tv=tv/(1+discount)**years
    ev=sum(pv)+pv_tv
    return {"flows":flows,"present_values":pv,"terminal_value":tv,
            "pv_terminal":pv_tv,"pv_explicit":sum(pv),"enterprise_value":ev,
            "terminal_share":pv_tv/ev}


def report():
    cases={f"{g}-{w}-{t}":dcf(BASE,g/100,w/100,t/100)
           for g in GROWTH for w in DISCOUNT for t in TERMINAL}
    return (ROOT/"docs/valuation.template").read_text(encoding="utf-8").replace("__DATA__",json.dumps(cases))


if __name__=="__main__":
    (ROOT/"reports/DCF-Valuation-Sandbox.html").write_text(report(),encoding="utf-8")
    print(dcf(BASE,.10,.10,.02))

