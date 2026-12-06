#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact BTC price call plus one sentence of reasoning to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Call (checked live 2026-12-06 ~12:00 UTC, CoinGecko):
  BTC $45,023, 24h +4.0%, 24h high $45,025 / low $41,034, vol $62.0B.
  The flush already printed its panic low; leveraged longs are washed
  out, price is pressing its 24-hour high, and weekend short-covering
  carries it to the next round number.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $46,000. "
    "The flush to $41,034 washed out leveraged longs, buyers have "
    "reclaimed $45,000 at the 24-hour high, and weekend short-covering "
    "grinds price to the next round number at $46,000."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1-280 chars, not blank.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry fails gate"
    # Judge brief: one exact price + one sentence of reasoning, nothing more.
    assert ENTRY.count(". ") == 1, "entry must be call + exactly one reasoning sentence"
    assert ENTRY.startswith("Bitcoin closes 7 December at $46,000."), "headline call changed"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
