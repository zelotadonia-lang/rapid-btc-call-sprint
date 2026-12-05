"""Write one committed Bitcoin price call to /output/entry.txt.

The call is a single sentence: direction, level, timeframe, and the
read behind it. Only the standard library is used, and the output
file holds exactly the call text with no trailing newline.
"""

import os

ENTRY = (
    "Bitcoin closes the week above $48,000: the crash wiped out "
    "leveraged longs, not holders, and BTC sits 30% below its "
    "200-week average, last seen in March 2020."
)


def main():
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert not ENTRY.endswith("\n"), "entry must not end with a newline"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
