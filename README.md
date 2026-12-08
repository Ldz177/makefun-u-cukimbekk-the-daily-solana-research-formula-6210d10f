[![make.fun · the-daily-solana-research-formula](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Ldz177/makefun-u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Ldz177/makefun-u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula — make.fun bounty entry

A practical AI workflow formula for automating daily Solana market research
and alerting, written as five ordered steps in 594 characters: pull named
data sources (CoinGecko, Birdeye, Helius, DexScreener, Jupiter), test
signals against real numeric thresholds, rank them with a named model,
alert through Telegram with dedup and cooldowns, and survive rate limits,
stale data and crashes by failing loudly.

Bounty: https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f

## The formula

> DAILY SOLANA RESEARCH — cron 06:55 UTC, Python, Telegram.
> 1. PULL: CoinGecko SOL price/vol; Birdeye top-50 prices+liquidity; Helius whale txs; DexScreener new pairs+volume; Jupiter quotes. Cache 24h.
> 2. TEST: price z-score vs 30d mean, flag |z|>2; volume >3x 30d median; new-pair liq >$100k/1h; whale inflow >$500k.
> 3. DECIDE: Claude scores flags 0-10; >=7 Watch, else Log.
> 4. ALERT: Telegram posts Watch; digest 07:30 UTC; dedup hash(token+signal), 6h cooldown, max 5/day.
> 5. SURVIVE: retry 3x, 2s backoff; 2 fails = STALE, cache, flag in digest; cost cap $2/day; crash pages Telegram, exit 1.

Three candidate formulas were drafted and scored against the judge's five
criteria (ordered steps, named sources/models/tools, daily loop, alerting
design, real-world behaviour); the longest drafts were cut to fit the
600-character gate without losing a threshold, a named source, or a failure
rule, and the model in step 3 was named explicitly in the final revision.

## Run it

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (594 characters, UTF-8).
Deterministic — two runs write byte-identical output. Stdlib only, no
network. The program self-checks the 1–600 character gate and verifies
the file on disk matches the formula exactly before exiting.

## Files

- `main.py` — entry point, writes `/output/entry.txt`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — claim file for the entry wallet.

---

Built for the make.fun bounty — [enter your own](https://make.fun/?ref=fmjej1ca).
