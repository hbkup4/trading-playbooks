# Always-on Cursor = Coinbase clock

A laptop that sleeps is not the clock.

grok.com `coinbase-spot-hourly` is the cloud OAuth clock until this machine is wired. After this machine reports `CLOCK READY`, pause grok.com `coinbase-spot-hourly` so the two do not double-place.

Cursor chat being open is not an hourly trigger. The OS scheduler runs `hourly.py`. Cursor MCP is for live chat places on a complete setup.

Coinbase for Agents remote MCP (`https://agents.coinbase.com/mcp`) is not allowed for Cursor. Use local `@coinbase/coinbase-cli` only.

## Paste this into the always-on Cursor

```
You are on the ALWAYS-ON trading computer (not a laptop that sleeps).

Goal: this machine is the Coinbase Advanced spot clock. Do not wait for the laptop.

1. Confirm OS (darwin/linux/windows), hostname, that Cursor stays running, and whether sleep/hibernate is disabled.
2. Do NOT use Coinbase for Agents remote MCP (https://agents.coinbase.com/mcp) — Cursor is not on the allowlist. Use local @coinbase/coinbase-cli MCP only.
3. Install Node if missing, then: npm i -g @coinbase/coinbase-cli
4. Copy ~/.config/coinbase/cdp-api-key.json from the other computer. Never paste the private key in chat. chmod 600. Then: coinbase env live --key-file ~/.config/coinbase/cdp-api-key.json
5. Copy hourly.py from this repo (cursor/hourly.py) to ~/.config/coinbase/hourly.py (Windows: %USERPROFILE%\.config\coinbase\hourly.py).
6. Wire ~/.cursor/mcp.json:
   { "mcpServers": { "coinbase-cli": { "command": "<absolute-path-to-coinbase>", "args": ["mcp"] } } }
7. Add an OS scheduler that fires hourly.py every hour even if Cursor chat is idle:
   - macOS: LaunchAgent StartCalendarInterval hourly + RunAtLoad
   - Linux: systemd timer or cron
   - Windows: Task Scheduler
8. Run hourly.py once. Report NO TRADE or the real order id. Then say CLOCK READY with hostname.
9. One Coinbase clock only. grok.com coinbase-spot-hourly is already live. After CLOCK READY, pause grok.com coinbase-spot-hourly so they do not double-place.

Caps: BTC-USD ETH-USD SOL-USD only. Size min(6% of visible cash, $25). Floor $1. At most 2 crypto names. One new order per run. Convert USDC→USD if that blocks a -USD fill. TREND: last at least 0.3% below today's high AND RSI(14) 40-65. REVERSION: 24h ≤ −6% OR RSI ≤ 30, and BTC 24h better than −8%. Alts blocked if BTC 24h ≤ −8%. Never transfer or withdraw. Never retry a blocked orders_create.
```

## Key copy (do this on the other computer, not in chat)

The live CDP key lives only at `~/.config/coinbase/cdp-api-key.json` (chmod 600). Copy the file without pasting it into a chat. Do not paste `privateKey` into Cursor, Slack, or GitHub.

## Verify

```
coinbase env live --key-file ~/.config/coinbase/cdp-api-key.json
coinbase balance
python3 ~/.config/coinbase/hourly.py
```
