#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow - make.fun entry generator.

Writes one short Bitcoin price forecast for the close of 2026-12-06
(the day after entries close) to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, stdlib only, no network. The entry text is fixed in this
file; it was drafted from live market data checked during the build:

  - BTC ~$48,400 (CoinGecko, 2026-12-04 ~21:10 UTC), -7.0% in 24h,
    24h volume ~$82.8B.
  - 7-day range $59,963 -> $48,474: a ~19% weekly slide.
  - Fear & Greed Index 6 (Extreme Fear, alternative.me).

The gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 280
characters, not only white space. This program asserts that and fails
closed if it is violated.
"""

import os
import re
import sys

ENTRY = (
    "Bitcoin closes Dec 6 at $50,800. A 19% weekly slide to $48,400 on "
    "$83B volume with Fear & Greed at 6 is a capitulation flush: sellers "
    "are exhausted at the $48k shelf and buyers reclaim round $50k. "
    "Wrong on a daily close under $48k \u2014 then $45k."
)

# A definite price call is the core of the brief: the entry must name a
# specific USD price for the stated close.
_PRICE_RE = re.compile(r"\$\d{1,3}(?:,\d{3})+")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate check: 1-280 chars, not only whitespace, valid UTF-8.
    if not ENTRY.strip():
        print("gate failed: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 280:
        print(f"gate failed: entry is {len(ENTRY)} chars, must be 1-280",
              file=sys.stderr)
        return 1
    if not _PRICE_RE.search(ENTRY):
        print("gate failed: entry names no definite USD price",
              file=sys.stderr)
        return 1
    ENTRY.encode("utf-8")  # raises on invalid UTF-8; text is ASCII-safe.

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    # Fail closed: re-read what was written and verify it byte-for-byte.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != ENTRY.encode("utf-8"):
        print("gate failed: written file does not match entry text",
              file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
