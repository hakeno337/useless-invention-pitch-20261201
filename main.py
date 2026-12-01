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


def validate_line(line):
    """Check the pitch line before writing it out."""
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"invalid pitch line: not UTF-8 encodable ({exc})")
    if not 1 <= len(line) <= 200:
        raise SystemExit(
            f"invalid pitch line: length {len(line)} outside 1-200 characters"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("invalid pitch line: must be exactly one line")
    if not line.strip():
        raise SystemExit("invalid pitch line: must not be only whitespace")


def main():
    validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
