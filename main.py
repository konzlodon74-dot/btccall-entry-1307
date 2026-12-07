#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: writes a tight BTC outlook to /output/entry.txt.

Stdlib only. No network access: the outlook text is authored in this file.
"""

import os

ENTRY = (
    "Bitcoin trades near $45,000 in early December, 64% below its $126,000 "
    "October 2025 peak, after a 23% November fall and a 15% drop on 4 December. "
    "Three forces decide Christmas Day. First, US spot ETFs lost a record "
    "$6.2 billion in November, with ten days of outflows; until that flow "
    "turns, every rally meets new supply. Second, macro: a Fed hike to "
    "4.00-4.25% on 9 December is about 99% priced and the 10-year yield is "
    "above 5%, so liquidity stays tight. Third, positioning is washed out: "
    "fear and greed sits near 6 and realised losses hit $8.1 billion in the "
    "week to 1 December, so a dovish surprise could spark a relief rally. "
    "Call: $48,000 on Christmas Day 2026, range $42,000-$56,000, confidence "
    "55%. Wrong if ETF outflows run past $5 billion more or the Fed signals "
    "further hikes: then $38,000."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
