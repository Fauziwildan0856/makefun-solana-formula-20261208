[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Fauziwildan0856/makefun-solana-formula-20261208/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Fauziwildan0856/makefun-solana-formula-20261208/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

A daily, time-boxed research routine that turns raw Solana on-chain data into a short, acted-on signal list — every morning, same clock, same thresholds, no discretionary drift.

## The formula

1. **06:00 UTC — drain.** A cron drains the Helius webhook queue, so the day starts from every event that arrived overnight, not a fresh poll.
2. **06:05 UTC — pull.** Birdeye pulls SOL and top-20 prices, Jupiter quotes spreads, DexScreener flags pairs, and Dune replays flow — four sources, one snapshot.
3. **06:15 UTC — score.** Volume above 3x the 7-day median, a whale move above $250k, or a new-pair liquidity above $100k triggers a review; anything else goes to the digest.
4. **Alerting — tiered.** Critical signals go to Telegram + PagerDuty; the watchlist goes to the 09:00 UTC digest. The same signal re-alerts after 6 hours, at most 3 times per day per token.
5. **Reliability — guarded.** Helius is capped at 10 req/s with a 2s backoff x3; a feed stale over 15 minutes is marked missing, retried once, then Telegram gets `PIPELINE DOWN`; a dead-man switch pages if there is no 06:30 log; spend is capped at $4/day, and over the cap non-critical pulls pause.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This writes `entry.txt` (597 characters, stdlib only) to the output directory.
