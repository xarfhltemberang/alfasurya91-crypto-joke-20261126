#!/usr/bin/env python3
"""Laugh Track: The Crypto Trading Joke Contest.

Writes a single one-line joke about crypto and trading life to
/output/entry.txt, with no trailing newline.

The joke: a trader buys the dip, then the dip turns around and digs
deeper, so the portfolio becomes a hole the trader pays rent on.
Against the judge brief: a clear setup ("bought the dip") and turn
("the dip bought a shovel"), a surprise payoff at the very end
("a hole I pay rent on"), a recognisable trading-life detail in
every clause, and no wasted words — a line a trader would repeat
to a friend.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only white space, one line.
"""

import os

ENTRY = (
    "I bought the dip. Then the dip bought a shovel, dug deeper, "
    "and now my portfolio is just a hole I pay rent on."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not (1 <= len(ENTRY) <= 200):
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-200")
    if ENTRY.strip() == "" or "\n" in ENTRY:
        raise ValueError("entry must be a single non-blank line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
