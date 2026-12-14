#!/usr/bin/env python3
"""0050 (or any TWSE stock) moving averages / drawdown from official TWSE closes.

Usage:
  uv run scripts/ma_levels.py            # 0050, last 14 months
  uv run scripts/ma_levels.py 2330 --months 14
  uv run scripts/ma_levels.py 0050 --add 2026-12-14=87.05   # patch today's close

Pulls TWSE STOCK_DAY month by month (official closes). Months that fail are
patched from Yahoo Finance daily closes. Standard library only.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import time
import urllib.request

UA = {"User-Agent": "Mozilla/5.0"}


def get(url: str, timeout: float = 20):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def twse_month(stock: str, y: int, m: int) -> dict[str, float]:
    url = f"https://www.twse.com.tw/rwd/zh/afterTrading/STOCK_DAY?date={y}{m:02d}01&stockNo={stock}&response=json"
    d = get(url)
    out = {}
    if d.get("stat") != "OK":
        return out
    for row in d["data"]:
        roc = row[0].split("/")
        day = dt.date(int(roc[0]) + 1911, int(roc[1]), int(roc[2]))
        try:
            out[day.isoformat()] = float(row[6].replace(",", ""))
        except ValueError:
            pass
    return out


def yahoo(stock: str) -> dict[str, float]:
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{stock}.TW?range=2y&interval=1d"
    d = get(url)["chart"]["result"][0]
    out = {}
    for ts, c in zip(d["timestamp"], d["indicators"]["quote"][0]["close"]):
        if c is not None:
            day = dt.datetime.fromtimestamp(ts, dt.timezone(dt.timedelta(hours=8))).date()
            out[day.isoformat()] = round(c, 2)
    return out


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("stock", nargs="?", default="0050")
    p.add_argument("--months", type=int, default=14)
    p.add_argument("--add", action="append", default=[], metavar="YYYY-MM-DD=PRICE",
                   help="patch a missing day (e.g. today's TWSE MIS 13:30 close before STOCK_DAY publishes)")
    a = p.parse_args()
    today = dt.date.today()
    closes: dict[str, float] = {}
    failed = []
    y, m = today.year, today.month
    for _ in range(a.months):
        try:
            got = twse_month(a.stock, y, m)
        except Exception:
            got = {}
        if not got:
            failed.append(f"{y}-{m:02d}")
        closes.update(got)
        m -= 1
        if m == 0:
            y, m = y - 1, 12
        time.sleep(0.4)
    patched = 0
    if failed:
        try:
            yh = yahoo(a.stock)
            for k, v in yh.items():
                if k[:7] in failed and k not in closes:
                    closes[k] = v
                    patched += 1
        except Exception as e:
            print("yahoo patch failed:", e)
    manual = 0
    for item in a.add:
        k, v = item.split("=")
        if k not in closes:
            closes[k] = float(v)
            manual += 1
    days = sorted(closes)
    px = [closes[d] for d in days]
    last = px[-1]
    print(f"{a.stock} official closes: {len(days)} days ({days[0]}..{days[-1]}); patched from Yahoo: {patched} (months {failed}); manual --add: {manual}")
    print(f"last close {days[-1]}: {last}")
    for n in (5, 20, 60, 120, 240):
        if len(px) >= n:
            ma = sum(px[-n:]) / n
            print(f"MA{n}: {ma:.2f}  (close vs MA {100*(last/ma-1):+.2f}%)")
    for lbl, n in (("20d", 20), ("60d", 60), ("240d", 240)):
        window = list(zip(days, px))[-n:]
        hd, hv = max(window, key=lambda t: t[1])
        ld, lv = min(window, key=lambda t: t[1])
        print(f"{lbl} high {hv} on {hd} (drawdown {100*(last/hv-1):+.2f}%), low {lv} on {ld}")
    print("last 12:", ", ".join(f"{d[5:]}:{c}" for d, c in zip(days[-12:], px[-12:])))


if __name__ == "__main__":
    main()
