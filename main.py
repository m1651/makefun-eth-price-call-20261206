#!/usr/bin/env python3
"""ETH Tomorrow price call entry.

Writes a single short ETH forecast for Dec 6, 2026 to /output/entry.txt
(the sandbox output path), falling back to ./output when /output is not
writable. No network access: the call is anchored on the Dec 5 close
(ETH $1,313.73, -15.4% on the day; BTC $43,310, -14.3%).
"""

import os
import sys

FORECAST = (
    "ETH bounces to $1,400 tomorrow -- about a one-third retracement of "
    "today's $240 drop. The 15.4% crash to $1,313.73 was forced selling, "
    "not repricing: BTC fell 14.3% the same day, a market-wide liquidation "
    "flush that wiped leveraged longs and reset open interest, so the "
    "forced sellers are spent. Perpetual funding has flipped negative -- "
    "shorts now pay longs to stay short -- so the next marginal flow is "
    "buy-side: spot bids absorbing the dip plus shorts covering into "
    "strength. Invalidation: a daily close below $1,250, which would mean "
    "fresh forced selling, not an exhausted flush."
)


def output_path() -> str:
    """Resolve the output file, preferring /output/entry.txt."""
    out_dir = os.environ.get("OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    for candidate in ("/output", "./output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-test")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return os.path.join(candidate, "entry.txt")
        except OSError:
            continue
    return os.path.join("/output", "entry.txt")


def main() -> int:
    text = FORECAST.strip()
    if not 1 <= len(text) <= 600:
        print(f"forecast is {len(text)} chars, outside 1-600", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
