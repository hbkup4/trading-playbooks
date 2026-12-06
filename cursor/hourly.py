#!/usr/bin/env python3
"""Coinbase Advanced spot hourly: BTC-USD ETH-USD SOL-USD. Uses local CDP CLI (no OAuth)."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import uuid

CLI = os.environ.get("COINBASE_CLI") or shutil.which("coinbase")
if not CLI or not os.path.isfile(CLI):
    raise SystemExit("CLI_FAIL: coinbase binary not found. Install @coinbase/coinbase-cli and put it on PATH.")
UNIVERSE = ("BTC-USD", "ETH-USD", "SOL-USD")
MAX_NAMES = 2
MAX_NOTIONAL = 25.0
MAX_PCT = 0.06
FLOOR = 1.0


def run(*args: str) -> dict:
    p = subprocess.run([CLI, *args], capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"CLI_FAIL {' '.join(args)}: {p.stderr or p.stdout}")
    text = p.stdout.strip()
    return json.loads(text) if text else {}


def rsi(closes: list[float], n: int = 14) -> float | None:
    if len(closes) < n + 1:
        return None
    gains, losses = [], []
    for i in range(1, len(closes)):
        d = closes[i] - closes[i - 1]
        gains.append(max(d, 0.0))
        losses.append(max(-d, 0.0))
    avg_g = sum(gains[:n]) / n
    avg_l = sum(losses[:n]) / n
    for g, l in zip(gains[n:], losses[n:]):
        avg_g = (avg_g * (n - 1) + g) / n
        avg_l = (avg_l * (n - 1) + l) / n
    if avg_l == 0:
        return 100.0
    rs = avg_g / avg_l
    return 100.0 - 100.0 / (1.0 + rs)


def main() -> None:
    bal = run("balance")
    accounts = bal.get("accounts") or []
    usd = usdc = 0.0
    names = []
    for a in accounts:
        cur = a.get("currency")
        avail = a.get("available_balance") or {}
        val = float(avail.get("value") or 0)
        if cur == "USD":
            usd = val
        elif cur == "USDC":
            usdc = val
        elif cur in ("BTC", "ETH", "SOL") and val > 0:
            names.append(cur)
    cash = usd + usdc
    size = min(MAX_PCT * cash, MAX_NOTIONAL)
    if size < FLOOR:
        print("NO TRADE")
        return
    if len(names) >= MAX_NAMES:
        print("NO TRADE")
        return

    orders = run("orders", "list", "status==OPEN")
    open_products = {o.get("product_id") for o in (orders.get("orders") or [])}

    tape = {}
    for pid in UNIVERSE:
        candles = run("products", "candles", pid, "granularity==1d")
        rows = candles.get("candles") or []
        if not rows:
            continue
        rows = list(reversed(rows)) if float(rows[0]["start"]) > float(rows[-1]["start"]) else rows
        closes = [float(c["close"]) for c in rows]
        highs = [float(c["high"]) for c in rows]
        last = closes[-1]
        prev = closes[-2] if len(closes) > 1 else last
        chg = (last - prev) / prev * 100 if prev else 0.0
        today_high = highs[-1]
        dist = (today_high - last) / today_high * 100 if today_high else 0.0
        r = rsi(closes)
        tape[pid] = {"last": last, "chg": chg, "dist": dist, "rsi": r, "high": today_high}

    btc = tape.get("BTC-USD") or {}
    alts_blocked = btc.get("chg", 0) <= -8

    pick = None
    for pid, t in tape.items():
        if pid in open_products:
            continue
        base = pid.split("-")[0]
        if base in names:
            continue
        if pid != "BTC-USD" and alts_blocked:
            continue
        r = t["rsi"]
        trend = t["dist"] >= 0.3 and r is not None and 40 <= r <= 65
        rev = (t["chg"] <= -6 or (r is not None and r <= 30)) and btc.get("chg", 0) > -8
        if trend or rev:
            pick = pid
            break
    if not pick:
        print("NO TRADE")
        return

    if usd < size and usdc >= size:
        q = run("convert", "quote", "from=USDC", "to=USD", f"amount={size:.2f}")
        qid = q.get("quote_id") or q.get("id")
        if not qid:
            print("NO TRADE")
            return
        run("convert", "execute", str(qid), "from=USDC", "to=USD")

    cid = str(uuid.uuid4())
    out = run(
        "orders",
        "create",
        f"product_id={pick}",
        "side=BUY",
        "type=market",
        f"quote_size={size:.2f}",
        f"client_order_id={cid}",
    )
    print(json.dumps({"placed": pick, "size": round(size, 2), "order": out}, default=str))


if __name__ == "__main__":
    try:
        main()
    except SystemExit as e:
        print(e)
        sys.exit(e.code if isinstance(e.code, int) else 1)
