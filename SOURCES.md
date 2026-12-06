# Public bots reviewed (2026-09-01)

Not financial advice. Stars and claimed PnL are popularity, not a promise.

## Crypto

- Freqtrade (freqtrade/freqtrade) — most-starred crypto bot. Copied: complete setups not single indicators, ROI table analog (+4% / +8%), hard -8% stop, cooldown, drawdown halt.
- Hummingbot — $34B+ reported volume, market-making / HFT. Rejected for this desk: needs exchange latency and inventory you do not have.
- OctoBot, Jesse — solid frameworks. Not wired in; Freqtrade patterns already cover what an LLM scanner can enforce.

## Stocks

- QuantConnect Lean — 375k live algos, multi-asset. Copied: regime filter first, TREND vs REVERSION as two separate complete setups, earnings blackout, ATR invalidation, max positions.
- KlawTrade writeups — copied the idea of a non-bypassable circuit-breaker list (consecutive losers, daily loss, tape shock).
- Leaderboard styles (value-quality + trend, low-vol, cross-sectional momentum) need a bigger book and shorting. Not used on a small long-only account.

## Prediction markets

- suislanchez/polymarket-kalshi-weather-bot — GFS 31-member, edge > 8% weather / 2% BTC, 0.15 Kelly, station-mapped cities.
- PolyWeather / yannbellec ECMWF bots — same core: ensemble CDF vs live ask, 8pp minimum, fractional Kelly, 12h–48h horizon.
- Polymarket/agents (3.4k stars) — official skeleton, not a profitable strategy.
- BTC 5-minute taker-arb wallets on X — real at high rebate tiers; taker fees make it negative for a new small account. Rejected.

## X / Twitter

Plenty of +60% month screenshots. Treat as marketing unless the repo shows fills, fees, and a kill switch. None of those posts changed the rules above.
