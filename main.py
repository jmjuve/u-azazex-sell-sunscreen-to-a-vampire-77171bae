#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun one-liner entry.

Writes a single sales line (at most 199 characters) that sells sunscreen
to a vampire, to <output_dir>/entry.txt. The output directory honours the
MAKEFUN_OUTPUT_DIR environment variable when set, falling back to ./out.
"""

import os
import sys

ENTRY = (
    "Vampire, you've dodged stakes for six centuries — don't let a "
    "Tuesday sunbeam finish the job. SPF 50: your day pass to daylight."
)


def main() -> int:
    if not (1 <= len(ENTRY) <= 199) or not ENTRY.strip():
        print("entry is not 1-199 characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "out"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")

    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
