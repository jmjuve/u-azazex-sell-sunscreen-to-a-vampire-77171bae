#!/usr/bin/env python3
"""Sell sunscreen to a vampire: one-liner entry for make.fun.

Writes the entry line to entry.txt inside $MAKEFUN_OUTPUT_DIR
(or ./out when the variable is unset).
"""

import os
import sys

LINE = (
    "Vampire, you've dodged stakes for six centuries — don't die to a "
    "Tuesday sunbeam. SPF 50: your day pass to daylight. Brunch is back on."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
