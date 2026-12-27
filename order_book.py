"""Synthetic, static limit-order book; simulated marketable fills only."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# Prices in integer cents; sizes in shares. These are hypothetical, not MSFT quotes.
BOOKS = {
    "deep": {"bids": [(9999, 100), (9998, 150), (9997, 200)],
             "asks": [(10001, 100), (10002, 150), (10003, 200)]},
    "thin": {"bids": [(9997, 25), (9994, 50), (9985, 75)],
             "asks": [(10003, 25), (10006, 50), (10015, 75)]},
}


def fill(book, side, quantity, fee_per_share=1):
    if side not in ("buy", "sell") or type(quantity) is not int or quantity <= 0:
        raise ValueError("Choose buy or sell and a positive whole-share quantity")
    if type(fee_per_share) is not int or fee_per_share < 0:
        raise ValueError("Fee must be nonnegative integer cents")
    bids, asks = book["bids"], book["asks"]
    for levels, descending in ((bids, True), (asks, False)):
        if not levels or any(type(p) is not int or type(q) is not int or p <= 0 or q <= 0 for p, q in levels):
            raise ValueError("Book levels must have positive integer prices and sizes")
        prices=[p for p,q in levels]
        if prices != sorted(set(prices), reverse=descending):
            raise ValueError("Book levels must be distinct and ordered best first")
    if bids[0][0] >= asks[0][0]:
        raise ValueError("Expected an uncrossed book")
    mid=(bids[0][0]+asks[0][0])/2
    levels=asks if side=="buy" else bids
    touch=levels[0][0]
    remaining, notional = quantity, 0
    fills=[]
    for price,size in levels:
        take=min(size,remaining)
        if not take:
            break
        fills.append({"price":price,"quantity":take})
        remaining-=take
        notional+=price*take
    executed=quantity-remaining
    direction=1 if side=="buy" else -1
    avg=notional/executed
    spread_cost=direction*(touch-mid)*executed
    depth_cost=direction*(notional-touch*executed)
    fees=fee_per_share*executed
    return {"requested":quantity,"executed":executed,"unfilled":remaining,"fills":fills,
            "mid":mid,"touch":touch,"spread":asks[0][0]-bids[0][0],
            "vwap":avg,"notional":notional,"spread_cost":spread_cost,
            "depth_cost":depth_cost,"fees":fees,
            "total_cost":spread_cost+depth_cost+fees}


def report():
    scenarios={name:{side:[fill(book,side,q) for q in range(1,301)]
               for side in ("buy","sell")} for name,book in BOOKS.items()}
    payload={"books":BOOKS,"scenarios":scenarios}
    return (ROOT/"docs/order_book.template").read_text(encoding="utf-8").replace("__DATA__",json.dumps(payload,separators=(",",":")))


if __name__=="__main__":
    (ROOT/"reports/Order-Book-Simulator.html").write_text(report(),encoding="utf-8")
    print(fill(BOOKS["thin"],"buy",100))

