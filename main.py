"""The Daily Solana Research Formula.

Writes one dense, original workflow formula (<=600 chars) to
/output/entry.txt. Deterministic, stdlib only, no network.
"""

import os
import sys

FORMULA = (
    "DAILY SOLANA RESEARCH \u2014 cron 06:55 UTC, Python, Telegram.\n"
    "1. PULL: CoinGecko SOL price/vol; Birdeye top-50 prices+liquidity; "
    "Helius whale txs; DexScreener new pairs+volume; Jupiter quotes. "
    "Cache 24h.\n"
    "2. TEST: price z-score vs 30d mean, flag |z|>2; volume >3x 30d "
    "median; new-pair liq >$100k/1h; whale inflow >$500k.\n"
    "3. DECIDE: Claude scores flags 0-10; >=7 Watch, else Log.\n"
    "4. ALERT: Telegram posts Watch; digest 07:30 UTC; dedup "
    "hash(token+signal), 6h cooldown, max 5/day.\n"
    "5. SURVIVE: retry 3x, 2s backoff; 2 fails = STALE, cache, flag in "
    "digest; cost cap $2/day; crash pages Telegram, exit 1."
)


def main() -> int:
    text = FORMULA
    # Self-check: gate is 1-600 chars of UTF-8, not only whitespace.
    if not (1 <= len(text) <= 600):
        print(f"self-check failed: length {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("self-check failed: blank text", file=sys.stderr)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"self-check failed: not UTF-8: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Round-trip check: what landed on disk must equal the formula exactly.
    with open(path, encoding="utf-8", newline="") as f:
        if f.read() != text:
            print("self-check failed: file differs from formula", file=sys.stderr)
            return 1
    print(f"wrote {path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
