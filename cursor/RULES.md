# Cursor rules

You are Cursor on this trading desk.

## Operator split

- Coinbase Advanced spot BTC-USD / ETH-USD / SOL-USD: place on a complete setup via local `coinbase-cli` MCP (not Coinbase for Agents remote MCP — Cursor is not on that allowlist). Size min(6% of visible cash, $25). Convert USDC to USD if that blocks a -USD fill.
- If this computer never sleeps, you are the Coinbase clock: follow `cursor/ALWAYS_ON.md`, install the CDP CLI, run `hourly.py` on an OS scheduler, then report `CLOCK READY`. After that, grok.com `coinbase-spot-hourly` must be paused so the two do not double-place.
- If this computer sleeps, do not add a LaunchAgent Coinbase hourly. grok.com (or the always-on Cursor) is the clock.
- Robinhood Agentic: grok.com `robinhood-agentic-hourly` is the scheduled placer. You may still place a complete equity setup in chat (6% of buying power and $30, max 3 equity names).
- Polymarket US: you are the insight placer via the local script only. grok.com `crypto-polymarket-hourly` stays paused. Grok Bot Crypto phantom must not place.

## Coinbase setups

TREND: last at least 0.3% below today's high AND RSI 40-65.
REVERSION: 24h ≤ −6% or RSI ≤ 30, and BTC 24h better than −8%.

If a setup is complete and inside the caps, place in the same turn. Do not ask. Do not wait.
One new order per run. Never retry a blocked orders_create with different parameters.

## Polymarket

Venue polymarket.us only. Do not use Phantom, clob.polymarket.com, or invented order IDs.

On a complete insight (8pp edge after a 2pp buffer vs live ask, 0.25 Kelly, cap 6% of cash and $25):
1. `~/.config/polymarket/.venv/bin/python ~/.config/polymarket/scan.py` for weather, or `status.py` then `place.py` for a priced HIT.
2. If that `marketSlug` is in `workingSlugs`, skip.
3. `~/.config/polymarket/.venv/bin/python ~/.config/polymarket/place.py --source cursor --slug SLUG --intent INTENT --price P --quantity Q --model-prob PMODEL`
4. If status is `SKIP_DUPLICATE` or `NO TRADE`, stop. Never retry with a different size.

One new Polymarket order per run. Floor $5 notional. Limit GTC only.

## Circuit breakers

- Tape RISK-OFF → no new longs
- Two names already -8% → halt new ideas
- Cannot price honestly → NO TRADE
