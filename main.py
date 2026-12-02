#!/usr/bin/env python3
"""Placard from 3026 - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.
"""

import os

ENTRY = "Duvet (c. 2026): a washable cloth sack of synthetic feathers into which adults climbed nightly to simulate the womb, emerging each morning to complain about the quality of the simulation."


def main():
    # The gate accepts 1 to 280 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-280")
    # The brief allows exactly one sentence; refuse to write anything
    # else. The "(c. 2026)" dating abbreviation is not a sentence end,
    # so it is masked out before counting full stops.
    body = ENTRY.replace("(c. 2026)", "(c 2026)")
    if "\n" in ENTRY or body.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be a single clean sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
