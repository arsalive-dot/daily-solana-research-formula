# Daily Solana Research Formula

[![Daily Solana Research Formula](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/arsalive-dot/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/arsalive-dot/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)

A practical AI workflow formula that automates daily Solana market research
and alerting. It names the data it reads (price feeds, on-chain activity,
sentiment, model outputs), sets the order its daily checks run in, says which
signals separate noise from something worth acting on, and shows how alerts
are raised, routed and kept from repeating themselves.

## Entry

`main.py` (Python standard library only) writes the formula to
`/output/entry.txt` — 598 characters, inside the 1–600 character gate — via a
temp file, an atomic `os.replace`, and `chmod 644`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## The formula

A 06:00 UTC Prefect flow: pull SOL price and volume (Binance, CoinGecko),
on-chain activity (Helius, Dune), TVL and flows (DefiLlama), funding and open
interest (Coinglass), sentiment (Santiment, LunarCrush); drop feeds stale over
5 minutes with two retries; alert on a 24h move over 7% with volume over 1.6x
the 30-day median, funding over 0.06%, or a whale transfer over $2M; log
single-source moves under 4% instead of alerting; route alerts to Telegram
and a 07:00 Notion digest, deduped 12 hours per signal with a third repeat
paging PagerDuty; capped at $3/day, Sundays included.

## License

MIT — see [LICENSE](LICENSE).
