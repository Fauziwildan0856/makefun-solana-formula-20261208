import os

ENTRY = (
    "1) 06:00 UTC cron drains Helius webhook queue; "
    "2) 06:05 Birdeye pulls SOL/top-20 prices, Jupiter quotes spreads, "
    "DexScreener flags pairs, Dune replays flow. "
    "3) 06:15 score: volume >3x 7-day median, whale >$250k or new-pair "
    "liquidity >$100k triggers review; else digest. "
    "4) Critical to Telegram + PagerDuty, watchlist to 09:00 UTC digest; "
    "same signal re-alerts after 6h, max 3/day/token. "
    "5) Helius 10 req/s, backoff 2s x3; stale feed >15 min marked missing, "
    "retried once, then Telegram 'PIPELINE DOWN'; dead-man switch pages "
    "if no 06:30 log; spend capped $4/day, over cap pauses non-critical pulls."
)

# The bounty caps entries at 600 characters; the guard below rejects
# anything outside 1..600 so a bad entry never reaches the output file.
if not 1 <= len(ENTRY) <= 600:
    raise SystemExit(
        "entry length %d outside the 1..600 character limit" % len(ENTRY)
    )

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
