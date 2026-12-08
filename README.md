[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Fauziwildan0856/makefun-solana-formula-20261208/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Fauziwildan0856/makefun-solana-formula-20261208/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

A practical AI workflow formula for automating daily Solana market research and alerting. Five numbered steps, every one with a concrete time, tool, or numeric threshold — no vague advice:

1. **06:00 UTC — drain.** A cron job drains the Helius webhook queue, so the day starts from every on-chain event that arrived overnight, not from a manual check.
2. **06:05 UTC — pull.** Birdeye pulls SOL and top-20 prices, Jupiter quotes spreads, DexScreener flags new pairs, and Dune replays flow — four independent sources in one pass.
3. **06:15 UTC — score.** Volume above 3x the 7-day median, a whale move above $250k, or new-pair liquidity above $100k triggers a human review; anything below that goes to the digest.
4. **Alerting — tiered.** Critical signals go to Telegram + PagerDuty; the watchlist waits for the 09:00 UTC digest. The same signal re-alerts only after 6 hours, at most 3 times per day per token.
5. **Reliability — guarded.** Helius is capped at 10 req/s with a 2s backoff x3; a feed stale over 15 minutes is marked missing, retried once, then Telegram gets a `PIPELINE DOWN` alert; a dead-man switch pages if there is no 06:30 log; spend is capped at $4/day and anything over the cap pauses non-critical pulls.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `entry.txt` (597 characters, stdlib only).
