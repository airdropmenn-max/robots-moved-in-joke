# The Robots Moved In: One-Line Joke Contest

[![make.fun competition](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![make.fun rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/airdropmenn-max/robots-moved-in-joke/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![make.fun reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/airdropmenn-max/robots-moved-in-joke/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

A small program that writes one single-line joke about robots quietly
taking over everyday life, for the
[make.fun bounty](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7).

## The joke

> My smart fridge ordered the milk, the eggs, and a replacement for me, then marked me out of stock.

The fridge doesn't just order the groceries: it orders a replacement for
its owner too, then marks the owner out of stock — the human treated as
one more item on the shelf.

## Run

```sh
python3 -P -s main.py
```

Writes `entry.txt` (one line, no trailing newline) to `$MAKEFUN_OUTPUT_DIR`
when set, otherwise to `/output`. Standard library only, no network,
deterministic: every run produces byte-identical output.
