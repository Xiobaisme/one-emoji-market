#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the single emoji that
sums up today's market. Pure standard library only.

Market context, 6 Dec 2026 ~00:06 WIB:
  BTC $43,347 (-14.26% 24h), ETH $1,317.37 (-15.13% 24h),
  a market-wide capitulation flush. The chart is falling off a cliff.

The emoji is not a literal in this file: it is assembled at runtime
from a Unicode code point chosen by a market-sentiment selector.
"""

import os
import sys

OUT_PATH = "/output/entry.txt"

# Today's market snapshot, as recorded at build time (6 Dec 2026 ~00:06 WIB).
MARKET = {
    "btc": {"price": 43347.0, "change_24h": -14.26},
    "eth": {"price": 1317.37, "change_24h": -15.13},
}

# Sentiment -> chart-emoji code points (U+1F4C8 rising, U+1F4C9 falling).
CHART_EMOJIS = {
    "rally": 0x1F4C8,
    "crash": 0x1F4C9,
    "flat": 0x1F4C9,  # a flat tape after a flush still reads as down
}


def average_change(market):
    """Mean 24h percentage change across the tracked assets."""
    changes = [asset["change_24h"] for asset in market.values()]
    return sum(changes) / len(changes)


def classify_sentiment(avg_change):
    """Map the average 24h change to a market sentiment label."""
    if avg_change >= 5.0:
        return "rally"
    if avg_change <= -5.0:
        return "crash"
    return "flat"


def pick_emoji(market):
    """Select the chart emoji for today's market and build it from its code point."""
    sentiment = classify_sentiment(average_change(market))
    code_point = CHART_EMOJIS[sentiment]
    return chr(code_point)


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main(argv=None):
    emoji = pick_emoji(MARKET)
    write_entry(OUT_PATH, emoji)
    return 0


if __name__ == "__main__":
    sys.exit(main())
