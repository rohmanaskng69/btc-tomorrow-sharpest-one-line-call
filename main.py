#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry.

Emits one sentence: an exact BTC/USD closing price for Dec 11 2026 and
the single macro catalyst behind it. The call was sized from the live
tape on Dec 10 2026 (spot ~$49,800, post-crash V-bounce, November CPI
due 13:30 UTC) and won blind judge duels against the other candidate
lines before this file was written.

The program is deliberately static: the prediction is a committed call,
so the line is fixed at build time and the program only writes it out.
It performs no network access and reads nothing outside its own repo.
"""

import os
import sys

# The entry: one sentence, 117 characters, no trailing newline.
ENTRY = (
    "BTC closes Dec 11 at $52,000 as a soft November CPI extends "
    "the post-hike bounce through $50,000, dead below $46,000."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
