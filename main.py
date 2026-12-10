#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life.

The joke is a fixed, hand-written one-liner (no randomness, no network):
a smart fridge that orders the groceries and a replacement for its owner,
then marks the owner out of stock.
"""

import os

JOKE = "My smart fridge ordered the milk, the eggs, and a replacement for me, then marked me out of stock."


def main() -> None:
    # Gate: the scorer requires 1-240 characters of non-whitespace text.
    if not 1 <= len(JOKE) <= 240 or not JOKE.strip():
        raise SystemExit("joke fails the 1-240 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
