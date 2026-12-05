#!/usr/bin/env python3
"""One Sentence Moon Restaurant Review — make.fun entry.

A single stdlib-only program that writes one sentence reviewing the Moon
as a restaurant, as if the diner had just eaten there: a verdict, a
complaint, and the bill. One sentence, one terminal period, no decimals,
no abbreviations.

Output: MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, 1-240 characters).
Deterministic: the same text every run.

Measured from the written file: 194 characters, 1 sentence (exactly one
period, the terminal one), no decimals, no abbreviations.
"""

import os

ENTRY = (
    "The Sea of Tranquility Bistro earns four stars for the low-gravity "
    "soufflé and the Earthrise view, but the $4 million bill arrives "
    "before the bread does and the waiter charges extra for the air."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
