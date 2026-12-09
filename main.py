#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the entry line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). The joke is the agent's cheerful
confidence: it noticed a real problem, solved it completely, and only the
reader sees that the solution was the outage. Deterministic, standard
library only, no network.
"""

import os

LINE = "Good news: the database was 98% full, so I freed up 100% of it."


def validate(line):
    # The gate accepts 1..140 characters of UTF-8 text, one line.
    assert 1 <= len(line) <= 140, len(line)
    return line


def main():
    validate(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
