# Bitcoin Prediction Price Tomorrow

Entry for the [make.fun bounty: Bitcoin Prediction Price Tomorrow](https://make.fun/c/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe).

[![make.fun](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/c/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/Dimasapn-ai/bitcoin-prediction-tomorrow-20261205/rank.svg)](https://make.fun/c/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/Dimasapn-ai/bitcoin-prediction-tomorrow-20261205/reward.svg)](https://make.fun/c/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

## Entry

`main.py` (Python 3, stdlib only, deterministic, no network) writes one
short Bitcoin price forecast for the close of 2026-12-06 — the day after
entries close — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
and asserts the gate from `RULES.txt` (UTF-8 text, 1–280 characters, not
only whitespace), failing closed on any violation.

> Bitcoin closes Dec 6 at $50,800. A 19% weekly slide to $48,400 on $83B volume with Fear & Greed at 6 is a capitulation flush: sellers are exhausted at the $48k shelf and buyers reclaim round $50k. Wrong on a daily close under $48k — then $45k.

## How the call was grounded

Live market data checked during the build (2026-12-04 ~21:10 UTC):

- BTC ~$48,400 (CoinGecko), −7.0% in 24h, 24h volume ~$82.8B.
- 7-day range $59,963 → $48,474: a ~19% weekly slide.
- Fear & Greed Index 6 — Extreme Fear (alternative.me).

The call: after a capitulation-style flush on heavy volume, sellers are
exhausted at the $48k shelf and the bounce reclaims the round $50k level.
Invalidation is explicit: a daily close under $48k points to $45k instead.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
