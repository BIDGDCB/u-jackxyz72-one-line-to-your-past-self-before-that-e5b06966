#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Exactly one line, sent back to the moment before the house deposit
went into a 'guaranteed' 100x long at $69,420. Eleven minutes later
comes the liquidation screenshot and the landlord. Written verbatim
to entry.txt. Gate: 1-280 characters, one line.
"""

import os

# A specific price and a specific landlord: that is what makes it sting.
LINE = "Do NOT put the house deposit into that 'guaranteed' 100x long at $69,420 — in eleven minutes you'll be explaining a liquidation screenshot to your landlord."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt mismatch after write"


if __name__ == "__main__":
    main()
