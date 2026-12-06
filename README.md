# Trading desk

Live auto-place for Robinhood equities and Coinbase US stocks. Never Coinbase crypto. Polymarket stays Cursor-only via the local script.

## Operator split (current)

| Venue | Who places | Schedule |
|---|---|---|
| Robinhood Agentic | grok.com `robinhood-agentic-hourly` | Hourly, NY cash session |
| Coinbase US stocks (SPY QQQ IWM VTI AAPL MSFT NVDA AMZN META GOOGL) | grok.com `coinbase-equity-hourly` | Hourly, NY cash 09:30–16:00 ET weekdays. Never BTC/ETH/SOL. |
| Polymarket US | Cursor via `~/.config/polymarket/place.py` only | grok.com `crypto-polymarket-hourly` stays paused / scan-only. Grok Bot Crypto phantom must not place |

Coinbase cash should sit in a stock (prefer SPY), not USDC. Stocks require a Coinbase Capital Markets brokerage account (app Home → Stocks → Buy to onboard). Until that account exists, Coinbase stock orders return EQUITIES virtual-account NotFound.

This repo is the playbook. Never commit `cdp-api-key.json`.

## Layout

- `cursor/RULES.md` — Cursor trading rules
- `cursor/ALWAYS_ON.md` — always-on setup
- `cursor/hourly.py` — CDP CLI placer
- `grok-bot/` — paste into Grok Bot / grok.com desk projects
- `automations/` — grok.com hourly prompts
- `SOURCES.md` — public bots reviewed and what was copied vs rejected

## Hard risk rules

- Size: remaining idle Coinbase cash on a deploy-cash run; otherwise min(6% of cash / buying power, $25 Coinbase / $30 Robinhood). Floor $1 Coinbase, $5 Robinhood.
- Max 3 equity names, no new Coinbase crypto, 4 Polymarket names.
- One new order per run. Never retry a blocked place with different parameters.
- -8% stop from entry (or 1.5x ATR if known). First target +4%. No pyramid.
- RISK-OFF tape → no new longs (SPY < 50-day or session −1.5%).
- NO TRADE is a successful run.
