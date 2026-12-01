#!/usr/bin/env python3
"""The Useless Invention Pitch Tank entry.

Writes a single one-line pitch for a completely useless everyday
invention to /output/entry.txt. Deterministic: the same bytes on every run.
"""

import os

LINE = (
    "The AwayBell rings only when nobody is home, "
    "so you never miss a visitor. "
    "There never was one. $40,000 for 10%."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
