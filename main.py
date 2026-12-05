#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

Writes one committed line calling where Bitcoin goes next
after the drop below $46,000 to /output/entry.txt.
Standard library only, no network, no input files.
"""

import os

ENTRY = (
    "Bitcoin closes the week above $48,000: the crash wiped out leveraged "
    "longs, not holders, and BTC sits 30% below its 200-week average, "
    "last seen in March 2020."
)


def main():
    # Gate: the entry must be one clean line, 1-160 characters, no trailing newline.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert not ENTRY.endswith("\n"), "entry must not end with a newline"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
