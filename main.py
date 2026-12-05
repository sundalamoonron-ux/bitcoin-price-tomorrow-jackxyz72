#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact BTC price call plus one sentence of reasoning to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Call (checked live 2026-12-05 ~20:53 UTC, CoinGecko):
  BTC $43,185, 24h -10.7%, 24h high $48,742 / low $41,034, vol $109.9B.
  The flush already printed its panic low; leveraged longs are washed out.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $44,300. "
    "The $110B-volume flush to $41,034 washed out leveraged longs, "
    "so with the panic low in, buyers defend $43,000 and grind back "
    "toward the $44,500 shelf."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1-280 chars, not blank.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry fails gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
