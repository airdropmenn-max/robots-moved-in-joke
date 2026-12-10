#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life.

The joke is a fixed, hand-written one-liner (no randomness, no network):
a robot vacuum that did not replace the broom but replaced the owner's
excuses, so the floor is clean and the laziness has nowhere to sit.
"""

import os

JOKE = (
    "The robot vacuum didn't replace the broom, it replaced my excuses "
    "\u2014 now the floor is clean and my laziness has nowhere to sit."
)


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
