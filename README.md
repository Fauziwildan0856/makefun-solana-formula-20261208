![Bounty](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)
![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Fauziwildan0856/makefun-solana-formula-20261208/rank.svg)
![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Fauziwildan0856/makefun-solana-formula-20261208/reward.svg)

# The Daily Solana Research Formula

A practical AI workflow formula for automating daily Solana market research and alerting: five numbered steps from the 06:00 UTC Helius webhook drain, through Birdeye/Jupiter/DexScreener/Dune checks with real numeric thresholds, to tiered Telegram + PagerDuty alerting with cooldowns and a dead-man switch that pages when the pipeline goes quiet.

Run: `MAKEFUN_OUTPUT_DIR=/output python3 main.py` — writes `entry.txt` (597 characters, stdlib only).
